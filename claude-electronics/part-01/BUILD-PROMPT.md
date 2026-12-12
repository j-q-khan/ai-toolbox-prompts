# Claude build prompt: KiCad with Claude (Claude for Electronics, Part 1)

Paste this into Claude Code, started in the folder that holds a COPY of a KiCad demo design (KiCad: File, Open Demo Project, then File, Save As under a new name), with a KiCad MCP server you chose, checked and added yourself. It only checks and explains: it changes nothing until you say so. Written from KiCad's docs, the two servers' READMEs and Anthropic's Claude Code docs, checked 2026-12-12. Nothing here was run for the video.

Goal: use the KiCad MCP server I added to run KiCad's electrical rules check (ERC) on the schematic in this folder, and explain every warning in plain words, without changing anything.
Steps, in order:
1. Tell me in one sentence which KiCad MCP server you can reach and which of its tools run ERC or trace connections. If you can't reach one, stop and tell me to check it with claude mcp list. Don't install anything.
2. Tell me the path of the .kicad_sch file you'll check, and confirm it's in this folder. If there is more than one, ask me which. If the folder looks like my only copy of a design rather than a copy, stop and ask.
3. Run ERC on that schematic, read-only, and list every warning and error, one line each.
4. For each one, explain in plain words what it means, which part and which pins are involved (reference and pin number), and how I could check it myself in KiCad.
5. Then trace all connections from one chip I name (for example U1) and list them, so I can compare them with the warnings.
6. Suggest fixes as a numbered list, and wait. Don't edit, save, move or delete any file until I reply with the number of the fix I approve.
Safety: work only on files in this folder. Don't open, change or export any other design. Don't install, download or sign in to anything. If a tool fails, show me the error and stop; don't retry in a loop. Remind me that ERC can't prove the circuit works, and that I should check every pin against each part's own datasheet before I power anything.
Output: the server and tools you used, the warning list with plain-words explanations, the traced connections, then the numbered fix list.
