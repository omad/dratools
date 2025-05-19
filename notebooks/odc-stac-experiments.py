import marimo

__generated_with = "0.12.10"
app = marimo.App(width="medium")


@app.cell
def _():
    import odc.stac
    return (odc,)


@app.cell
def _():
    import dask
    return (dask,)


@app.cell
def _(dask):
    dask.__version__
    return


@app.cell
def _():
    import pystac_client
    from pystac_client import Client

    from odc.stac import configure_rio, stac_load

    return Client, configure_rio, pystac_client, stac_load


@app.cell
def _(Client):
    catalog = Client.open('https://explorer.dea.ga.gov.au/stac')
    return (catalog,)


@app.cell
def _(catalog):
    query_broken = catalog.search(
        collections=['ga_ls8_ard_3'],
        time=['2025-01-26', '2025-01-27'],
    )
    # query
    return (query_broken,)


@app.cell
def _(catalog):
    longitude = (122.17672636662981, 123.14090563576397)
    latitude = (-18.23289242684592, -17.719270558561846)
    bbox = (longitude[0], latitude[0], longitude[1], latitude[1])
        # "product": ["ga_s2am_ard_3", "ga_s2bm_ard_3"],
        # "time": ("2024-07-01", "2024-7-31"),

    query = catalog.search(
        collections=["ga_s2am_ard_3", "ga_s2bm_ard_3"],
        datetime=("2024-07-01", "2024-07-31"), limit=1000, bbox=bbox
    )
    return bbox, latitude, longitude, query


@app.cell
def _(query):
    len(list(query.items()))
    return


@app.cell
def _(query):
    list(query.items())[0]
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
