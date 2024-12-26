import numpy as np
import folium
from datetime import datetime, timedelta
import requests
import os
from math import radians, degrees, cos, sin, asin, sqrt, atan2, pi
from skyfield.api import load, wgs84, EarthSatellite, utc
from skyfield.api import Topos

class SentinelPredictor:
    def __init__(self):
        self.tle_file = "sentinel_tle.txt"
        self.tle_max_age = timedelta(days=7)
        self.load_tle()
        
        # Sentinel-1A characteristics
        self.look_angle = radians(18)  # Right-looking, 18 degrees from nadir
        self.swath_width = 350000  # 350km in meters
        self.min_elevation = 15  # Minimum elevation angle for imaging
        
        # Load time scale
        self.ts = load.timescale()

    def load_tle(self):
        """Load TLE data from local file or download from CelesTrak"""
        need_update = True
        
        if os.path.exists(self.tle_file):
            # Check file age
            file_time = datetime.fromtimestamp(os.path.getmtime(self.tle_file))
            if datetime.now() - file_time < self.tle_max_age:
                with open(self.tle_file, 'r') as f:
                    tle_data = f.read().strip().split('\n')
                if len(tle_data) >= 3:  # Valid TLE data should have 3 lines
                    self.satellite_name = tle_data[0]
                    self.line1 = tle_data[1]
                    self.line2 = tle_data[2]
                    need_update = False
        
        if need_update:
            # Download new TLE data
            url = "https://celestrak.org/NORAD/elements/gp.php?CATNR=39634&FORMAT=tle"
            try:
                response = requests.get(url)
                response.raise_for_status()
                tle_data = response.text.strip().split('\n')
                
                # Save to file
                with open(self.tle_file, 'w') as f:
                    f.write('\n'.join(tle_data))
                
                self.satellite_name = tle_data[0]
                self.line1 = tle_data[1]
                self.line2 = tle_data[2]
                
            except Exception as e:
                print(f"Error downloading TLE: {e}")
                # Use backup TLE if download fails
                self.satellite_name = "SENTINEL-1A"
                self.line1 = "1 39634U 14016A   24026.51047831  .00000011  00000+0  16523-4 0  9991"
                self.line2 = "2 39634  98.1827 157.6026 0001369  84.2077 275.9272 14.59198503512926"

    def calculate_ground_track_bearing(self, positions, idx):
        """Calculate true ground track bearing from consecutive positions"""
        if idx == 0:
            pos1 = positions[idx]
            pos2 = positions[idx + 1]
        elif idx == len(positions) - 1:
            pos1 = positions[idx - 1]
            pos2 = positions[idx]
        else:
            pos1 = positions[idx - 1]
            pos2 = positions[idx + 1]
        
        lat1, lon1 = radians(pos1['satellite_lat']), radians(pos1['satellite_lon'])
        lat2, lon2 = radians(pos2['satellite_lat']), radians(pos2['satellite_lon'])
        
        dlon = lon2 - lon1
        
        y = sin(dlon) * cos(lat2)
        x = cos(lat1) * sin(lat2) - sin(lat1) * cos(lat2) * cos(dlon)
        bearing = atan2(y, x)
        
        return bearing

    def calculate_swath_points(self, pos, track_bearing, is_ascending):
        """Calculate swath points considering ground track direction"""
        R = 6371000  # Earth radius in meters
        swath_distance = self.swath_width / 2
        
        # Adjust look angle based on ascending/descending pass
        if is_ascending:
            left_bearing = track_bearing - pi/2
            right_bearing = track_bearing + pi/2
        else:
            left_bearing = track_bearing + pi/2
            right_bearing = track_bearing - pi/2
        
        lat = radians(pos['satellite_lat'])
        lon = radians(pos['satellite_lon'])
        
        def get_point(lat1, lon1, bearing, distance):
            angular_dist = distance / R
            
            lat2 = asin(sin(lat1) * cos(angular_dist) +
                       cos(lat1) * sin(angular_dist) * cos(bearing))
            
            lon2 = lon1 + atan2(sin(bearing) * sin(angular_dist) * cos(lat1),
                               cos(angular_dist) - sin(lat1) * sin(lat2))
            
            return degrees(lat2), degrees(lon2)
        
        left_point = get_point(lat, lon, left_bearing, swath_distance)
        right_point = get_point(lat, lon, right_bearing, swath_distance)
        
        return left_point, right_point

    def predict_next_pass(self, lat, lon, alt=0):
        """Predict the next satellite pass for a given location"""
        location = Topos(latitude_degrees=lat, longitude_degrees=lon, elevation_m=alt)
        satellite = EarthSatellite(self.line1, self.line2, self.satellite_name, self.ts)
        
        current_time = datetime.now(utc)
        t0 = self.ts.from_datetime(current_time)
        t1 = self.ts.from_datetime(current_time + timedelta(days=1))
        
        # Generate time array with higher resolution
        times = self.ts.linspace(t0, t1, 2880)  # 30-second intervals
        
        # Calculate satellite positions
        geocentric = satellite.at(times)
        subpoint = wgs84.subpoint(geocentric)
        
        difference = satellite - location
        topocentric = difference.at(times)
        
        alt, az, distance = topocentric.altaz()
        
        # Find when satellite is above minimum elevation
        above_min_elevation = alt.degrees > self.min_elevation
        
        if not any(above_min_elevation):
            return {'rise_time': None}
        
        # Find consecutive passes
        passes = []
        pass_start = None
        
        for i in range(len(times)):
            if above_min_elevation[i] and pass_start is None:
                pass_start = i
            elif not above_min_elevation[i] and pass_start is not None:
                passes.append((pass_start, i-1))
                pass_start = None
        
        if pass_start is not None:
            passes.append((pass_start, len(times)-1))
        
        # Process each pass
        all_passes = []
        for pass_start, pass_end in passes:
            positions = []
            for idx in range(pass_start, pass_end + 1):
                positions.append({
                    'time': times[idx].utc_datetime(),
                    'altitude': float(alt.degrees[idx]),
                    'azimuth': float(az.degrees[idx]),
                    'satellite_lat': float(subpoint.latitude.degrees[idx]),
                    'satellite_lon': float(subpoint.longitude.degrees[idx])
                })
            
            # Determine if pass is ascending or descending
            is_ascending = positions[-1]['satellite_lat'] > positions[0]['satellite_lat']
            
            pass_info = {
                'rise_time': positions[0]['time'],
                'set_time': positions[-1]['time'],
                'max_alt': max(p['altitude'] for p in positions),
                'positions': positions,
                'is_ascending': is_ascending
            }
            all_passes.append(pass_info)
        
        return all_passes

    def create_map(self, lat, lon, passes):
        """Create a Folium map showing the imaging swath"""
        m = folium.Map(location=[lat, lon], zoom_start=6)
        
        # Add marker for point of interest
        folium.Marker(
            [lat, lon],
            popup='Point of Interest',
            icon=folium.Icon(color='red', icon='info-sign')
        ).add_to(m)
        
        colors = ['blue', 'green', 'purple', 'orange']  # Different colors for multiple passes
        
        for pass_idx, pass_info in enumerate(passes):
            color = colors[pass_idx % len(colors)]
            
            # Create lists for left and right swath edges
            left_track = []
            right_track = []
            
            # Calculate ground track bearings and swath points
            positions = pass_info['positions']
            for idx in range(len(positions)):
                track_bearing = self.calculate_ground_track_bearing(positions, idx)
                left_point, right_point = self.calculate_swath_points(
                    positions[idx],
                    track_bearing,
                    pass_info['is_ascending']
                )
                left_track.append(left_point)
                right_track.append(right_point)
            
            # Create full swath polygon
            swath_polygon = left_track + list(reversed(right_track))
            
            # Add swath polygon to map
            direction = "Ascending" if pass_info['is_ascending'] else "Descending"
            folium.Polygon(
                locations=swath_polygon,
                color=color,
                weight=2,
                fill=True,
                fillColor=color,
                fillOpacity=0.2,
                popup=f'{direction} Pass Swath (>15° elevation)'
            ).add_to(m)
            
            # Add satellite ground track
            ground_track = [(pos['satellite_lat'], pos['satellite_lon']) 
                          for pos in positions]
            folium.PolyLine(
                locations=ground_track,
                color='red',
                weight=2,
                popup=f'{direction} Ground Track'
            ).add_to(m)
        
        return m

def main():
    predictor = SentinelPredictor()
    
    # Canberra coordinates
    CANBERRA_LAT = -35.2809
    CANBERRA_LON = 149.1300
    
    # Get pass information
    passes = predictor.predict_next_pass(CANBERRA_LAT, CANBERRA_LON)
    
    if passes:
        print("\nPredicted Sentinel-1A Passes over Canberra:")
        for idx, pass_info in enumerate(passes):
            direction = "Ascending" if pass_info['is_ascending'] else "Descending"
            print(f"\nPass {idx + 1} ({direction}):")
            print(f"Rise Time (UTC): {pass_info['rise_time']}")
            print(f"Set Time (UTC): {pass_info['set_time']}")
            print(f"Maximum Altitude: {pass_info['max_alt']:.1f}°")
        
        # Create and save map
        m = predictor.create_map(CANBERRA_LAT, CANBERRA_LON, passes)
        m.save('sentinel_swath.html')
        print("\nMap saved as 'sentinel_swath.html'")
    else:
        print("No valid passes predicted")

if __name__ == "__main__":
    main()
