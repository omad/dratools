import marimo

__generated_with = "0.12.10"
app = marimo.App(width="medium")


@app.cell
def _():
    from odc.stac import configure_s3_access
    configure_s3_access(aws_unsigned=True)
    return (configure_s3_access,)


@app.cell
def _():
    import rioxarray
    import rasterio
    return rasterio, rioxarray


@app.cell
def _(rasterio, rioxarray):
    session = rasterio.session.AWSSession(
        aws_unsigned=True
    )
    with rasterio.env.Env(session=session):
        # ds = rioxarray.open_rasterio(uri, chunks=dict(x=1024, y=1024))

        img = rioxarray.open_rasterio('s3://dea-public-data/baseline/ga_s2bm_ard_3/51/KWA/2024/07/01/20240701T033527/ga_s2bm_nbart_3-2-1_51KWA_2024-07-01_final_band04.tif',)
    img
    return img, session


@app.cell
def _(img):
    img.rio.crs
    return


@app.cell
def _(img):
    img.attrs
    return


@app.cell
def _(img):
    img.spatial_ref
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
