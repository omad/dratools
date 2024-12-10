# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "cartopy",
#     "geoviews",
# ]
# ///


import geoviews as gv
import geoviews.feature as gf
# import xarray as xr
from holoviews import opts
import holoviews as hv
from cartopy import crs
import matplotlib.pyplot as plt
gv.extension('matplotlib')
# gv.extension('bokeh', 'matplotlib')
# Define options
opts.defaults(
    opts.Feature(
        # projection=gv._metadata.continent,
        # frame_width=700,
        # frame_height=400,
        show_grid=True,
        show_frame=True,
        facecolor='lightblue',
    )
)

# Plot world map using GeoViews
world = gf.coastline.opts() #projection='Miller', alpha=0.5)

# Save the plot
hv.save(world, 'world_map.png', fmt='png')

# Display the map
world.opts()#projection='Miller').opts(projection=gv._metadata.continent)
plt.show()

features = (gf.ocean + gf.land + gf.ocean * gf.land * gf.coastline * gf.borders).opts(
    'Feature', projection=crs.Geostationary(), global_extent=True) #, height=325)
uhm = gv.output(features, backend='matplotlib')
plt.show()
# mpl_fig = features.render(plt)
breakpoint()
