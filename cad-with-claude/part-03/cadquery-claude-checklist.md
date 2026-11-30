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
