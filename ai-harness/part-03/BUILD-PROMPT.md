Paste this into Claude Code, opened in a repo of your own. It adds one PreToolUse hook that blocks Claude Code's Edit and Write tools on .env files: a small Python script in .claude/hooks/ and the hook entry in .claude/settings.json. It never opens or shows a .env file, never replaces your settings, runs no commands, and asks before every change. Written from Anthropic's Claude Code hooks docs, checked 2026-12-15. Nothing here was run for the video.

Goal: turn the rule "never edit .env files" into a PreToolUse hook in this repo, so Claude Code's Edit and Write tools are blocked on .env files whatever the instructions say.
Steps, in order:
1. Ask me before you create or change any file. Don't run any command, don't install anything, don't use the internet, and don't use git.
2. Never open, read, print or search any file named .env or starting with .env., or any file with "secret", "key" or "token" in its name. You don't need them.
3. Create .claude/hooks/protect_env.py with exactly the script below, and change nothing in it.
4. Look at .claude/settings.json. If it doesn't exist, create it with exactly the settings below. If it exists, show me the merged file before saving: keep every existing key and hook, add this hook as one more entry in the "PreToolUse" list under "hooks" (create those keys only if they're missing), and change nothing else. If the file isn't valid JSON, stop and tell me.
5. Tell me which Python command this machine is likely to have. On Windows, "python3" is often missing; if so, tell me to change "command" to "python" or "py", and don't change it yourself until I say yes. If the command is wrong, the hook can't start and Claude Code lets the edit go ahead, so the check below is what tells me it works.
6. Show me every file in full before you save it, and save only after I say yes.
Safety: change nothing else. Don't edit, rename, move or delete any other file. If anything is unclear, ask me first.
Output: the files you saved, and this check for me: start a new Claude Code session in this repo, accept the folder trust prompt, type /hooks and look for the hook under PreToolUse, then ask Claude to add a comment to the .env file (make an empty test .env first if there isn't one) and confirm the edit is blocked with the message "Blocked: .env files hold secrets". If the edit goes through instead, the Python command is wrong for this machine.

The script (.claude/hooks/protect_env.py):

```python
#!/usr/bin/env python3
# protect_env.py: a PreToolUse hook for Claude Code's Edit and Write tools.
# It blocks edits to .env files (.env, .env.local and so on; .env.example,
# .env.sample and .env.template are allowed). It looks only at the file's
# name, never opens the file, and prints a fixed message, so no secret can
# reach the screen or a log.
# Exit 2 blocks the tool call, and Claude gets the message on stderr.
# Exit 0 leaves the call to Claude Code's normal permission checks.
# Written from code.claude.com/docs/en/hooks and /hooks-guide, checked
# 2026-12-15. Not run for the video.
import json
import sys

ALLOWED = {".env.example", ".env.sample", ".env.template"}


def main():
    try:
        data = json.load(sys.stdin)
        tool_input = data.get("tool_input") or {}
        path = str(tool_input.get("file_path") or "")
        name = path.replace("\\", "/").rsplit("/", 1)[-1].lower()
    except Exception:
        print("Blocked: this hook couldn't read its input.", file=sys.stderr)
        return 2
    if (name == ".env" or name.startswith(".env.")) and name not in ALLOWED:
        print("Blocked: .env files hold secrets, so don't edit them. "
              "Tell the user which value to change instead.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

The settings (.claude/settings.json):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python3",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/protect_env.py"]
          }
        ]
      }
    ]
  }
}
```
