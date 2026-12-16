# Full code: Agent Routing: Send Each Job to the Right Model

This video's file, our own, written from the docs above (checked 2026-12-15). It's a Claude Code subagent file, not a program: Claude hands it page checks because of its description, and runs it on Opus because of its model line. The routing table and the researcher and writer files are in `guide/agent-orchestration-github/part-06/README.md`. It goes in `.claude/agents/`.

### .claude/agents/checker.md
```
---
name: checker
description: Checks a mug page against its facts. Use only for page checks.
tools: Read
model: opus
---

Compare the page with the facts you're given.
Return a list of problems, or "no problems". Change nothing.

Example from "Agent Routing". The shop is invented.
From Claude Code's docs, 2026-12-15. Not run.
```
