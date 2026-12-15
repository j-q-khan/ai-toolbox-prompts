Paste this into Claude Code, opened in a scratch copy of a repo of your own that has tests. It adds a Stop hook that runs your test command each time Claude finishes and sends Claude back to fix failing tests, at most three times in a row, plus a `.claude/loop.md` for a bare /loop. It runs no commands, installs nothing, never replaces your settings, and asks before every change. Written from Anthropic's Claude Code docs (hooks, /goal, /loop), checked 2026-12-15. Nothing here was run for the video.

Goal: add a Stop hook to this repo that runs the tests whenever Claude finishes a turn and, if they fail, sends Claude back to fix them, with a way out after three tries; and add a .claude/loop.md with the instructions below.
Steps, in order:
1. Ask me before you create or change any file. Don't run any command, don't install anything, don't use the internet, and don't use git.
2. Never open, read, print or search any file named .env or starting with .env., or any file with "secret", "key" or "token" in its name. You don't need them.
3. Look at the repo's own files (package.json, pyproject.toml, Makefile, CLAUDE.md or the README) and tell me which command runs the tests here. Don't run it. Show me your pick and wait for my yes.
4. Create .claude/hooks/run_tests_on_stop.py with exactly the script below, changing only the TEST_COMMAND line to the command I approved.
5. Look at .claude/settings.json. If it doesn't exist, create it with exactly the settings below. If it exists, show me the merged file before saving: keep every existing key and hook, add this hook as one more entry in the "Stop" list under "hooks" (create those keys only if they're missing), and change nothing else. If the file isn't valid JSON, stop and tell me.
6. Tell me which Python command this machine is likely to have. On Windows, "python3" is often missing; if so, tell me to change "command" to "python" or "py", and don't change it yourself until I say yes. If the command is wrong, the hook can't start and Claude stops as usual, so the check below is what tells me it works.
7. If .claude/loop.md doesn't exist, create it with exactly the text below. If it exists, show it to me and ask before changing it.
8. Show me every file in full before you save it, and save only after I say yes.
Safety: change nothing else. Don't edit, rename, move or delete any other file. Never set a permission mode, and never suggest bypassPermissions outside an isolated container or VM. If anything is unclear, ask me first.
Output: the files you saved, and this check for me: in this scratch copy, start a new Claude Code session, accept the folder trust prompt, type /hooks and look for the hook under Stop, then break one test on purpose and ask Claude anything. Claude should be sent back with a reason that starts "The tests are failing", at most three times. If Claude stops without that, the Python command or the path is wrong for this machine. If Claude is told the tests fail when they pass, the test command is wrong.

The script (.claude/hooks/run_tests_on_stop.py):

```python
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

The settings (.claude/settings.json):

```json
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

The loop instructions (.claude/loop.md):

```markdown
Check this repo's tests and the current branch's pull request.

1. Run the test command named in CLAUDE.md. If a test fails, find the cause and make the smallest fix in the code. Don't delete, skip or weaken a test to make it pass.
2. If the pull request has new review comments, fix or answer each one.
3. Don't push, merge or delete anything, and don't touch CI settings, secrets or .env files. If a fix needs any of that, stop and tell me.
4. If the tests pass and nothing is new, say so in one line.
```
