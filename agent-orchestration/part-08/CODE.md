# Full code: Agent Handoff: Pass the Work On Without Losing the Thread

This video's file, our own, written from the docs above (checked 2026-12-15). It's a handoff note, not a program: a Markdown file in your repo that the first agent fills in and the next agent opens first. The writer subagent after it (our example, from Claude Code's docs; not run), shown on 02d, is also in `guide/agent-orchestration-github/part-08/README.md`; it goes in `.claude/agents/`.

### handoff.md
```
Goal: a product page for the blue mug, under 150 words.
Done: facts checked and saved in notes/blue-mug.md.
Open: the price isn't confirmed. Leave it out; don't guess.
Files: notes/blue-mug.md (the facts). Save the page in pages/.
Hand back: the page's path, and one line on anything you weren't sure of.

Example from "Agent Handoff". The shop is invented.
Written from the docs, 2026-12-15. Not run.
```

### .claude/agents/writer.md
```
---
name: writer
description: Writes one mug page from handoff.md and saves it in pages/. Use for writing mug pages.
tools: Read, Write
---

Open handoff.md first and follow it.
```
