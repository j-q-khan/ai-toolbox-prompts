# Full code: Cursor Rules vs Skills: Teach Cursor AI Your Project

A starter rule, an AGENTS.md and a skill, written for this video to Cursor's documented formats (checked 2026-11-28), with the details of a made-up bakery website; plus Cursor's own "Always applied" example rule, quoted exactly, to learn from. Nothing was installed or run for this video. Use the rule or AGENTS.md for the same instructions, not both. Make the files in Cursor's own file list, which keeps names that start with a dot exactly as typed: .cursor/rules/test-bakery-basics.mdc (or make the rule with the command palette's New Cursor Rule and paste the text in), AGENTS.md at the top of your folder, and .cursor/skills/check-site/SKILL.md. If you save from Notepad instead, set the box called Save as type to All files; on a Mac, in TextEdit, choose Format, then Make Plain Text, before you paste and save.

### .cursor/rules/test-bakery-basics.mdc
```
---
alwaysApply: true
---

- Keep every style in style.css, never inside index.html
- Use plain HTML and CSS only: no scripts, no outside links
- Use only the dummy details already on the page
- Before editing two or more files, list them and ask first
```

### AGENTS.md
```
# Test Bakery website

## What this folder is
- A one-page website for a made-up bakery
- Files: index.html (the page) and style.css (its styles)

## How to work here
- Plain HTML and CSS only: no scripts, no outside links
- Keep every style in style.css
- Ask before deleting or renaming any file
```

### .cursor/skills/check-site/SKILL.md
```
---
name: check-site
description: Checks the page for outside links, styles inside index.html and real personal details. Use when asked to check the site before sharing.
---

# Check the site

1. Open index.html and style.css.
2. List every link that leaves this folder.
3. List any style written inside index.html.
4. Check the page shows only dummy details.
5. Report a short list; change nothing until I say yes.
```

### docs-example-always.mdc
```
---
alwaysApply: true
---

- All source files must include the company copyright header
- When you are unsure about implementation details, read the relevant
  source files before proposing changes
- Never modify generated files in the `dist/` or `build/` directories
```
