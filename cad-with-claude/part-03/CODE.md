# Full code: CadQuery with Claude Code: Design 3D Prints in Python by Describing Them

The words typed in this video, the cable clip file and a setup checklist, written from CadQuery's docs, the Python docs and CQ-editor's wiki (checked 2026-11-29). They were written from the docs, not run for this video.

### 1. cadquery-claude-prompts.txt
```
# Paste each prompt on its own into Claude Code, started in a new, empty folder for your parts.
# The lines starting with # are notes for you: don't paste them.
# Written from CadQuery's docs, checked 2026-11-29. Not run for the video.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

# 1. Setup (Python 3.14 installed from python.org first):
Set up CadQuery in this folder. Use Python 3.14 (any version from 3.11 to 3.14 works, but not 3.15):
on Windows py -V:3.14, on a Mac python3.14, and if you can't find one, stop and tell me.
Make a virtual environment called .venv here, upgrade pip inside it,
then install cadquery with pip inside it, and ask me before each install.
Then run CadQuery's install test inside it and tell me which Python version it uses.

# 2. The part (made-up sizes; measure your own cables and screws):
Write a CadQuery script called cable_clip.py for a snap-in cable clip that screws under a desk:
a block 70 by 20 by 12 mm with rounded upright corners,
three round channels for 6 mm cables running front to back,
a slot 1.5 mm narrower than the channel above each one so the cable snaps in,
and a counterbored hole for a 3.5 mm screw at each end.
Put every size at the top as a named number.
Then run it with the virtual environment's Python and save cable_clip.stl and cable_clip.step.

# 3. Change a size:
Make the channels fit 8 mm cables.

# 4. Fresh files after a change:
Run cable_clip.py again.

# 5. Check the sizes against your ruler:
List every size you used, in mm.

# 6. If pip stops with an error:
Which Python version does the virtual environment use?
```

### 2. cadquery-claude-checklist.md
```
# CadQuery with Claude Code: checklist (facts checked 2026-11-29)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Python 3.14, not 3.15
- [ ] CadQuery 2.8.0's geometry package (cadquery-ocp) lists Python 3.10 to 3.14 on PyPI, and CadQuery itself needs 3.11 or newer: use 3.11 to 3.14.
- [ ] Windows: install the Python install manager from python.org (or the Microsoft Store), then in PowerShell type:
      py install 3.14
- [ ] Mac: python.org, Mac downloads, Python 3.14.10, Download macOS installer.

## Claude Code and a folder
- [ ] Claude Code installed (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o).
- [ ] A new, empty folder for your parts. Windows: right-click inside it, Open in Terminal. Mac: Terminal, type cd and a space, drag the folder in, Enter.
- [ ] Type claude and press Enter. Paste the setup prompt.
- [ ] Claude Code asks before each command ("Do you want to proceed?"): check it's making .venv or installing cadquery.

## If you'd rather type it yourself (inside your parts folder)
- [ ] Windows (PowerShell):
      py -V:3.14 -m venv .venv
      .venv\Scripts\python -m pip install --upgrade pip
      .venv\Scripts\python -m pip install cadquery
- [ ] Mac (Terminal):
      python3.14 -m venv .venv
      .venv/bin/python -m pip install --upgrade pip
      .venv/bin/python -m pip install cadquery
- [ ] CadQuery's docs also describe conda (mamba install cadquery), which they call the better tested option.

## Check it worked
- [ ] CadQuery's test prints raw SVG text: import cadquery, then cadquery.Workplane('XY').box(1,2,3).toSvg()

## Make the part
- [ ] Measure first. Describe what it is, what it attaches to and every size in mm.
- [ ] Ask for every size at the top as a named number.
- [ ] Run it: you get cable_clip.stl (for your slicer) and cable_clip.step (for other CAD apps).
- [ ] Keep cable_clip.py: CadQuery's docs say the only fully parametric format is the Python file.

## Look at it in CQ-editor 0.7.0
- [ ] Download it from https://github.com/CadQuery/CQ-editor/releases, extract the zip, double-click the program inside. The first start can take several seconds.
- [ ] Mac: the only build is CQ-editor-macos-arm64, for Macs with Apple chips, and its install page calls Mac support experimental and untested. If macOS blocks it, see MacOS workarounds on that page.
- [ ] File, Open, pick cable_clip.py, press F5. Left mouse button and drag to turn it.
- [ ] File, Automatic reload and preview: it redraws every time the file is saved.
- [ ] After a change, ask Claude to run the file again for fresh STL and STEP files.

## Before you print
- [ ] Ask Claude to list every size; check them against your ruler.
- [ ] Look at the snap gap in your slicer. Too tight? Change one number.
- [ ] Blocky curves? A smaller STL export tolerance (the default is 0.1) is smoother, with a bigger file.

Sources: cadquery.readthedocs.io installation, quickstart and importexport ; pypi.org cadquery and cadquery-ocp ; python.org downloads ; docs.python.org using Windows ; github.com/CadQuery/CQ-editor wiki and README ; code.claude.com/docs permissions
```

