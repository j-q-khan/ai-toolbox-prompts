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
