# Full code: Human in the Loop AI Agents: Where an Agent Must Stop and Ask

This video's file, our own, written from Claude Code's docs above (checked 2026-12-15). It's a project settings file for the invented mug shop: it goes in `.claude/settings.json` in the shop's folder. JSON has no comments, so the example label is here: Example from "Human in the Loop AI Agents"; the shop and `publish.sh` are invented; not run. The hook version is in `guide/agent-orchestration-github/part-10/README.md`.

### .claude/settings.json
```
{
  "permissions": {
    "ask": ["Bash(./publish.sh *)"]
  }
}
```
