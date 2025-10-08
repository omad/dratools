import subprocess
import time
import os

import odc.stac
import pystac_client

# print(f"{os.environ['GDAL_DISABLE_READDIR_ON_OPEN']},{os.environ['GDAL_HTTP_VERSION']}")

output = subprocess.run(
    'op item get "Copernicus S3 Credentials" --reveal  --fields username,password',
    shell=True,
    capture_output=True,
    text=True,
)
username, password = output.stdout.strip().split(",")

print("Loaded username and password")

start = time.monotonic()

catalog = pystac_client.Client.open("https://stac.dataspace.copernicus.eu/v1/")

items = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=(
        -74.29288820455227,
        4.8418455895429435,
        -74.29135050365753,
        4.844367831421008,
    ),
    datetime="2022-01-01/2022-02-01",
).item_collection()

end = time.monotonic()

print(f"Loaded STAC Items in {end - start:.2f}")

odc.stac.configure_rio(
    aws={
        "endpoint_url": "eodata.dataspace.copernicus.eu",
        "aws_access_key_id": username,
        "aws_secret_access_key": password,
        "region_name": "default",
    },
    verbose=True,
    cloud_defaults=True,
    AWS_VIRTUAL_HOSTING=False,
    # AWS_HTTPS=True,
    # CPL_DEBUG='YES',
    # CPL_CURL_VERBOSE='YES',
    # GDAL_DISABLE_READDIR_ON_OPEN=os.environ['GDAL_DISABLE_READDIR_ON_OPEN'],
    # GDAL_HTTP_VERSION=os.environ['GDAL_HTTP_VERSION']
    # GDAL_HTTP_MULTIPLEX=True,
)

print("Configured rasterio. Loading...")

start = time.monotonic()
# print(
odc.stac.load(
    list(items)[:2],
    bands=["B03_10m"],
    bbox=(
        -74.29288820455227,
        4.8418455895429435,
        -74.29135050365753,
        4.844367831421008,
    ),
    crs="EPSG:4326",
    resolution=0.00009009,
)
# )
end = time.monotonic()

print(f"Loaded Data in {end - start:.2f}")
# print(f"{os.environ['GDAL_DISABLE_READDIR_ON_OPEN']},{os.environ['GDAL_HTTP_VERSION']},{end - start:.2f}")
