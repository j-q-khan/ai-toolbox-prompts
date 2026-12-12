Paste this into Claude Code or another A.I. assistant that can run commands on your computer. It asks before each step and only touches the one folder you name. Written from the multica-ai/andrej-karpathy-skills README, checked 2026-12-12. Nothing here was run for the video.

Goal: add the "Karpathy-Inspired Claude Code Guidelines" (Jiayuan Zhang's CLAUDE.md, four rules: Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution) to the CLAUDE.md of one folder I work in, without losing anything already in it.
Steps, in order. Show me each command and wait for my yes before running it:
1. Ask me which folder to use. Check, read-only, that it exists and whether it already has a CLAUDE.md. If it has one, show me how long it is and whether it already contains the heading "## 1. Think Before Coding"; if it does, stop and tell me the rules are already there.
2. Download https://raw.githubusercontent.com/multica-ai/andrej-karpathy-skills/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md (the repo's latest commit on 2026-12-12) into memory or a temporary file, and show me its first 15 lines so I can see it's the guidelines.
3. If the folder has no CLAUDE.md: save the download as CLAUDE.md there.
   If it has one: first copy it to CLAUDE.md.backup-<today's date and time> in the same folder and show me the backup exists; then add a blank line and the downloaded text to the END of CLAUDE.md. Never write over the existing file.
4. Show me the last 20 lines of CLAUDE.md, and tell me how to undo (delete CLAUDE.md and rename the backup back).
5. Tell me to start a new Claude Code session in that folder, type /context all, and look for CLAUDE.md under Memory files.
6. Ask whether I want to add my own rules for this folder under the four (the README says they're meant to be merged with project-specific instructions). If yes, ask me for them and add them under a heading "## Project-Specific Guidelines".
Safety: touch no other file or folder, never use sudo or administrator rights, run no code from the download (it's a text file), and send nothing anywhere. If a step fails, stop and show me the error.
Output: what you changed, the backup's name (if any), and the undo steps.
