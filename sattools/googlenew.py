from skyfield.api import load, wgs84, Topos
from skyfield.toposlib import GeographicPosition
from datetime import datetime, timedelta, timezone
import math
import numpy as np
def radius_of_curvature(latitude):
    # WGS84 ellipsoid parameters
    a = 6378137.0  # Semi-major axis in meters
    f = 1 / 298.257223563  # Flattening
    e2 = f * (2 - f)  # Square of eccentricity

    phi = math.radians(latitude)
    N = a / math.sqrt(1 - e2 * math.sin(phi)**2)
    return N
def calculate_scan_times_and_angles(tle_file, latitude, longitude, start_time, end_time, direction='right'):
    """
    Calculates the times when a satellite with a 90-degree side-looking radar
    will be scanning a specific point on Earth, and the corresponding angle
    from nadir.

    Args:
        tle_file (str): Path to the TLE file containing the satellite's orbital elements.
        latitude (float): Latitude of the point on Earth (in degrees).
        longitude (float): Longitude of the point on Earth (in degrees).
        start_time (datetime): Start time of the observation period.
        end_time (datetime): End time of the observation period.
        direction (str, optional): The direction the radar looks relative to the
                                   satellite's travel direction. Can be 'right' (default)
                                   or 'left'.

    Returns:
        list: A list of tuples, where each tuple contains:
            - scan_time (datetime): The time when the satellite scans the point.
            - nadir_angle (float): The angle from nadir (in degrees) between the
                                  satellite and the point at the scan time.
    """

    # Load the timescale and the satellite's orbital elements
    ts = load.timescale()
    satellites = load.tle_file(tle_file)

    if len(satellites) == 0:
        raise ValueError(f"No satellites found in the TLE file: {tle_file}")

    satellite = satellites[0]

    # Create a Topos object for the point on Earth
    point = wgs84.latlon(latitude, longitude)

    # Create a time array for the observation period
    times = ts.utc(start_time, end_time, timedelta(seconds=1))

    # Find the satellite's position and velocity
    geocentric = satellite.at(times)
    subpoint = wgs84.subpoint(geocentric)

    # Calculate the velocity vector
    velocity = geocentric.velocity.km_per_s

    # Calculate the position of the target point relative to the satellite
    difference = satellite - point

    # Calculate range from the satellite to the point at each time step

    range_to_point = difference.at(times).distance().km

    # Get the Earth's radius at the point
    # earth_radius = wgs84.radius_of_curvature(subpoint)
    earth_radius = 6371.0

    # Calculate the satellite's altitude
    altitude = subpoint.elevation.km

    # Rotate the velocity vector by 90 degrees to get the scan direction
    if direction.lower() == 'right':
        rotation_angle = -np.pi / 2  # Rotate clockwise for right-looking
    elif direction.lower() == 'left':
        rotation_angle = np.pi / 2   # Rotate counterclockwise for left-looking
    else:
        raise ValueError("Invalid direction. Choose 'right' or 'left'.")

    # Rotate the velocity vector around the satellite's position vector (up vector)
    # We'll use a simplified rotation matrix for this example, assuming a flat Earth
    # For higher accuracy, you might want to use a more sophisticated rotation
    # considering Earth's curvature.

    # Get the unit vector of satellite's position (up vector)
    up_vector = geocentric.position.km / np.linalg.norm(geocentric.position.km, axis=0)

    # Create a rotation matrix using the Rodrigues' rotation formula for small angles:

    def rodrigues_rotation(k, theta):
        """Rodrigues' rotation formula for a vector around an axis."""
        k = k / np.linalg.norm(k)
        kx, ky, kz = k
        K = np.array([[0, -kz, ky],
                      [kz, 0, -kx],
                      [-ky, kx, 0]])
        R = np.eye(3) + np.sin(theta) * K + (1 - np.cos(theta)) * K @ K
        return R

    rotated_velocities = np.zeros_like(velocity)
    for i in range(velocity.shape[0]):
        R = rodrigues_rotation(up_vector[:, i], rotation_angle)
        rotated_velocities[:, i] = R @ velocity[:, i]

    # Calculate the dot product between the rotated velocity and the direction vector
    scan_direction_vector = difference.at(times).position.km
    dot_products = np.einsum('ij,ij->j', rotated_velocities, scan_direction_vector)

    # Find the times where the dot product is close to zero (within a tolerance)
    tolerance = 1e-3  # Adjust this tolerance as needed
    scan_indices = np.where(np.abs(dot_products) < tolerance)[0]

    # Calculate the nadir angle at the scan times
    scan_times_and_angles = []
    for index in scan_indices:
        scan_time = times[index].utc_datetime()

        # Calculate the nadir angle using the law of cosines
        a = earth_radius[index]
        b = altitude[index] + earth_radius[index]
        c = range_to_point[index]

        nadir_angle_rad = np.arccos((a**2 + b**2 - c**2) / (2 * a * b))
        nadir_angle_deg = np.degrees(nadir_angle_rad)

        scan_times_and_angles.append((scan_time, nadir_angle_deg))

    return scan_times_and_angles

# Example Usage for Sentinel-1:
tle_file = "sentinel1_tle.txt"  # Replace with the actual path to your TLE file

# Example TLE data for Sentinel-1 (replace with up-to-date data):
# with open(tle_file, 'w') as f:
#     f.write("""SENTINEL-1A
# 1 39634U 14016A   23345.91974537 -.00000235  00000+0  00000+0 0  9997
# 2 39634  98.1819  39.7765 0001434 157.5939 202.5551 14.55355688528744""")

# Coordinates for a point on Earth (e.g., London)
latitude = -35
longitude = 149

# Observation period (e.g., 24 hours)
# start_time = datetime(2023, 12, 12, 0, 0, 0)
# end_time = datetime(2023, 12, 13, 0, 0, 0)
start_time = datetime(2024, 12, 14, 0, 0, tzinfo=timezone.utc)
end_time = datetime(2024, 12, 16, 0, 0, tzinfo=timezone.utc)

# Calculate scan times and angles
scan_results = calculate_scan_times_and_angles(tle_file, latitude, longitude, start_time, end_time, direction="right")

# Print the results
if scan_results:
    print("Sentinel-1 Scan Times and Nadir Angles (Right-Looking):")
    for scan_time, nadir_angle in scan_results:
        print(f"  Time: {scan_time}, Nadir Angle: {nadir_angle:.2f} degrees")
else:
    print("Sentinel-1 will not scan the specified point during the given time period.")
