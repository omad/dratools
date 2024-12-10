# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "pypredict",
#     "numpy",
#     "requests",
#     "sgp4",
# ]
# ///
# start and stop transit times as UNIX timestamp
import predict
from datetime import datetime, timezone, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

start_time = (datetime.now(timezone.utc) - timedelta(days=10)).timestamp()
end_time = (datetime.now(timezone.utc) + timedelta(days=10)).timestamp()
# transit_start = 1680775200
# transit_stop = 1681034400
tle = Path('sentinel1_tle.txt').read_text()

qth = (-35.3871193, -149.0926965, 650) # WTF, West Latitude!

p = predict.transits(tle, qth, start_time, end_time)

tz = ZoneInfo("Australia/Sydney")


print("Start of Transit\tTransit Duration (s)\tPeak Elevation")
for transit in p:
    if transit.peak()['elevation'] > 30:
        print(f"{datetime.fromtimestamp(transit.peak()['epoch'], tz)}\t{transit.duration()}\t{transit.peak()['elevation']}")

# (Pdb) transit.peak()
#{'norad_id': 39634, 'name': 'SENTINEL-1A             ', 'epoch': 1733903932.8149958, 'latitude': -34.25803943933191, 'longitude': 156.21597515972394, 'azimuth': 81.16477315835378, 'elevation': 42.329506478203186, 'orbital_velocity': 26998.84142208426, 'footprint': 5755.165133754561, 'altitude': 709.144316181406, 'slant_range': 995.2992756556786, 'eclipse_depth': -32.82985019904194, 'orbital_phase': 170.3685603230841, 'orbital_model': 'SGP4', 'visibility': b'D', 'sunlit': 1, 'orbit': 56942, 'geostationary': 0, 'has_aos': 1, 'decayed': 0, 'doppler': 11.342611965115479, 'eci_x': 5852.157301210838, 'eci_y': -361.54285131925116, 'eci_z': -3969.3321043880187, 'eci_vx': 4.0509393376442, 'eci_vy': -1.5411529479435868, 'eci_vz': 6.12045020969553, 'eci_sun_x': -26155157.39662958, 'eci_sun_y': -133000152.89497758, 'eci_sun_z': -57660693.98861846, 'eci_obs_x': 5116.381493917012, 'eci_obs_y': -962.911323764916, 'eci_obs_z': -3673.341277046689, 'beta_angle': 75.01018977662333}
#(Pdb) transit.peak().keys()
#dict_keys(['norad_id', 'name', 'epoch', 'latitude', 'longitude', 'azimuth', 'elevation', 'orbital_velocity', 'footprint', 'altitude', 'slant_range', 'eclipse_depth', 'orbital_phase', 'orbital_model', 'visibility', 'sunlit', 'orbit', 'geostationary', 'has_aos', 'decayed', 'doppler', 'eci_x', 'eci_y', 'eci_z', 'eci_vx', 'eci_vy', 'eci_vz', 'eci_sun_x', 'eci_sun_y', 'eci_sun_z', 'eci_obs_x', 'eci_obs_y', 'eci_obs_z', 'beta_angle'])
