# CAD with Claude, Part 4: build123d with Claude Code

Files for the video "build123d with Claude Code: Parametric Parts and a Gridfinity Bin" (facts checked 2026-11-29).

- `build123d-claude-prompts.txt`: the setup prompt (a new virtual environment with build123d and OCP Viewer, asking before each install), the command to start OCP Viewer yourself, the bracket prompt, the Gridfinity bin prompt, and the follow-ups from the video (the edge count, the whole error, a Label in each compartment).
- `bracket.py`: a parametric L-bracket in build123d's algebra mode. Every size is a named number at the top; it picks the inside corner edge by description, prints the edge count before the fillet, saves `bracket.stl` and `bracket.step`, and sends the bracket to OCP Viewer.
- `gridfinity_bin.py`: a 2 by 1 Gridfinity bin, 3 height units tall, with two compartments, using the community library gridfinity_build123d (MIT, by Ruudjhuu on GitHub). It saves `bin_2x1x3.stl` and `bin_2x1x3.step`.
- `build123d-claude-checklist.md`: the checklist, from Python 3.14 and Git to the viewer, the bracket, the bin and what the text-to-cad installer does, including the commands if you'd rather type them yourself.
- `BUILD-PROMPT.md`: the full Claude build prompt from the video, which does it all in one go and never installs a skill.
- `CODE.md`: the same files as they appear in the video's Full code.
- `SOURCES.md`: every source, with the date it was checked.

Use Python 3.11 to 3.14 (build123d 0.13.0 doesn't support 3.15 yet), in a new folder with its own virtual environment: CadQuery 2.8 and build123d 0.13 want different builds of the same geometry engine. The Gridfinity library installs from GitHub, so Git must be installed; it has no releases, and its last change (Feb. 27, 2026) came before build123d 0.13.0. Everything here was written from build123d's docs, OCP Viewer's README, gridfinity_build123d's README, docs and source, pip's docs and Claude Code's docs, not run for the video: read every line before you use it, and try it in a new, empty folder first. The sizes are made-up examples, so measure your own shelf and screws. text-to-cad is shown in the video, not installed: its installer pipes a script into your shell and changes your whole computer, not one folder, so if you try it, use a container first. Not affiliated with the build123d project, gridfinity_build123d, Gridfinity, text-to-cad, Anthropic, Claude, the Python Software Foundation, GitHub or Microsoft.

Prompts and code are free to use (MIT licence).
