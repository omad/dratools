# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "cartopy",
# ]
# ///
import numpy as np
import cartopy.crs as ccrs
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Create a figure and axis with Cartopy projection
fig, ax = plt.subplots(figsize=(10, 5), subplot_kw={"projection": ccrs.PlateCarree()})
ax.coastlines()

# Initialize the dot position
dot, = ax.plot([], [], 'ro', markersize=10)  # 'ro' for a red dot

# Set up the initial limits of the plot
ax.set_xlim(-180, 180)
ax.set_ylim(-90, 90)

# Define a function to initialize the plot
def init():
    dot.set_data([], [])
    return dot,

# Define the update function for FuncAnimation
def update(frame):
    # Generate a simple path: move across longitude while keeping latitude fixed
    lon = -180 + (frame * (360 / 100))  # Change the denominator for faster/slower motion
    lat = 0  # Latitude can be fixed or varied as desired
    dot.set_data([lon], [lat])  # Wrap in lists
    return dot,

# Create the animation
ani = FuncAnimation(fig, update, frames=np.arange(0, 100), init_func=init, blit=True, interval=1000)

# Show the plot (this will also show the animation)
plt.show()
