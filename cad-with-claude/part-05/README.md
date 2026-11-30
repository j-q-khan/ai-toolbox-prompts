# CAD with Claude, Part 5: OpenSCAD vs CadQuery vs build123d

Files for the video "OpenSCAD vs CadQuery vs build123d: Which Code CAD Works Best with AI?" (facts checked 2026-11-30).

- `code-cad-prompts.txt`: the prompt that builds the same small box (40 by 30 by 15 mm, rounded upright edges, a 6 mm hole) in OpenSCAD, CadQuery and build123d, each in its own folder, plus the follow-ups from the video (let Claude Code save the OpenSCAD STL itself with openscad -o, and open a STEP file you already have).
- `code-cad-comparison.md`: the comparison sheet: which to start with, the versions when checked, the language, the file you get (STL and STEP), rounded edges in each project's own docs, how Claude Code checks its work, and setup.
- `BUILD-PROMPT.md`: the full Claude build prompt from the video, which does the three-way comparison in one go and asks before it installs anything.
- `CODE.md`: the same files as they appear in the video's Full code.
- `SOURCES.md`: every source, with the date it was checked.

When checked on Nov. 30, 2026: OpenSCAD's newest full release was 2021.01, with the 2026.11 release candidate (RC1) on its downloads page; CadQuery was 2.8.0 and build123d 0.13.0. Use Python 3.11 to 3.14 for the two Python toolkits (3.15 isn't supported yet), with one virtual environment per toolkit in its own folder: CadQuery 2.8 and build123d 0.13 need different versions of the same geometry engine. OpenSCAD is installed from openscad.org; the prompt never installs it for you. Everything here was written from OpenSCAD's site and manual, CadQuery's docs and build123d's docs, not run for the video: read every line before you use it, and try it in a new, empty folder first. The sizes are made-up examples. Not affiliated with the OpenSCAD, CadQuery or build123d projects, Anthropic, Claude, the Python Software Foundation or GitHub.

Prompts and code are free to use (MIT licence).
