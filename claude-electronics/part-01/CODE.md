# Full code: KiCad with Claude: Design a PCB and Review Your Schematic (KiCad MCP)

The prompts said in this video and a side-by-side of the two community servers, written from the servers' READMEs, KiCad's docs and Anthropic's docs (checked 2026-12-12). They were written from the docs, not run for this video.

### 1. kicad-claude-prompts.md
```
# KiCad with Claude: review prompts (checked 2026-12-12)
# Use these in Claude Code with a KiCad MCP server you chose, checked and added.
# Work on a COPY of your design (KiCad main window: File, Save As). Back it up first.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.
# Change MyBoard.kicad_sch to your own schematic's file name, and U1 to a chip on your schematic.

## From Seeed Studio's README (github.com/Seeed-Studio/kicad-mcp-server)
Run ERC on MyBoard.kicad_sch and show me any errors
Generate a netlist from MyBoard.kicad_sch
Trace all connections from U1
Are there any unconnected pins?

## From mixelpixx's README (github.com/mixelpixx/KiCAD-MCP-Server)
Run a design rule check and show me any violations.

## Ours, written for this video
Explain each ERC warning in plain words, with the pins involved. Don't change anything.
For each warning, tell me how I can check it myself in KiCad.
List the fixes you'd suggest as a numbered list, and wait for me to pick one before you edit anything.

# Reminder: ERC can't prove the circuit works (KiCad's guide says so).
# Check every pin against each part's own datasheet before you power anything.
# This series stays with battery and USB-powered boards. Never work on mains wiring.
```

### 2. kicad-mcp-servers-compared.md
```
# Two community KiCad MCP servers, side by side (checked 2026-12-12)
# Neither is made by KiCad. Both are other people's code that runs on your computer.
# Read each README yourself before installing. Last push = the last change on GitHub, not a release.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## mixelpixx/KiCAD-MCP-Server
- Maker: GitHub user mixelpixx
- Licence: MIT (README and GitHub agree)
- Last push: 2026-12-07
- KiCad versions: 9 and 10 (README)
- Runs as: a Python and TypeScript MCP server; works through KiCad's Python API, with an experimental IPC backend
- What it can do on your machine (README): set up designs, edit schematics, place parts, route tracks, run ERC and DRC, export files; it writes to your design files
- Note (README): schematic edits are refused while the schematic is open in KiCad
- Install first (README, Prerequisites): "KiCAD 9.0 or higher" with its Python module (pcbnew), "Node.js 18 or Higher", "Python 3.9 or Higher", then build the server as its README says.
- Claude Code setup: copy the whole command from the README's "Claude Code" section. It starts with the line
    claude mcp add --scope user kicad
  and its --env lines hold paths for your own computer, so it can't be copied from here.
- README: "Claude Code does not read the Claude Desktop configuration file".
- Check it (README): "Verify with claude mcp list — the server should report ✔ Connected."

## Seeed-Studio/kicad-mcp-server
- Maker: Seeed Studio
- Licence: the README says MIT, but GitHub detects no licence file (license: null)
- Last push: 2026-10-22
- KiCad versions: 8.0 or later, 9.0 or 10.0 recommended (README)
- What it can do on your machine (README): analyse schematics, inspect boards, trace connections, run ERC and DRC through kicad-cli, generate embedded code; it can also create designs, add parts and wires, and export Gerber files
- Notes (README): schematic editing is experimental; KiCad must be closed and reopened to see file changes; "Use KiCad GUI for design work."
- Install first (README, Step 2): install the package into KiCad's own Python, for example on Windows with KiCad 10:
    "C:\Program Files\KiCad\10.0\bin\python.exe" -m pip install fastmcp
    "C:\Program Files\KiCad\10.0\bin\python.exe" -m pip install -e .
  (the second line runs inside the server's downloaded folder; see the README)
- Claude Code setup (README, Windows with KiCad 10's own Python):
    claude mcp add kicad -s user -- "C:\Program Files\KiCad\10.0\bin\python.exe" -m kicad_mcp_server
- Claude Code setup (README, fallback with your system Python):
    claude mcp add kicad -s user -- python -m kicad_mcp_server

## An older one
- lamaalrajih/kicad-mcp: MIT, last push 2025-10-17, before KiCad 10 came out.

## Before you connect any of them
- KiCad, about its own plugin manager: "Packages may install code that runs on your computer."
- Anthropic: "Verify you trust each server before connecting it. Servers that fetch external content can expose you to prompt injection risk."
- Claude Code needs a paid Claude plan: "The free claude.ai plan does not include Claude Code access."

Sources: github.com/mixelpixx/KiCAD-MCP-Server ; github.com/Seeed-Studio/kicad-mcp-server ; github.com/lamaalrajih/kicad-mcp ; docs.kicad.org/10.0/en/kicad/kicad.html ; code.claude.com/docs/en/mcp ; code.claude.com/docs/en/setup
```
