# Full code: Loop Engineering with Claude Code: /loop, /goal and Stop Hooks

Four files from this video, written from Anthropic's Claude Code docs (hooks, /goal, /loop), checked 2026-12-15, and not run: a Stop hook that runs your tests when Claude finishes and sends Claude back if they fail (at most three times in a row), the project settings file that registers it, a `.claude/loop.md` for a bare /loop, and `goal-examples.md` (in the description's folder). Put the first three under your repo's `.claude/` folder, at the paths shown, and set `TEST_COMMAND` to your own test command. Needs Python 3. On Windows, change `"python3"` to `"python"` or `"py"` if `python3` isn't found: a hook that can't start lets Claude stop as usual, so run the check (in a scratch copy, break one test and ask Claude anything; Claude should be sent back with "The tests are failing").

### .claude/hooks/run_tests_on_stop.py
```
#!/usr/bin/env python3
# run_tests_on_stop.py: a Stop hook for Claude Code.
# Each time Claude finishes a turn, it runs your test command. If the tests
# fail, it prints {"decision": "block", "reason": ...}, so Claude keeps
# working on them instead of stopping.
# Its way out: stop_hook_active is true while Claude is already going round
# again because of a Stop hook. This script counts those rounds and lets
# Claude stop after MAX_TRIES; a new prompt from you starts the count again.
# Claude Code also overrides a Stop hook that blocks eight times in a row
# with no tool call in between.
# If anything goes wrong here (bad input, a test command the shell can't
# find, exit 127 or 9009, or tests that take too long), it lets Claude stop.
# It never prints the test output.
# Written from code.claude.com/docs/en/hooks and /hooks-guide, checked
# 2026-12-15. Not run for the video.
import json
import os
import re
import subprocess
import sys
import tempfile

TEST_COMMAND = "npm test"  # change this to your own, e.g. "pytest -q"
MAX_TRIES = 3
TIMEOUT_SECONDS = 300


def counter_path(session_id):
    safe = re.sub(r"[^A-Za-z0-9_-]", "", str(session_id or ""))[:64] or "unknown"
    return os.path.join(tempfile.gettempdir(), "claude-stop-tries-" + safe)


def read_tries(path):
    try:
        with open(path, encoding="utf-8") as f:
            return int(f.read().strip() or "0")
    except (OSError, ValueError):
        return 0


def write_tries(path, tries):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(str(tries))
    except OSError:
        pass


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0  # can't read the input: let Claude stop

    path = counter_path(data.get("session_id"))
    tries = read_tries(path) if data.get("stop_hook_active") else 0
    if tries >= MAX_TRIES:
        write_tries(path, 0)
        return 0  # the way out: let Claude stop

    project = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or "."
    try:
        result = subprocess.run(
            TEST_COMMAND, shell=True, cwd=project,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            timeout=TIMEOUT_SECONDS,
        )
    except Exception:
        write_tries(path, 0)
        return 0  # tests couldn't start or took too long: let Claude stop

    if result.returncode in (0, 127, 9009):
        write_tries(path, 0)
        return 0  # tests pass, or the command wasn't found: let Claude stop

    tries += 1
    write_tries(path, tries)
    print(json.dumps({
        "decision": "block",
        "reason": (
            f"The tests are failing ({TEST_COMMAND} exited with "
            f"{result.returncode}). Run them, fix the cause in the code, and "
            "don't delete, skip or weaken a test. If you can't fix it, say "
            f"why. Try {tries} of {MAX_TRIES}."
        ),
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### .claude/settings.json
```
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/run_tests_on_stop.py"],
            "timeout": 360
          }
        ]
      }
    ]
  }
}
```

### .claude/loop.md
```
Check this repo's tests and the current branch's pull request.

1. Run the test command named in CLAUDE.md. If a test fails, find the cause and make the smallest fix in the code. Don't delete, skip or weaken a test to make it pass.
2. If the pull request has new review comments, fix or answer each one.
3. Don't push, merge or delete anything, and don't touch CI settings, secrets or .env files. If a fix needs any of that, stop and tell me.
4. If the tests pass and nothing is new, say so in one line.
```
