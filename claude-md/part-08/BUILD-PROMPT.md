# Claude build prompt: CLAUDE.md Explained: How to Set Up the File Claude Code Reads Every Session (With Examples)

A bonus video in the Claude Code for Beginners series (after Part 7). Copy everything below the line into Claude Code.

---

Paste this into Claude Code, started inside the code folder you want a CLAUDE.md for. It drafts a new file, or trims the one you have, and asks before saving anything. Written from Anthropic's Claude Code docs, checked 2026-12-05. Nothing here was run for the video.

Goal: give this folder a short CLAUDE.md that holds only what you can't work out from the code, and show me how to check that it loaded.
Rules: explain any new word in one plain sentence. Show me the whole file before you save it and wait for my yes. Don't run, install or delete anything, don't go online, and change no file except CLAUDE.md in this folder.
Steps, in order:
1. Look around this folder: the files, how it's built and tested, and any CLAUDE.md, CLAUDE.local.md or AGENTS.md already here. Tell me what you found in a few lines.
2. If there's no CLAUDE.md, draft one. If there is one, propose cuts instead, line by line, saying why for each.
3. Keep the file under 200 lines, under three headings: Commands, Conventions and Gotchas. Include the exact commands to test, typecheck and lint, and to run one test file; places where the code is misleading; decisions that aren't written down anywhere in the code; and anything I've had to correct twice.
4. Leave out anything you could work out from the code, any long description of the folder layout, and any line written in capitals or marked IMPORTANT. Make every line concrete, like "Use 2-space indentation", not "Format code properly".
5. If an AGENTS.md is here, ask me whether to start the file with an @AGENTS.md line so both files are used, and tell me that otherwise only CLAUDE.md is loaded.
6. If a rule must hold every time, don't put it in CLAUDE.md as a command to obey; tell me it needs a hook or a deny rule instead, and list it separately.
7. Show me the whole file and wait for my yes before saving. Then tell me to type /context all and look for CLAUDE.md under Memory files.
Output: the saved CLAUDE.md, its line count, and a list of anything you suggested moving to a hook, a deny rule, a skill or a rules file.
