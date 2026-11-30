# bracket.py: a parametric L-bracket with a rounded inside corner, for build123d 0.13 (algebra mode).
# Every size is in millimetres. Change a number, save, and run the file again.
# Written from build123d's docs (checked 2026-11-29), not run for the video.
# Run it with Python 3.11 to 3.14 inside your virtual environment:
#   Windows: .venv\Scripts\python bracket.py
#   Mac:     .venv/bin/python bracket.py
# To see it, start OCP Viewer first, in a second terminal, and open the link it prints:
#   Windows: .venv\Scripts\python -m ocp_viewer
#   Mac:     .venv/bin/python -m ocp_viewer
from build123d import *
from ocp_viewer import *

# The sizes: change any of these and run the file again
width = 30.0          # how wide the bracket is
base_length = 40.0    # the leg that screws to the shelf
wall_height = 40.0    # the leg that screws to the wall
thickness = 4.0       # how thick each leg is
inside_radius = 6.0   # the fillet in the inside corner
hole = 4.5            # screw hole diameter
hole_inset = 12.0     # hole centre, measured in from the end of each leg

# Two plates, joined into an L
base = Box(base_length, width, thickness, align=(Align.MIN, Align.CENTER, Align.MIN))
wall = Box(thickness, width, wall_height, align=(Align.MIN, Align.CENTER, Align.MIN))
bracket = base + wall

# The inside corner: of the edges that run across the width (along Y),
# the one nearest the point where the two legs meet on the inside
along_width = bracket.edges().filter_by(Axis.Y)
# An L has 6: check before you fillet
print(len(along_width), "edges run across the width")
inside = along_width.sort_by_distance((thickness, 0, thickness))[0]
bracket = fillet(inside, radius=inside_radius)

# A screw hole through each leg: a cylinder longer than the leg is thick, so it cuts right through
screw = Cylinder(hole / 2, thickness * 3)
bracket -= Pos(base_length - hole_inset, 0, thickness / 2) * screw
side = Pos(thickness / 2, 0, wall_height - hole_inset) * Rot(0, 90, 0)
bracket -= side * screw

if __name__ == "__main__":
    export_stl(bracket, "bracket.stl")     # the mesh your slicer prints from
    export_step(bracket, "bracket.step")   # the exact shape, for other CAD apps
    print("Saved bracket.stl and bracket.step")
    show(bracket)                          # sends it to OCP Viewer in your browser
