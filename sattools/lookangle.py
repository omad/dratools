# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "skyfield",
#     "requests",
#     "geopy",
#     "ipython",
# ]
# ///
from skyfield.api import Topos, load, EarthSatellite, Time
from skyfield.api import wgs84
import numpy as np
from zoneinfo import ZoneInfo

tz = ZoneInfo('Australia/Sydney')


# Define the TLE data for the satellite
satellite = load.tle_file("sentinel1_tle.txt")[0]
# line1 = "1 25544U 98067A   20357.82708805  .00002182  00000-0  51018-4 0  9992"
# line2 = "2 25544  51.6439 352.4626 0001383  78.9902 281.1693 15.49257990254839"
# satellite = EarthSatellite(line1, line2, 'ISS (ZARYA)', load.timescale())

# Define the ground location (latitude, longitude)
ground_location = wgs84.latlon(-35.3871193, 149.0926965)

# Define the observation time
ts = load.timescale()
t = ts.utc(2023, 12, 1, 12, 0, 0)  # Example: Dec 1, 2023, at 12:00:00 UTC

for i in range(20):
    t = Time(ts, tt=2460650) + i

    # Compute the satellite position and velocity
    sat_pos = satellite.at(t)
    sat_position = sat_pos.position.km  # Satellite ECI position (km)
    sat_velocity = sat_pos.velocity.km_per_s  # Satellite ECI velocity (km/s)

    # Normalize the velocity vector to get the direction of travel
    velocity_unit = sat_velocity / np.linalg.norm(sat_velocity)

    # Compute the ground location position in ECI coordinates
    ground_position = ground_location.at(t).position.km  # ECI Position (km)

    # Vector from satellite to ground location
    sat_to_ground_vec = ground_position - sat_position

    # Normalize the direction of the satellite-to-ground vector
    sat_to_ground_unit = sat_to_ground_vec / np.linalg.norm(sat_to_ground_vec)

    # Compute the normal vector to the orbital plane (up-down direction)
    orbital_normal_unit = np.cross(sat_position, sat_velocity)
    orbital_normal_unit /= np.linalg.norm(orbital_normal_unit)

    # Compute the left-right direction (perpendicular to velocity and up-down)
    left_right_unit = np.cross(orbital_normal_unit, velocity_unit)
    left_right_unit /= np.linalg.norm(left_right_unit)

    # Compute the components in each direction
    up_down_component = np.dot(sat_to_ground_unit, orbital_normal_unit)
    left_right_component = np.dot(sat_to_ground_unit, left_right_unit)

    # Compute the angles in degrees
    up_down_angle = np.arcsin(up_down_component) * 180 / np.pi
    left_right_angle = np.arcsin(left_right_component) * 180 / np.pi

    print(f'{t.astimezone(tz)}Up-down angle: {up_down_angle:.2f} degrees, Left-right angle: {left_right_angle:.2f} degrees')
