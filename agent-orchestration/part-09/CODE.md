# Full code: Agent Memory Explained: What AI Agents Remember, and Where

This video's file, our own, written from Claude Code's docs (checked 2026-12-15). It's a subagent file, not a program: it goes in `.claude/agents/` in your repo, and `memory: project` gives the checker its own notes folder, `.claude/agent-memory/checker/`. Example, not run.

### .claude/agents/checker.md
```
---
name: checker
description: Checks one mug page against the shop's rules. Use after the writer saves a page.
tools: Read
memory: project
---

Before you check, look in your memory for mistakes you've found before.
After each check, save any new mistake to your memory in one line.
```
