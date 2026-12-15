# /goal examples for Claude Code

Written from Anthropic's Claude Code docs ("Keep Claude working toward a goal", code.claude.com/docs/en/goal), checked 2026-12-15. None of these was run for the video. Change the folder names and commands to your own repo's.

## How a goal is checked
- `/goal <condition>` starts a turn straight away. After each turn, a small fast model checks the condition and answers **not yet met** (Claude keeps going), **met** or **impossible** (both clear the goal).
- That checker **doesn't run commands or read files**. It only judges what Claude has shown in the conversation. So say how Claude should prove it ("`npm test` exits 0"), and the proof lands in the transcript.
- Evaluation tokens are billed on top of the main work.
- A goal doesn't change your permission mode. In Manual mode, Claude still asks before tool calls your settings don't already allow.
- One goal per session. The condition can be up to 4,000 characters.

## Good conditions: one end state, a stated check, the things that mustn't change, a limit

```text
/goal all tests in test/auth pass and the lint step is clean
```
(The docs' own example.)

```text
/goal npm test exits 0 and npm run lint exits 0, with no test file deleted or skipped, or stop after 20 turns
```

```text
/goal every call site of the old fetchUser function uses getUser instead, npm run build exits 0, and no file outside src/ is changed, or stop after 30 turns
```

```text
/goal src/report.py is split into modules under 300 lines each, pytest -q exits 0, and the public functions keep their names, or stop after 25 turns
```

## Weak conditions, and why

| Condition | Why it's weak |
|---|---|
| `/goal make the code better` | No end state the checker can see, so it may never be met. |
| `/goal the tests pass` | No command named, so Claude may never show the run in the conversation. |
| `/goal fix all the bugs` | No limit and no check. Add a turn clause and a test command. |
| `/goal the deploy is healthy` | Waiting on something outside Claude's control: that's a job for `/loop` on a timer, not a goal. |

## Check, see the cost, clear
```text
/goal
```
Shows the condition, how long it has run, the turns evaluated, the token spend so far and the checker's latest reason.

```text
/goal clear
```
Stops the goal (`stop`, `off`, `reset`, `none` and `cancel` work too). `/clear` also removes it.

## /loop, for comparison: a timer, not a finish line
Written from "Run prompts on a schedule" (code.claude.com/docs/en/scheduled-tasks), checked 2026-12-15. Not run.
```text
/loop check whether CI passed and fix any failing test, every 2 hours
```
- The interval can lead (`/loop 30m …`) or trail as a clause (`… every 2 hours`). Leave it out and Claude picks each wait, between one minute and one hour.
- `/loop` on its own runs the built-in maintenance prompt, or `.claude/loop.md` if you have one (this folder has an example).
- It only fires while Claude Code is open and idle; recurring tasks end 30 days after you create them.
- To stop a fixed-interval loop, ask Claude to cancel it (Esc doesn't). Esc on an empty prompt stops a self-paced one.

## Run a goal with nobody watching (non-interactive mode)
The docs' example, with auto mode so Claude can edit files (a separate model reviews each action before it runs):
```bash
claude -p "/goal CHANGELOG.md has an entry for every PR merged this week" --permission-mode auto
```
- The default text output prints only when the loop ends, so a long goal can look stuck. Add `--output-format stream-json --verbose` to see each message as it runs.
- Ctrl+C stops it.
- For locked-down CI, the docs point to `dontAsk` mode, which denies any tool call you haven't allowed up front (their example: `claude -p "run the test suite" --permission-mode dontAsk --allowedTools "Bash(npm test)" "Read"`). A goal that edits files needs `Edit` in that list too.
- `bypassPermissions` is for "Isolated containers and VMs only" (the docs' words). Never use it on your own machine.
- With `-p`, Claude Code runs the hooks in a repo's `.claude/settings.json` even in a folder you've never trusted. Only run it on code you trust.
- Don't add `--bare` when you need hooks: bare mode skips them.
