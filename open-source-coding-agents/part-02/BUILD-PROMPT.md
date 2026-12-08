# Claude build prompt: Cline in VS Code: Set It Up and Choose What It Does Without Asking

Part 2 of the Open-Source Coding Agents series. This has Claude (the Claude app or Claude Code, any plan) write you a starter rules file for Cline, the open-source coding agent for VS Code, plus a one-page checklist for setting Cline's auto-approve so it asks before it edits. Cline reads rules from a .clinerules folder in your workspace (Cline's docs: "Rules are markdown files that provide persistent instructions across all conversations."). Written 2026-12-08 from Cline's own docs and its version 4.1.28 code; nothing here was run for the video. Copy everything between the two lines into Claude.

---

I use Cline, the open-source coding agent extension for VS Code (version 4.1.28 or later). Help me write a starter Cline rules file for one of my code folders, and a short checklist for setting Cline's auto-approve to ask first.

First, ask me these questions, one message, numbered, and wait for my answers:
1. What languages and frameworks does this folder use?
2. What command runs the tests (or "none")?
3. What command formats or lints the code (or "none")?
4. Which files or folders must Cline never change (for example secrets, generated files, migrations)?
5. Anything Cline should always do or never do (style, comments, commit messages)?

Then write two things.

Part A: the rules file. Give me one Markdown file to save as .clinerules/coding.md at the top of my folder (create the .clinerules folder if it isn't there). Keep it under 40 lines, in plain sentences, with these headings:
- What this code is (one or two lines from my answers)
- How to check your work (my test and lint commands, and "run the tests after each change" if I gave a test command)
- Never touch (my list, one item per line, plus: never print or commit keys, passwords or .env files)
- How to work (make small changes, explain the plan before large edits, ask before deleting files, ask before running commands that install packages or change data)
- My preferences (from question 5)
Don't invent commands, paths or tools I didn't give you. If I said "none" for a command, leave that line out.

Part B: the auto-approve checklist, at most 12 lines, for me to follow in VS Code:
- Open the Cline panel, then the Auto-approve bar in the chat, which opens the menu "Let Cline take these actions without asking for approval."
- Its five switches in version 4.1.28 are: Read files, Edit files, Execute commands, Fetch web content, Use MCP servers. In that version's code, all but Execute commands start on.
- To approve every edit: turn Edit files off. Leave Execute commands off.
- Decide on Fetch web content and Use MCP servers: turn them off if I don't want Cline using the web or outside tools without asking.
- Start big jobs in Plan mode (Cline can look and discuss but not change files), then switch to Act. The switch is at the bottom of the chat box, and Ctrl/Cmd + Shift + A toggles it.
- Checkpoints are on by default: if a change goes wrong, click Restore on that step, then Restore Files.
- Note that Cline's docs page on auto-approve still shows an older menu, and switch names can change between versions, so check the menu in my own copy.

End with one line telling me where to save the rules file and that Cline lists detected rules in its Rules panel, where each can be turned on or off.

---
