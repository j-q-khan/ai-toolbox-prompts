# Full code: build123d with Claude Code: Parametric Parts and a Gridfinity Bin

The words typed in this video, the two Python files and a checklist, written from build123d's docs, OCP Viewer's README and gridfinity_build123d's README, docs and source (checked 2026-11-29). They were written from the docs, not run for this video.

### 1. build123d-claude-prompts.txt
```
# Paste each prompt on its own into Claude Code, started in a new, empty folder for your parts.
# The lines starting with # are notes for you: don't paste them.
# Written from build123d's docs, checked 2026-11-29. Not run for the video.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

# 1. Setup (Python 3.14 installed from python.org first; a new folder, not your CadQuery one):
Set up build123d in this folder. Use Python 3.14 (any version from 3.11 to 3.14 works, but not 3.15):
on Windows py -V:3.14, on a Mac python3.14, and if you can't find one, stop and tell me.
Make a new virtual environment called .venv here (don't reuse one from another folder),
upgrade pip inside it, then install build123d and ocp-viewer with pip inside it,
and ask me before each install.
Then run build123d's own check inside it, which should print 6.0, and tell me which Python version it uses.

# 2. Start the viewer yourself, in a second terminal in the same folder, and leave it running.
#    Windows (PowerShell):  .venv\Scripts\python -m ocp_viewer
#    Mac (Terminal):        .venv/bin/python -m ocp_viewer
#    Then open the link it prints (by default http://127.0.0.1:3939) in your browser.

# 3. The bracket (made-up sizes; measure your own shelf and screws):
Write a build123d script called bracket.py in algebra mode for an L-bracket:
30 mm wide, a 40 mm leg that lies flat and a 40 mm leg that stands up, both 4 mm thick,
a 6 mm fillet in the inside corner,
and a 4.5 mm screw hole in each leg, 12 mm in from its end.
Put every size at the top as a named number.
Pick the corner edge by description, not by number, and print how many edges you found before you fillet.
Save bracket.stl and bracket.step, send it to OCP Viewer with show,
and run it with the virtual environment's Python.

# 4. If the edge count isn't 6:
The edge count isn't 6. Show me the edges you selected before you fillet anything.

# 5. The Gridfinity bin (Git must be installed):
Install gridfinity_build123d into the virtual environment with pip from https://github.com/Ruudjhuu/gridfinity_build123d,
and ask me first (it needs Git).
Then write gridfinity_bin.py: a Gridfinity bin 2 grid squares by 1, 3 height units tall,
with 2 equal compartments side by side, every size a named number at the top,
saved as an STL and a STEP file. Run it with the virtual environment's Python.

# 6. If the bin stops with an error:
Here's the whole error. Explain what it means before you change anything.

# 7. A label ledge in every compartment:
Give each compartment of the bin a Label from gridfinity_build123d, then run it again.
```

### 2. build123d-claude-checklist.md
```
# build123d with Claude Code: checklist (facts checked 2026-11-29)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Python 3.14 (build123d 0.13.0 requires 3.11 to 3.14; 3.15 isn't supported yet). Installing it: the CadQuery video, CAD with Claude Part 3.
- [ ] Claude Code installed (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o).
- [ ] Git installed, for the Gridfinity library (pip installs it from GitHub).
- [ ] A new, empty folder: not the one you used for CadQuery. CadQuery 2.8 and build123d 0.13 want different builds of the same geometry engine, so each gets its own virtual environment.

## Set up
- [ ] Open a terminal in the folder (PowerShell on Windows, Terminal on Mac), type claude, paste the setup prompt.
- [ ] Claude Code asks before each command ("Do you want to proceed?"): check it's making .venv or installing build123d and ocp-viewer.
- [ ] The check prints 6.0: python -c "from build123d import *; print(Box(1, 2, 3).volume)"

## If you'd rather type it yourself (inside your parts folder)
- [ ] Windows (PowerShell):
      py -V:3.14 -m venv .venv
      .venv\Scripts\python -m pip install --upgrade pip
      .venv\Scripts\python -m pip install build123d ocp-viewer
- [ ] Mac (Terminal):
      python3.14 -m venv .venv
      .venv/bin/python -m pip install --upgrade pip
      .venv/bin/python -m pip install build123d ocp-viewer

## See it
- [ ] In a second terminal in the same folder, start OCP Viewer and leave it running:
      Windows: .venv\Scripts\python -m ocp_viewer
      Mac:     .venv/bin/python -m ocp_viewer
- [ ] Open the link it prints (by default http://127.0.0.1:3939) in your browser.

## The bracket (algebra mode)
- [ ] Ask for algebra mode: shapes are values, + joins, - cuts, * puts a shape in place.
- [ ] Every size at the top as a named number.
- [ ] Edges picked by description, never by number; the count printed before the fillet (an L has 6 edges across its width).
- [ ] You get bracket.stl (for your slicer) and bracket.step (for other CAD apps).

## The Gridfinity bin
- [ ] gridfinity_build123d (MIT, by Ruudjhuu on GitHub) has no releases; pip installs it from GitHub:
      Windows: .venv\Scripts\python -m pip install git+https://github.com/Ruudjhuu/gridfinity_build123d
      Mac:     .venv/bin/python -m pip install git+https://github.com/Ruudjhuu/gridfinity_build123d
- [ ] Its last change was Feb. 27, 2026, before build123d 0.13.0 (Sept. 21, 2026). If it errors, give Claude the whole error.
- [ ] Gridfinity's grid squares are 42 mm; a height unit is 7 mm in this library.
- [ ] Label in each compartment: Compartment(Label()), from the library's docs.

## text-to-cad (a community skill listed in build123d's docs)
- [ ] Its installer pipes a script from the internet into your shell, adds a plugin to each agent app it finds, turns on automatic updates, and sends usage stats and crash reports by default (its README says without your files, paths or prompts).
- [ ] Not needed for this video. If you try it, do it in a container first (the installer changes your whole computer, not one folder), and look at the script before you run it.

Sources: build123d.readthedocs.io installation, hello_world, builder_and_algebra, selecting_and_finishing, external ; pypi.org build123d, cadquery, cadquery-ocp-novtk, ocp-viewer ; github.com/bernhard-42/ocp_viewer ; github.com/Ruudjhuu/gridfinity_build123d ; pip.pypa.io vcs-support ; github.com/earthtojake/text-to-cad ; code.claude.com/docs permissions and skills
```

### 3. bracket.py
```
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
```

### 4. gridfinity_bin.py
```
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
```
