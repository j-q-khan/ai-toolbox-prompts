# CAD with Claude, Part 3: CadQuery with Claude Code

Files for the video "CadQuery with Claude Code: Design 3D Prints in Python by Describing Them" (facts checked 2026-11-29).

- `cadquery-claude-prompts.txt`: the setup prompt (a virtual environment and CadQuery, asking before each install), the cable clip prompt, and the follow-ups from the video (change the cable size, run it again, list every size, check the Python version).
- `cable_clip.py`: a parametric snap-in desk cable clip for CadQuery 2.8. Every size is a named number at the top; run it with Python and it saves `cable_clip.stl` and `cable_clip.step`; open it in CQ-editor and it shows the clip.
- `cadquery-claude-checklist.md`: the checklist, from Python 3.14 to CQ-editor and the checks before you print, including the commands if you'd rather type them yourself.
- `BUILD-PROMPT.md`: the full Claude build prompt from the video, which does it all in one go.
- `CODE.md`: the same files as they appear in the video's Full code.
- `SOURCES.md`: every source, with the date it was checked.

Use Python 3.11 to 3.14: on 2026-11-29, CadQuery 2.8.0's geometry package (cadquery-ocp) had no build for Python 3.15. Everything here was written from CadQuery's docs, CQ-editor's wiki, python.org and the Python docs, and Claude Code's docs, not run for the video: read every line before you use it, and try it in a new, empty folder first. The clip's sizes are made-up examples, so measure your own cables and screws. Not affiliated with the CadQuery project, Anthropic, Claude, the Python Software Foundation, GitHub or Microsoft.

Prompts and code are free to use (MIT licence).
