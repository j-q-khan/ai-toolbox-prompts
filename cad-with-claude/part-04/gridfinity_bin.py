# gridfinity_bin.py: a 2 by 1 Gridfinity bin with two compartments, for build123d 0.13
# and the community library gridfinity_build123d (MIT, by Ruudjhuu on GitHub, no releases).
# Written from that library's README, docs and source (checked 2026-11-29), not run for the video.
# Install the library inside your virtual environment first (it comes from GitHub, so Git must be installed):
#   Windows: .venv\Scripts\python -m pip install git+https://github.com/Ruudjhuu/gridfinity_build123d
#   Mac:     .venv/bin/python -m pip install git+https://github.com/Ruudjhuu/gridfinity_build123d
# Run it with Python 3.11 to 3.14 inside your virtual environment:
#   Windows: .venv\Scripts\python gridfinity_bin.py
#   Mac:     .venv/bin/python gridfinity_bin.py
from build123d import export_step, export_stl
from gridfinity_build123d import BaseEqual, Bin, Compartment, CompartmentsEqual

# The sizes: Gridfinity counts in grid squares (42 mm) and height units (7 mm)
grid_x = 2            # grid squares, left to right
grid_y = 1            # grid squares, front to back
height_units = 3      # height in Gridfinity units
compartments_x = 2    # compartments, left to right

gridfinity_bin = Bin(
    BaseEqual(grid_x=grid_x, grid_y=grid_y),
    height_in_units=height_units,
    compartments=CompartmentsEqual(div_x=compartments_x, compartment_list=Compartment()),
)

if __name__ == "__main__":
    name = f"bin_{grid_x}x{grid_y}x{height_units}"   # bin_2x1x3 with the sizes above
    export_stl(gridfinity_bin, name + ".stl")    # the mesh your slicer prints from
    export_step(gridfinity_bin, name + ".step")  # the exact shape, for other CAD apps
    print("Saved " + name + ".stl and " + name + ".step")
