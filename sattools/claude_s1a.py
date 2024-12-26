import numpy as np
import folium
from datetime import datetime, timedelta
import requests
import os
from math import radians, degrees, cos, sin, asin, sqrt, atan2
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
            file_time = datetime.fromtimestamp(os.path.getmtime(self.tle_file))
            if datetime.now() - file_time < self.tle_max_age:
                with open(self.tle_file, 'r') as f:
                    tle_data = f.read().strip().split('\n')
                if len(tle_data) >= 3:
                    self.satellite_name = tle_data[0]
                    self.line1 = tle_data[1]
                    self.line2 = tle_data[2]
                    need_update = False
        
        if need_update:
            url = "https://celestrak.org/NORAD/elements/gp.php?CATNR=39634&FORMAT=tle"
            try:
                response = requests.get(url)
                response.raise_for_status()
                tle_data = response.text.strip().split('\n')
                
                with open(self.tle_file, 'w') as f:
                    f.write('\n'.join(tle_data))
                
                self.satellite_name = tle_data[0]
                self.line1 = tle_data[1]
                self.line2 = tle_data[2]
                
            except Exception as e:
                print(f"Error downloading TLE: {e}")
                self.satellite_name = "SENTINEL-1A"
                self.line1 = "1 39634U 14016A   24026.51047831  .00000011  00000+0  16523-4 0  9991"
                self.line2 = "2 39634  98.1827 157.6026 0001369  84.2077 275.9272 14.59198503512926"

    def calculate_swath_point(self, sat_lat, sat_lon, sat_alt, sat_az):
        """Calculate swath points for a given satellite position"""
        R = 6371000  # Earth radius in meters
        
        # Convert to radians
        sat_lat, sat_lon = radians(sat_lat), radians(sat_lon)
        
        # Calculate ground track distance
        swath_distance = self.swath_width / 2
        
        # Calculate bearing angles (perpendicular to satellite track)
        bearing1 = sat_az + np.pi/2
        bearing2 = sat_az - np.pi/2
        
        def get_point(lat1, lon1, bearing, distance):
            angular_dist = distance / R
            
            lat2 = asin(sin(lat1) * cos(angular_dist) +
                       cos(lat1) * sin(angular_dist) * cos(bearing))
            
            lon2 = lon1 + atan2(sin(bearing) * sin(angular_dist) * cos(lat1),
                               cos(angular_dist) - sin(lat1) * sin(lat2))
            
            return degrees(lat2), degrees(lon2)
        
        # Calculate left and right swath points
        left_point = get_point(sat_lat, sat_lon, bearing1, swath_distance)
        right_point = get_point(sat_lat, sat_lon, bearing2, swath_distance)
        
        return left_point, right_point

    def predict_next_pass(self, lat, lon, alt=0):
        """Predict the next satellite pass for a given location"""
        location = Topos(latitude_degrees=lat, longitude_degrees=lon, elevation_m=alt)
        satellite = EarthSatellite(self.line1, self.line2, self.satellite_name, self.ts)
        
        current_time = datetime.now(utc)
        t0 = self.ts.from_datetime(current_time)
        t1 = self.ts.from_datetime(current_time + timedelta(days=1))
        
        # Generate time array with higher resolution (every 30 seconds)
        times = self.ts.linspace(t0, t1, 2880)  
        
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
        
        # Find the highest pass
        max_alt_idx = np.argmax(alt.degrees)
        
        # Find all points above minimum elevation
        valid_indices = np.where(above_min_elevation)[0]
        
        # Get pass information including all valid positions
        info = {
            'rise_time': times[valid_indices[0]].utc_datetime(),
            'set_time': times[valid_indices[-1]].utc_datetime(),
            'max_alt': float(alt.degrees[max_alt_idx]),
            'positions': []
        }
        
        # Store all valid positions for swath calculation
        for idx in valid_indices:
            info['positions'].append({
                'time': times[idx].utc_datetime(),
                'altitude': float(alt.degrees[idx]),
                'azimuth': float(az.degrees[idx]),
                'satellite_lat': float(subpoint.latitude.degrees[idx]),
                'satellite_lon': float(subpoint.longitude.degrees[idx])
            })
        
        return info

    def create_map(self, lat, lon, pass_info):
        """Create a Folium map showing the imaging swath"""
        m = folium.Map(location=[lat, lon], zoom_start=7)
        
        # Add marker for point of interest
        folium.Marker(
            [lat, lon],
            popup='Point of Interest',
            icon=folium.Icon(color='red', icon='info-sign')
        ).add_to(m)
        
        if pass_info['rise_time'] and pass_info['positions']:
            # Create lists for left and right swath edges
            left_track = []
            right_track = []
            
            # Calculate swath points for each position
            for pos in pass_info['positions']:
                left_point, right_point = self.calculate_swath_point(
                    pos['satellite_lat'],
                    pos['satellite_lon'],
                    pos['altitude'],
                    radians(pos['azimuth'])
                )
                left_track.append(left_point)
                right_track.append(right_point)
            
            # Create full swath polygon
            swath_polygon = left_track + list(reversed(right_track))
            
            # Add swath polygon to map
            folium.Polygon(
                locations=swath_polygon,
                color='blue',
                weight=2,
                fill=True,
                fillColor='blue',
                fillOpacity=0.2,
                popup=f'Imaging Swath (>15° elevation)'
            ).add_to(m)
            
            # Add satellite ground track
            ground_track = [(pos['satellite_lat'], pos['satellite_lon']) 
                          for pos in pass_info['positions']]
            folium.PolyLine(
                locations=ground_track,
                color='red',
                weight=2,
                popup='Satellite Ground Track'
            ).add_to(m)
        
        return m

def main():
    predictor = SentinelPredictor()
    
    # Canberra coordinates
    CANBERRA_LAT = -35.2809
    CANBERRA_LON = 149.1300
    
    # Get next pass information
    pass_info = predictor.predict_next_pass(CANBERRA_LAT, CANBERRA_LON)
    
    if pass_info['rise_time']:
        print("\nNext Sentinel-1A Pass over Canberra:")
        print(f"Rise Time (UTC): {pass_info['rise_time']}")
        print(f"Set Time (UTC): {pass_info['set_time']}")
        print(f"Maximum Altitude: {pass_info['max_alt']:.1f}°")
        
        # Create and save map
        m = predictor.create_map(CANBERRA_LAT, CANBERRA_LON, pass_info)
        m.save('sentinel_swath.html')
        print("\nMap saved as 'sentinel_swath.html'")
    else:
        print("No valid pass predicted")

if __name__ == "__main__":
    main()
