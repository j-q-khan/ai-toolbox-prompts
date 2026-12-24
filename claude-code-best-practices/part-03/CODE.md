# Full code: Claude Code Auto Mode: Stop Approving Every Command | Rethinking Claude Code Best Practices

The guide's example deny rules, exactly as it gives them, checked 2026-12-23; not run for this video. They go in `.claude/settings.json` at the root of your repo. Adapt them: a wrong rule can block your own work, and a Bash rule only matches a command's text.

### claude-settings-deny-example.json
```
{
  "permissions": {
    "deny": [
      "Read(/.env)",
      "Read(/.env.local)",
      "Bash(git * --hard*)",
      "Bash(git checkout -- *)",
      "Bash(git stash drop *)",
      "Bash(git clean *)",
      "Bash(git restore *)",
      "Bash(gh pr merge *)",
      "Bash(gh api *merge*)"
    ]
  }
}
```
