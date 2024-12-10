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
from astropy.coordinates import EarthLocation, AltAz, SkyCoord, ITRS
from astropy.time import Time
from astropy import units as u
from astropy.constants import R_earth

CACHE_FILE = "sentinel1_tle.txt"
CACHE_EXPIRY_HOURS = 2
TLE_URL = "https://celestrak.org/NORAD/elements/gp.php?CATNR=39634"
SWATH_WIDTH_KM = 250  # Swath width in kilometers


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



def find_next_overhead_pass(tle_data, observer_lat, observer_lon, observer_alt=0):
    tle_line1, tle_line2 = tle_data

    # Create a satellite object
    satellite = Satrec.twoline2rv(tle_line1, tle_line2)

    # Define the observer's location
    observer_location = EarthLocation(lat=observer_lat*u.deg, lon=observer_lon*u.deg, height=observer_alt*u.m)

    # Define the time range for the prediction
    start_time = datetime.now(timezone.utc)
    end_time = start_time + timedelta(days=1)
    time_step = timedelta(minutes=1)

    # Iterate over the time range to find when the satellite is overhead
    current_time = start_time
    while current_time <= end_time:
        jd, fr = jday(current_time.year, current_time.month, current_time.day, current_time.hour, current_time.minute, current_time.second)
        e, r, v = satellite.sgp4(jd, fr)

        if e == 0:  # Check for valid propagation
            sat_coord = SkyCoord(x=r[0]*u.km, y=r[1]*u.km, z=r[2]*u.km, representation_type='cartesian', frame='gcrs', obstime=Time(current_time))
            geodetic = sat_coord.transform_to(ITRS(obstime=Time(current_time)))
            sat_lat = geodetic.spherical.lat.deg
            sat_lon = geodetic.spherical.lon.deg

            # Calculate the distance between the satellite ground track and the observer
            # observer_coord = SkyCoord(lat=observer_lat*u.deg, lon=observer_lon*u.deg, frame=geodetic)
            observer_coord = SkyCoord(observer_location.geodetic.lat, observer_location.geodetic.lon, frame=geodetic)
            distance = observer_coord.separation(SkyCoord(lat=sat_lat*u.deg, lon=sat_lon*u.deg, frame=geodetic)).deg * (np.pi/180) * R_earth.to(u.km).value

            if distance <= SWATH_WIDTH_KM / 2:
                return current_time, distance

        current_time += time_step

    return None, None

if __name__ == "__main__":
    # Observer's location
    observer_lat = -35.3871193
    observer_lon = 149.0926965
    observer_alt = 650

    # Get TLE data
    tle_data = get_tle(CACHE_FILE, TLE_URL)

    next_pass_time, distance = find_next_overhead_pass(tle_data, observer_lat, observer_lon, observer_alt)
    if next_pass_time:
        print(f"Satellite will capture the observer's position at {next_pass_time} with a distance of {distance:2f} km from the ground track center")
    else:
        print("No overhead pass found within the next 24 hours")
