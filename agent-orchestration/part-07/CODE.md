# Full code: Parallel Agents in Claude Code: One Git Worktree per Agent

This video's file, our own, written from the docs above (checked 2026-12-15). It's a `.worktreeinclude` file, not a program: it goes at your repository root, uses `.gitignore` syntax, and Claude Code copies every file it lists that is also gitignored into each new worktree it creates. The two short blocks after it, shown on 02b and 03b, are also in `guide/agent-orchestration-github/part-07/README.md`: the settings block (`worktree.baseRef`, merged into your settings file) and the writer subagent (`isolation: worktree`, in `.claude/agents/`).

### .worktreeinclude
```
.env
.env.local

# Example from "Parallel Agents in Claude Code". The shop is invented.
# From Claude Code's docs, 2026-12-15. Not run.
```

### .claude/settings.json (merge into yours)
```
{
  "worktree": {
    "baseRef": "head"
  }
}
```

### .claude/agents/writer.md
```
---
name: writer
description: Writes one mug page from a list of facts and saves it in pages/. Use for writing mug pages.
tools: Read, Write
isolation: worktree
---

Write the page for the one mug you're given, from its facts only.
Save it in pages/, named after the mug. Don't publish anything.

Example from "Parallel Agents in Claude Code". The shop is invented.
From Claude Code's docs, 2026-12-15. Not run.
```
