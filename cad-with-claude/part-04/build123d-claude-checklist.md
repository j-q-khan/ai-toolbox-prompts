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
