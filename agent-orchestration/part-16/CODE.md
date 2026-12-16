# Full code: Self-Improving Agents: Can an AI Agent Learn From Its Own Mistakes?

This video's file, our own, written in the shape of a skill on Claude Code's "Extend Claude with skills" docs page (checked 2026-12-15). Example from "Self-Improving Agents"; the mug shop, `mugs/new.csv`, `notes/`, `drafts/` and `proposed.md` are invented; not run. A project skill goes in `.claude/skills/<name>/SKILL.md` in your repo (shared with everyone who clones it) or `~/.claude/skills/<name>/SKILL.md` (only yours), and runs as `/check-mug-page`, or loads when Claude decides the description fits. It changes no file except `proposed.md`; only a person moves a line into Lessons. What each part does is in `guide/agent-orchestration-github/part-16/README.md`.

### .claude/skills/check-mug-page/SKILL.md
```
---
name: check-mug-page
description: Checks one drafted mug page in drafts/ against mugs/new.csv before anything is published. Use when asked to check a mug page.
allowed-tools: Read Grep
---

Check the mug page you're given. Change no file except proposed.md in this folder.

1. Compare the page's name, price, size and colour with its row in mugs/new.csv.
2. Follow every line under Lessons.
3. Reply OK, or list each wrong price or claim with the line it's on.

## Lessons (approved by a person)
- Check every price against mugs/new.csv, not against notes/ or older drafts.

## When you find a new kind of mistake
Don't edit this file. Add one line to proposed.md in this folder: the mistake, the page, and the check that would have caught it. A person moves a line up into Lessons only after approving it.
```
