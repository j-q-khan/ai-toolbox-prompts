Paste this into Claude Code in the folder you want the agent rules for (or an empty test folder). It writes a starter AGENTS.md, one rule with a trigger and one skill for that folder, in the formats Google's Antigravity docs give, after asking you first. It downloads nothing, signs in nowhere and runs no third-party code. Written for this video, checked 2026-11-28. Nothing here was run for the video.

Goal: write three Google Antigravity customization files for this folder, using only made-up example data.
Steps, in order:
1. Look at the file names in this folder only (don't open any file that might hold passwords or keys, such as .env). In two or three lines, tell me what kind of folder it looks like.
2. Ask me three questions and wait for my answers: what must the agent always do or never do here, what advice only matters for some tasks, and what job with several steps do I repeat.
3. Before you write anything, list the three files you'll create and their full text, and wait for me to say yes.
4. File 1: AGENTS.md at the top of this folder, plain Markdown, no frontmatter, one heading and at most six short bullet rules from my first answer.
5. File 2: .agents/rules/NAME.md, where NAME is a short lowercase name with hyphens. It must start on line one with three dashes, then the line trigger: model_decision, then a description line in double quotes saying when the rule applies, then three dashes, then the rule in at most six bullets from my second answer.
6. File 3: .agents/skills/NAME/SKILL.md, where NAME is a short lowercase name with hyphens. It must start on line one with three dashes, then name: NAME (the same as the folder), then a description line in double quotes, in the third person, that says what the skill does and when to use it, then three dashes, then numbered steps from my third answer. The skill must not run, download or install anything.
7. Use only dummy details in all three files, such as Test Bakery, 12 Example Street and test@example.com. Never put a real name, password, key or address in them.
8. When you're done, list the three file paths and say that the Antigravity App picks them up on the next message, and that I can check them in Settings, then my project under Projects, then Customizations.
Safety: write only these three files inside this folder; don't change, move or delete anything else, and don't install, download or run anything.
Output: the three file paths and a one-line summary of each file.
