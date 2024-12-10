# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "astropy",
#     "numpy",
#     "requests",
#     "sgp4",
# ]
# ///
import os
import requests
import numpy as np
from sgp4.api import Satrec, jday
from datetime import datetime, timedelta, timezone
from astropy.coordinates import EarthLocation, AltAz, SkyCoord
from astropy.time import Time
from astropy import units as u

CACHE_FILE = "sentinel1_tle.txt"
CACHE_EXPIRY_HOURS = 2
TLE_URL = "https://celestrak.org/NORAD/elements/gp.php?CATNR=39634"

def download_tle(url, cache_file):
    response = requests.get(url)
    response.raise_for_status()
    with open(cache_file, 'w') as file:
        file.write(response.text)

def get_tle(cache_file, url):
    if os.path.exists(cache_file):
        cache_time = datetime.fromtimestamp(os.path.getmtime(cache_file), timezone.utc)
        if datetime.now(timezone.utc) - cache_time < timedelta(hours=CACHE_EXPIRY_HOURS):
            with open(cache_file, 'r') as file:
                return file.readlines()[1:]

    download_tle(url, cache_file)
    with open(cache_file, 'r') as file:
        return file.readlines()[1:]

def find_next_overhead_pass(tle_line1, tle_line2, observer_lat, observer_lon, observer_alt=0):
    # Create a satellite object
    satellite = Satrec.twoline2rv(tle_line1, tle_line2)

    # Define the observer's location
    location = EarthLocation(lat=observer_lat*u.deg, lon=observer_lon*u.deg, height=observer_alt*u.m)

    # Define the time range for the prediction
    start_time = datetime.now(timezone.utc)
    end_time = start_time + timedelta(days=10)
    time_step = timedelta(minutes=1)

    # Iterate over the time range to find when the satellite is overhead
    current_time = start_time
    while current_time <= end_time:
        jd, fr = jday(current_time.year, current_time.month, current_time.day, current_time.hour, current_time.minute, current_time.second)
        e, r, v = satellite.sgp4(jd, fr)

        if e == 0:  # Check for valid propagation
            sat_coord = SkyCoord(x=r[0]*u.km, y=r[1]*u.km, z=r[2]*u.km, representation_type='cartesian', frame='gcrs', obstime=Time(current_time))
            altaz = sat_coord.transform_to(AltAz(obstime=Time(current_time), location=location))

            if altaz.alt.deg > 50:  # Check if the satellite is above the horizon

                print(f"Satellite will be overhead at {current_time} with altitude {altaz.alt.deg:.2f} degrees")
                # return current_time, altaz.alt.deg

        current_time += time_step

    return None, None

if __name__ == "__main__":
    # Download or load TLE data
    tle_data = get_tle(CACHE_FILE, TLE_URL)
    tle_line1 = tle_data[0].strip()
    tle_line2 = tle_data[1].strip()

    # Observer's location
    observer_lat = 40.7128  # Latitude in degrees
    observer_lon = -74.0060  # Longitude in degrees
    observer_alt = 0  # Altitude in meters
    observer_lat = -35.3871193
    observer_lon = 149.0926965
    observer_alt = 650

    next_pass_time, altitude = find_next_overhead_pass(tle_line1, tle_line2, observer_lat, observer_lon, observer_alt)

    if next_pass_time:
        print(f"Satellite will be overhead at {next_pass_time} with altitude {altitude:.2f} degrees")
    else:
        print("No overhead pass found within the next 24 hours.")
