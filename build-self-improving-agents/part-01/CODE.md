# Full code: Self-Improving Agents with Claude Code: How to Build One

This video's files, written from Claude Code's docs pages "How Claude remembers your project" and "Hooks guide" (checked 2026-12-21); not run. The lessons section goes in `CLAUDE.md` at your repo's root (shared with everyone who clones it) or `~/.claude/CLAUDE.md` (only yours); keep the whole file under 200 lines. The Stop hook goes in `.claude/settings.json` and is the docs' own agent-hook example (agent hooks are experimental); Claude Code ends the turn after eight blocks in a row. What each part does is at the end of CODE.md in the GitHub folder.

### CLAUDE.md (lessons section)
```
## Lessons (approved by a person)
One line per lesson. When I correct you, propose a line here and wait for my yes.
Never edit this section without my yes. I delete lessons that no longer fit.

- Sort report weeks oldest first.
```

### .claude/settings.json (Stop hook, from the docs' hooks guide)
```
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "agent",
            "prompt": "Verify that all unit tests pass. Run the test suite and check the results. $ARGUMENTS",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```
