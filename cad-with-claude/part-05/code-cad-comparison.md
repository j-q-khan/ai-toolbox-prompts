# OpenSCAD vs CadQuery vs build123d with Claude: comparison sheet (facts checked 2026-11-30)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Which to start with
- [ ] Simple prints, and an STL is all you need: OpenSCAD (one app, script and model in one window).
- [ ] Rounded edges on any edge you pick, or a STEP file other CAD apps can edit: CadQuery (CAD with Claude Part 3 sets it up with Claude Code).
- [ ] You know some Python, and want every line easy to check: build123d in algebra mode (CAD with Claude Part 4).

## Versions, when checked (Nov. 30, 2026)
- OpenSCAD: newest full release 2021.01 (Feb. 7, 2021). The 2026.11 release candidate (RC1), a test version of the next release, was on openscad.org/downloads.html.
- CadQuery: 2.8.0 (June 20, 2026). build123d: 0.13.0 (Sept. 21, 2026).

## The language
- OpenSCAD: its own script language. Its about page: "something like a 3D-compiler that reads in a script file".
- CadQuery and build123d: Python toolkits, Python 3.11 to 3.14 (3.15 not yet). build123d's README: "derived from portions of CadQuery, but is extensively refactored and restructured into an independent framework".
- Licences: OpenSCAD, GPL version 2. CadQuery and build123d, Apache 2.0.

## The file you get
- STL (the mesh your slicer prints from): all three.
- STEP (the exact shape other CAD apps can edit): CadQuery and build123d. OpenSCAD's manual lists STL, OFF, AMF, 3MF, DXF, SVG, PNG, PDF and CSG, and no STEP.
- Kernel (the engine that does the geometry maths): Open Cascade for CadQuery and build123d; OpenSCAD's about page names CGAL. OpenSCAD's nightly builds offer "the new Manifold geometry engine in Preferences".

## Rounded edges (fillets), in each project's docs
- The difference is which edges each one can round. CadQuery and build123d fillet any edges you pick, in 3D. OpenSCAD's manual rounds a flat outline before it's pushed up, which works well for upright corners, like a box's; any other edge needs minkowski.
- CadQuery's quickstart, two lines: .edges("|Z") then .fillet(10.0)
- build123d's docs: pedestal = fillet(pedestal.edges().filter_by(Axis.Z), radius=corner_radius). Its operations reference: "Fillet the given sequence of edges or vertices", in 2D and 3D.
- OpenSCAD's manual, 2D: "Round: offset(r=+3) offset(delta=-3) rounds all outside (convex) corners", then linear_extrude.
- OpenSCAD's manual, 3D: "There is no offset() operators for 3D objects, but it may be coded using minkowski operator." and "Note that this is a very time consuming process."
- OpenSCAD's manual, minkowski, on rounding a flat box's edges: "minkowski is elegant."

## How Claude Code checks its work
- CadQuery and build123d: Claude Code runs the Python file with the folder's .venv Python, sees any error, and can print checks (an edge count before a fillet).
- OpenSCAD: openscad -o box.stl box.scad saves the STL from the terminal without opening the app (the manual's -o option). If Claude Code can't find openscad, tell it where OpenSCAD is installed.
- Help made for AI: build123d's docs list AI skills (see CAD with Claude Part 4, and look at any installer before you run it). None found on the OpenSCAD and CadQuery pages checked.

## Setup
- [ ] OpenSCAD: one download from openscad.org/downloads.html.
- [ ] CadQuery and build123d: Python 3.14, and one virtual environment per toolkit, in its own folder: CadQuery 2.8 and build123d 0.13 need different versions of the same geometry engine.

## Already have a STEP file?
- CadQuery: result = cq.importers.importStep("/path/to/step/block.stp")
- build123d: import_step(filename)

Sources: openscad.org about, downloads ; en.wikibooks.org OpenSCAD User Manual: Export, Tips and Tricks, Transformations, 2D to 3D Extrusion, command line ; cadquery.readthedocs.io intro, quickstart, importexport ; build123d.readthedocs.io hello_world, builder_and_algebra, selecting_and_finishing, operations, import_export, external ; github.com/gumyr/build123d ; api.github.com releases ; pypi.org cadquery, build123d