### 3. cable_clip.py
```
# cable_clip.py: a snap-in desk cable clip for three cables, for CadQuery 2.8.
# Every size is in millimetres. Change a number, save, and run the file again.
# Written from CadQuery's docs (checked 2026-11-29), not run for the video.
# Run it with Python 3.11 to 3.14 inside your virtual environment:
#   Windows: .venv\Scripts\python cable_clip.py
#   Mac:     .venv/bin/python cable_clip.py
import cadquery as cq

# The sizes: change any of these and run the file again
cable = 6.5           # cable diameter, plus 0.5 mm of room
gap = cable - 1.5     # the opening each cable squeezes through
slots = 3             # how many cables
pitch = 15.0          # distance between cable centres
length = 70.0         # left to right
depth = 20.0          # front to back
height = 12.0         # bottom to top
corner = 3.0          # radius of the rounded upright corners
screw = 3.5           # screw hole diameter
head = 7.0            # counterbore diameter, for the screw head
head_depth = 3.0      # how deep the screw head sits
screw_inset = 7.5     # screw hole centre, measured in from each end

# The block: rounded upright corners, and a counterbored screw hole at each end
x_screw = length / 2 - screw_inset
clip = (
    cq.Workplane("XY")
    .box(length, depth, height)
    .edges("|Z")
    .fillet(corner)
    .faces(">Z")
    .workplane()
    .pushPoints([(-x_screw, 0), (x_screw, 0)])
    .cboreHole(screw, head, head_depth)
)

# Where the cables go, centred left to right (for 3 slots: -15, 0 and 15)
xs = [(i - (slots - 1) / 2) * pitch for i in range(slots)]

# Round channels, front to back. The top of each one sits 1 mm below the top face.
channel_z = height / 2 - cable / 2 - 1.0
channels = (
    cq.Workplane("XZ")
    .pushPoints([(x, channel_z) for x in xs])
    .circle(cable / 2)
    .extrude(depth, both=True)
)

# A slot from the middle up through the top, narrower than the cable, so it snaps in
openings = (
    cq.Workplane("XY")
    .pushPoints([(x, 0) for x in xs])
    .rect(gap, depth + 2)
    .extrude(height)
)

result = clip.cut(channels).cut(openings)

if __name__ == "__main__":
    # Run with Python: save both files next to this script
    # Curves look blocky in the slicer? Use a smaller tolerance (default 0.1),
    # like result.export("cable_clip.stl", tolerance=0.05): smoother, bigger file.
    result.export("cable_clip.stl")     # the mesh your slicer prints from
    result.export("cable_clip.step")    # the exact shape, for other CAD apps
    print("Saved cable_clip.stl and cable_clip.step")
elif "show_object" in globals():
    # Opened in CQ-editor: show only the finished clip
    show_object(result)
```
