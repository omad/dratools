# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "skyfield",
#     "requests",
#     "geopy",
#     "ipython",
# ]
# ///
import os.path
from skyfield.api import Topos, load
from skyfield.api import wgs84
from datetime import timedelta, datetime, timezone
import requests
from zoneinfo import ZoneInfo
from geopy import distance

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
            return cache_file
            with open(cache_file, 'r') as file:
                return file.readlines()[1:]

    download_tle(url, cache_file)
    with open(cache_file, 'r') as file:
        return file.readlines()[1:]

def next_pass(latitude, longitude):
    # load the TLE
    satellites = load.tle_file(CACHE_FILE)
    satellite = satellites[0]

    location = Topos(latitude_degrees=latitude, longitude_degrees=longitude)
    alt_loc = wgs84.latlon(latitude, longitude)
    # Create Time object
    ts = load.timescale()

    t0 = ts.now() - timedelta(days=7)
    t1 = t0 + timedelta(days=14)

    tz = ZoneInfo("Australia/Sydney")
    t, events = satellite.find_events(alt_loc, t0, t1, altitude_degrees=30.0)
    for ti, event in zip(t, events):
        name = ('rise above 30°', 'culminate', 'set below 30°')[event]
        if name == 'culminate':
            geocentric = satellite.at(ti)
            lat, lon = wgs84.latlon_of(geocentric)
            # Compute distance between lat, lon and 
            # breakpoint()
            ground_distance = distance.distance((latitude, longitude), (lat.degrees, lon.degrees))
            diff = satellite - alt_loc
            topocentric = diff.at(ti)
            alt, az, dist = topocentric.altaz()
            print(ti.astimezone(tz), f"UTC: {ti}, Distance: {ground_distance.km}  Altitude: {alt} Azimuth: {az}")
            # import IPython
            # IPython.embed()

    if len(events) > 0:
        return t[0].utc_iso()
    else:
        return None

if __name__ == "__main__":
    tle_data = get_tle(CACHE_FILE, TLE_URL)

    latitude = -35.3871193
    longitude = 149.0926965
    altitude = 650
    next_pass_time = next_pass(latitude, longitude)
