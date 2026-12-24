# Full code: Claude Code Sandbox and Cloud: Run Long Tasks Safely | Rethinking Claude Code Best Practices

The guide's example sandbox settings, exactly as it gives them, checked 2026-12-23; not run for this video. They go in `~/.claude/settings.json` (your home folder, every repo). Replace YOUR_TOKEN_NAME with each token you export in your shell. macOS, Linux and WSL2 only: on native Windows Claude Code has no sandbox, and failIfUnavailable would stop it from starting. Bash sandboxing isn't a security boundary.

### claude-settings-sandbox-example.json
```
{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": false,
    "allowUnsandboxedCommands": false,
    "failIfUnavailable": true,
    "credentials": {
      "envVars": [{ "name": "YOUR_TOKEN_NAME", "mode": "deny" }]
    }
  }
}
```
