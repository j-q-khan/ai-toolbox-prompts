# Claude build prompt: CadQuery with Claude Code (CAD with Claude, Part 3)

Paste this into Claude Code, started in a new, empty folder, after you've installed Python 3.14 from python.org (any version from 3.11 to 3.14 works; 3.15 doesn't yet). It sets up CadQuery in a virtual environment in that folder, writes a parametric snap-in desk cable clip from made-up sizes, saves an STL and a STEP file, and asks before it installs anything. Written from CadQuery's docs, checked 2026-11-29. Nothing here was run for the video.

Goal: in this folder, write a CadQuery script for a snap-in desk cable clip with every size as a named number, and save it as an STL for my slicer and a STEP file for other CAD apps.
Steps, in order:
1. Find Python 3.14 on this computer (on Windows try py -V:3.14, on a Mac python3.14). If you only find 3.15 or newer, or nothing from 3.11 to 3.14, stop and tell me to install Python 3.14 from python.org.
2. Tell me your plan in up to five short steps, then wait for my OK.
3. When I say OK, make a virtual environment called .venv in this folder with that Python, upgrade pip inside it, then install cadquery with pip inside it. Ask me before each command that installs anything, and install nothing outside .venv.
4. Run CadQuery's install test with the virtual environment's Python: import cadquery, then print the first few lines of cadquery.Workplane('XY').box(1,2,3).toSvg(). If it fails, show me the error and stop.
5. Write cable_clip.py: a block 70 by 20 by 12 mm with its four upright edges filleted (3 mm), three round channels running front to back for 6 mm cables (channel diameter 6.5 mm, 15 mm apart, the top of each 1 mm below the top face), a slot from the top 1.5 mm narrower than the channel above each one so the cable snaps in, and a counterbored hole at each end for a 3.5 mm screw (counterbore 7 mm wide and 3 mm deep, 7.5 mm in from the end). Put every size at the top as a named number with a short note, and make the slot width follow the cable size. Export only when the file is run directly, as cable_clip.stl and cable_clip.step.
6. Run it with the virtual environment's Python, check both files exist, and list every size you used, in mm, so I can check them against my ruler.
7. Stop there, and tell me how to change the cable size.
Safety: work only in this folder. Don't install anything outside .venv, don't use sudo or administrator rights, don't change system settings or files outside this folder, and don't delete anything. The sizes are made-up examples: don't ask for my name, address or any account. Ask before anything you're not sure about.
Output: the plan, the install test result, the Python version, the list of sizes, and the two file names.
