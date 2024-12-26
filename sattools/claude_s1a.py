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
        self.tle_max_age = timedelta(days=7)  # Update TLE if older than 7 days
        self.load_tle()
        
        # Sentinel-1A characteristics
        self.look_angle = radians(18)  # Right-looking, 18 degrees from nadir
        self.swath_width = 350000  # 350km in meters
        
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

    def calculate_swath_corners(self, lat, lon, satellite_alt, satellite_az):
        """Calculate the four corners of the imaging swath given satellite position"""
        R = 6371000  # Earth radius in meters
        
        # Convert to radians
        lat, lon = radians(lat), radians(lon)
        
        # Calculate ground track distance
        h = satellite_alt * 1000  # Convert to meters
        swath_distance = self.swath_width / 2
        
        # Calculate angular distance
        angular_dist = swath_distance / R
        
        # Calculate bearing angles (perpendicular to satellite track)
        bearing1 = satellite_az + np.pi/2
        bearing2 = satellite_az - np.pi/2
        
        def get_point(lat1, lon1, bearing, distance):
            angular_dist = distance / R
            
            lat2 = asin(sin(lat1) * cos(angular_dist) +
                       cos(lat1) * sin(angular_dist) * cos(bearing))
            
            lon2 = lon1 + atan2(sin(bearing) * sin(angular_dist) * cos(lat1),
                               cos(angular_dist) - sin(lat1) * sin(lat2))
            
            return degrees(lat2), degrees(lon2)
        
        # Calculate corner points
        near_left = get_point(lat, lon, bearing1, swath_distance/2)
        near_right = get_point(lat, lon, bearing2, swath_distance/2)
        
        # Calculate far points
        far_left = get_point(lat, lon, bearing1, swath_distance)
        far_right = get_point(lat, lon, bearing2, swath_distance)
        
        return [near_left, far_left, far_right, near_right]

    def predict_next_pass(self, lat, lon, alt=0):
        """Predict the next satellite pass for a given location"""
        # Create location and satellite objects
        location = Topos(latitude_degrees=lat, longitude_degrees=lon, elevation_m=alt)
        satellite = EarthSatellite(self.line1, self.line2, self.satellite_name, self.ts)
        
        # Get current time
        current_time = datetime.now(utc)
        t0 = self.ts.from_datetime(current_time)
        t1 = self.ts.from_datetime(current_time + timedelta(days=1))
        
        # Generate time array for the next 24 hours
        times = self.ts.linspace(t0, t1, 720)  # Sample every 2 minutes
        
        # Calculate satellite positions
        geocentric = satellite.at(times)
        subpoint = wgs84.subpoint(geocentric)
        
        # Calculate positions relative to observer
        difference = satellite - location
        topocentric = difference.at(times)
        
        alt, az, distance = topocentric.altaz()
        
        # Find when satellite is above horizon
        above_horizon = alt.degrees > 0
        
        if not any(above_horizon):
            return {'rise_time': None}
        
        # Find the highest pass
        max_alt_idx = np.argmax(alt.degrees)
        
        # Find the rise and set times around the highest point
        rise_idx = max_alt_idx
        while rise_idx > 0 and alt.degrees[rise_idx - 1] > 0:
            rise_idx -= 1
            
        set_idx = max_alt_idx
        while set_idx < len(times) - 1 and alt.degrees[set_idx + 1] > 0:
            set_idx += 1
        
        # Get pass information
        info = {
            'rise_time': times[rise_idx].utc_datetime(),  # Already UTC aware
            'set_time': times[set_idx].utc_datetime(),    # Already UTC aware
            'max_alt': float(alt.degrees[max_alt_idx]),
            'azimuth': float(az.degrees[max_alt_idx]),
            'altitude': float(alt.degrees[max_alt_idx]),
            'satellite_lat': float(subpoint.latitude.degrees[max_alt_idx]),
            'satellite_lon': float(subpoint.longitude.degrees[max_alt_idx])
        }
        
        return info

    def create_map(self, lat, lon, pass_info):
        """Create a Folium map showing the imaging swath"""
        # Create base map centered on location
        m = folium.Map(location=[lat, lon], zoom_start=8)
        
        # Add marker for point of interest
        folium.Marker(
            [lat, lon],
            popup='Point of Interest',
            icon=folium.Icon(color='red', icon='info-sign')
        ).add_to(m)
        
        # Calculate and add swath polygon
        if pass_info['rise_time']:
            corners = self.calculate_swath_corners(
                lat, lon,
                pass_info['altitude'],
                radians(pass_info['azimuth'])
            )
            
            folium.Polygon(
                locations=corners,
                color='blue',
                fill=True,
                popup='Imaging Swath'
            ).add_to(m)
        
        return m

def main():
    # Initialize predictor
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
        print(f"Azimuth: {pass_info['azimuth']:.1f}°")
        print(f"Satellite Position: {pass_info['satellite_lat']:.2f}°N, {pass_info['satellite_lon']:.2f}°E")
        
        # Create and save map
        m = predictor.create_map(CANBERRA_LAT, CANBERRA_LON, pass_info)
        m.save('sentinel_swath.html')
        print("\nMap saved as 'sentinel_swath.html'")
    else:
        print("No valid pass predicted")

if __name__ == "__main__":
    main()
