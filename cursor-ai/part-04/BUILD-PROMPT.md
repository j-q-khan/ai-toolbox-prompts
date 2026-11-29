Paste this into Claude Code in the folder you want Cursor to learn about. It writes a starter Cursor rule, an AGENTS.md and one skill for that folder, built on Cursor's documented formats, and it asks before saving anything. Written for the Cursor AI series, checked 2026-11-28. Nothing here was run for the video.

Goal: write three files that teach Cursor's Agent how this folder works: a project rule in .cursor/rules/, an AGENTS.md at the top of the folder, and one skill in .cursor/skills/.
Steps, in order:
1. Look at the file names in this folder (names only, plus any README.md), and ask me three short questions: what the folder is for, the three things the Agent should always do or never do here, and one job with steps I repeat often.
2. Before writing anything, show me the full text of all three files and wait for me to say yes.
3. Write .cursor/rules/house-rules.mdc in this exact shape: a first line of three dashes, then the line alwaysApply: true, then a line of three dashes, then a blank line, then my three things as short bullet points starting with a dash. Keep it under 20 lines. The file must end in .mdc, because Cursor ignores a plain .md file in .cursor/rules.
4. Write AGENTS.md at the top of the folder: plain markdown, no frontmatter, a heading with the folder's name, a short section saying what the folder is, and a section with the same three things as bullets.
5. Pick a skill name for my repeated job using only lower case letters, numbers and hyphens, and write .cursor/skills/that-name/SKILL.md. It starts with a first line of three dashes, then name: that-name (exactly the folder's name), then a description line saying what the skill does and when to use it, then a line of three dashes. Under that, a heading and the steps as a numbered list, ending with a step that reports what it found and changes nothing until I say yes.
6. If any of the three files already exists, don't overwrite it: show me the difference and ask.
7. Tell me to use either the rule or AGENTS.md for the same instructions, not both, and that the rule's frontmatter can later be changed with the type menu in Cursor.
Safety: work only in this folder; open nothing outside it; don't run, install or download anything; never put a password, key or personal detail in any file.
Output: the three file paths and their full text.
