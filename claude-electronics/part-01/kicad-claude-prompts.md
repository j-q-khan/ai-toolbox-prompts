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
