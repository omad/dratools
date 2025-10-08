import marimo

__generated_with = "0.15.2"
app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""# Loading Data from Copernicus S3""")
    return


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _():
    import subprocess
    output = subprocess.run('op item get "Copernicus S3 Credentials" --reveal  --fields username,password', shell=True, capture_output=True, text=True)
    username, password = output.stdout.strip().split(',')
    return password, username


@app.cell
def _():
    import certifi
    certifi.where()
    return


@app.cell
def _():
    import pystac_client
    import odc.stac

    catalog = pystac_client.Client.open(
                "https://stac.dataspace.copernicus.eu/v1/"
            )

    items = catalog.search(
                collections=["sentinel-2-l2a"],
                bbox=(-74.29288820455227, 4.8418455895429435, -74.29135050365753, 4.844367831421008),
                datetime="2022-01-01/2022-02-01"
            ).item_collection()
    return items, odc


@app.cell
def _(items):
    list(items)
    return


@app.cell
def _(items):
    item = list(items)[0]
    return (item,)


@app.cell
def _(item):
    item.assets
    return


@app.cell
def _():
    height = -74.29288820455227 - -74.29135050365753
    print(f"{height / 100:.5f}")
    width = 4.844367831421008 - 4.8418455895429435
    print(f"{width / 100:.5f}")
    return


@app.cell
def _(mo):
    mo.md(r"""Before setting `"GDAL_DISABLE_READDIR_ON_OPEN"="EMPTY_DIR"`, the cell below took 3m9s to run.""")
    return


@app.cell
def _(items, odc, password, username):
    odc.stac.configure_rio(
        aws={
            "endpoint_url": "eodata.dataspace.copernicus.eu",
            "aws_access_key_id": username,
            "aws_secret_access_key": password,
            "region_name": "default"
        },
        AWS_VIRTUAL_HOSTING=False,
        AWS_HTTPS=True,
        GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
    )

    dataset = odc.stac.load(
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
    print(dataset)
    return


@app.cell
def _(items, odc, password, username):
    odc.stac.configure_rio(
        aws={
            "endpoint_url": "eodata.dataspace.copernicus.eu",
            "aws_access_key_id": username,
            "aws_secret_access_key": password,
            "region_name": "default"
        },
        AWS_VIRTUAL_HOSTING=False,
        AWS_HTTPS=True,
        GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
    )

    print(odc.stac.load(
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
    ))
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
