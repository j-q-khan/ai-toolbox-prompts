# Loop Engineering with Claude Code: /loop, /goal and Stop Hooks (AI Harness Engineering, Part 4)

Files for the video. Written from Anthropic's Claude Code docs, checked 2026-12-15. **Nothing here was run for the video**: read each file before you use it, and try it first in a scratch copy of your repo.

| File | What it is |
|---|---|
| `.claude/hooks/run_tests_on_stop.py` | A Stop hook: runs your tests each time Claude finishes, and sends Claude back if they fail, at most three times in a row. |
| `.claude/settings.json` | Registers that hook under `Stop`. |
| `.claude/loop.md` | Your own default prompt for a bare `/loop`. |
| `goal-examples.md` | `/goal` conditions that work and ones that don't, `/loop` for comparison, and running a goal with `claude -p`. |
| `BUILD-PROMPT.md` | A prompt for Claude Code that adds the hook, the settings and `loop.md` to your repo, asking before every change. |

## Three ways Claude Code keeps working (from the docs' comparison table)
| | Next turn starts when | Stops when |
|---|---|---|
| `/loop` | A time interval elapses | You stop it, or the loop ends on its own |
| `/goal` | The previous turn finishes | A model confirms the condition is met or judges it impossible, a turn fails on an error you have to fix, or you run `/goal clear` |
| Stop hook | The previous turn finishes | Your own script or prompt decides |

## The Stop hook: set it up
1. Copy `.claude/hooks/run_tests_on_stop.py` and `.claude/settings.json` into your repo at the same paths. If you already have a `.claude/settings.json`, add the `Stop` entry to its `hooks` instead of replacing the file (the build prompt does this for you).
2. Edit `TEST_COMMAND` at the top of the script to your own test command (`npm test`, `pytest -q`, `go test ./...`).
3. Needs Python 3. On Windows, change `"python3"` in the settings to `"python"` or `"py"` if `python3` isn't found.
4. Start a new Claude Code session and accept the folder trust prompt (interactive sessions hold back settings-file hooks until you trust the folder). Type `/hooks` and look for it under `Stop`.

## Check it works
In a scratch copy of your repo, break one test on purpose and ask Claude anything. When Claude finishes, the hook runs the tests, and Claude should be sent back with a reason that starts "The tests are failing", up to three times.
- **Claude stops without that message:** the hook can't start. The Python command or the script path is wrong. (For Stop hooks, `onFailure` has no effect, so a hook that can't start never blocks.)
- **Claude is told the tests fail when they pass:** `TEST_COMMAND` is wrong for this repo.
- Expect Claude to try to fix the broken test. The reason it gets says to fix the code, never to delete, skip or weaken a test, but check what it changed.

## How it works, and its way out
- A Stop hook runs "when the main Claude Code agent has finished responding". It doesn't run when you interrupt Claude.
- Tests pass: the script exits 0 with no output, and Claude stops.
- Tests fail: it prints `{"decision": "block", "reason": "..."}` on stdout and exits 0, the form the docs recommend for Stop hooks. Claude gets the reason and keeps working. (Exit code 2 with the reason on stderr does the same.)
- **The way out:** Claude Code sets `stop_hook_active` to true while Claude is already going round again because of a Stop hook. The script counts those rounds (in a small file in your temp folder, one per session) and lets Claude stop after `MAX_TRIES` (3). A new prompt from you starts the count again.
- **Claude Code's own cap:** it overrides a Stop hook after eight blocks in a row, and the count resets each time Claude calls a tool. A test-fixing loop calls tools, so that cap rarely trips here; `MAX_TRIES` is what stops it. To raise the cap, the docs name `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`.
- **It fails open:** bad input, a test command the shell can't find (exit 127, or 9009 on Windows), or tests that run past 300 seconds, and it lets Claude stop. The hook's own timeout in the settings is 360 seconds (the default for command hooks is 600).
- It never prints the test output, so nothing from the run reaches Claude through the hook. Claude runs the tests itself to see the failure.
- **Cost and time:** it runs your tests after every turn, even when you only asked a question. If your suite is slow, point `TEST_COMMAND` at a fast subset, or keep the hook in `.claude/settings.local.json` and switch it on only when you want it.

## /goal: the gotchas
- The checker is a small fast model that "doesn't run commands or read files independently". It judges what Claude has shown in the conversation, so put the proof in the condition ("`npm test` exits 0") and a limit ("or stop after 20 turns"). See `goal-examples.md`.
- Evaluation tokens are billed on top of the main work. `/goal` on its own shows the turns and the token spend so far.
- A goal doesn't change your permission mode. In Manual mode, Claude still asks before tool calls your settings don't allow.
- A goal clears when it's met, when the checker judges it impossible, or when a turn fails on an error you have to fix (a login failure, no credit left, a context overflow compaction couldn't clear, a model that isn't available).
- `/goal` follows the same workspace trust rule as hooks, and isn't available when `disableAllHooks` is true.

## /loop: the gotchas
- Session-scoped: it fires only while Claude Code is running and idle, with no catch-up for missed runs. Recurring tasks expire 30 days after creation. Up to 50 scheduled tasks per session.
- A fixed-interval loop (`/loop 5m …`) ignores Esc and Ctrl+C: ask Claude to cancel it. A self-paced loop (no interval) stops with Esc on an empty prompt.
- A bare `/loop` runs `.claude/loop.md` (project) or `~/.claude/loop.md` (user), else a built-in maintenance prompt. Edits take effect on the next run; over 25,000 bytes is truncated.
- For work that must run without your machine or an open session, the docs point to cloud scheduled tasks, Desktop scheduled tasks or GitHub Actions.

## Running it unattended (`claude -p`)
- The docs' example: `claude -p "/goal CHANGELOG.md has an entry for every PR merged this week" --permission-mode auto`. In auto mode a separate classifier model reviews actions before they run; the docs say it "does not guarantee safety", and it's available only on some plans, providers and models (see the permission modes page).
- Locked-down CI: `dontAsk` mode denies anything not pre-approved, e.g. `--permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"` (add `Edit` if the goal edits files).
- `bypassPermissions` is for "Isolated containers and VMs only". Don't use it anywhere else.
- `claude -p` runs a repo's `.claude/settings.json` hooks even in a folder you've never trusted. Only run it on code you trust.
- Text output prints only at the end; add `--output-format stream-json --verbose` to watch each step. Don't add `--bare` if you need hooks: bare mode skips them.

## Sources (checked 2026-12-15)
- Claude Code docs, Keep Claude working toward a goal: https://code.claude.com/docs/en/goal
- Claude Code docs, Run prompts on a schedule: https://code.claude.com/docs/en/scheduled-tasks
- Claude Code docs, Hooks reference (Stop): https://code.claude.com/docs/en/hooks
- Claude Code docs, Automate actions with hooks (Stop hook hits the block cap): https://code.claude.com/docs/en/hooks-guide
- Claude Code docs, Run Claude Code programmatically: https://code.claude.com/docs/en/headless
- Claude Code docs, Choose a permission mode: https://code.claude.com/docs/en/permission-modes
- Addy Osmani, Loop Engineering (7 June 2026): https://addyosmani.com/blog/loop-engineering/
- Geoffrey Huntley, Ralph Wiggum as a "software engineer" (14 July 2025): https://ghuntley.com/ralph/

Not affiliated with Anthropic, OpenAI, GitHub, The Pragmatic Engineer, the goose project, the Agentic AI Foundation or the Linux Foundation.
