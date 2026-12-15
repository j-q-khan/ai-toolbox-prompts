# AI Harness Engineering, Part 3: Harness Engineering

Files for the video "Harness Engineering: Fix Each Agent Mistake for Good in Claude Code". Facts checked 15 December 2026 from Anthropic's Claude Code docs (Hooks reference, Automate actions with hooks, Memory), Mitchell Hashimoto's post and OpenAI's post. Nothing here was run for the video.

Harness engineering, in Mitchell Hashimoto's words (5 February 2026): "anytime you find an agent makes a mistake, you take the time to engineer a solution such that the agent never makes that mistake again." In Claude Code, a line in CLAUDE.md is advice: Anthropic's docs say CLAUDE.md files "aren't enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead." These files turn one rule, "never edit .env files", into that hook.

- `.claude/hooks/protect_env.py`: the hook script. Claude Code sends it the tool call as JSON on stdin. If the file being edited or written is a `.env` file (`.env`, `.env.local` and so on; `.env.example`, `.env.sample` and `.env.template` are allowed), it exits with code 2, which blocks the call, and Claude gets the fixed message on stderr as the reason. Anything else exits 0 and goes through Claude Code's normal permission checks. It looks only at the file's name, never opens the file and never prints a path or a value. If it can't read its input, it blocks (exit 2) rather than letting the call through.
- `.claude/settings.json`: registers the script as a `PreToolUse` hook with the matcher `Edit|Write`, in exec form (`"command": "python3"` plus `"args"`).
- `BUILD-PROMPT.md`: a prompt for Claude Code that adds both files to your repo, merging into an existing `.claude/settings.json` instead of replacing it. It runs no commands, never opens a .env file, and asks before every change.

Before you use it:
- **Python 3** has to be on your PATH as `python3`. On Windows it's often `python` or `py`: change `"command"` in settings.json to match.
- **If the Python command is wrong, the hook doesn't protect anything.** By default, Anthropic's docs say, a hook that fails to start (or exits with a code other than 0 or 2) is a non-blocking error, and the edit goes ahead. So always run the check below: if Claude can still edit the test `.env`, fix `"command"` first.
- **Optional, once the check passes:** to make a hook that can't start block the edit instead, add `"onFailure": "block"` after the `"args"` line (put a comma after `"args": [...]`). It needs Claude Code 2.1.295 or later, and the error then says `failed; blocking because onFailure is "block"`. Only add it once the check works: with a wrong Python command, it blocks every Edit and Write until you fix the command.
- **Folder trust:** in an interactive session, Claude Code holds back hooks from every settings file until you accept the workspace trust prompt for the folder. In `claude -p` (non-interactive) and Agent SDK sessions there's no prompt, and hooks committed in a repo's `.claude/settings.json` run straight away, so read any repo's hooks before you run it that way.

How to check it (from Anthropic's docs):
1. Start a new Claude Code session in the repo and accept the trust prompt.
2. Type `/hooks`. The hook should be listed under `PreToolUse`, labelled as coming from project settings.
3. Ask Claude to add a comment to your `.env` file (make an empty test `.env` first if you don't have one). The edit is blocked before it runs, and Claude gets: `Blocked: .env files hold secrets, so don't edit them. Tell the user which value to change instead.` If the edit goes through, the hook didn't start: check the Python command above.

What this hook doesn't cover (Anthropic's hooks guide):
- It sees only the `Edit` and `Write` tools. "Claude can still change the protected files with shell commands. To block some of those commands, add an Edit deny rule per path under permissions.deny in .claude/settings.json, like Edit(/.env) for the project root's .env." That rule looks like this, next to `"hooks"` in the same file:
  ```json
  "permissions": {
    "deny": ["Edit(/.env)"]
  }
  ```
- "Even with those rules, Claude can change .env in other ways. To limit which files commands can write to, configure the sandbox." See https://code.claude.com/docs/en/sandbox-setup
- To return a structured decision instead of exit code 2, print `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "..."}}` and exit 0. The docs say a hook's "deny" holds in every permission mode, even `bypassPermissions`.

Where this fits: Hashimoto's fixes come in two forms, a line in the agent's instructions file or "actual, programmed tools". Keep CLAUDE.md for advice (Anthropic suggests under 200 lines per file, because "longer files consume more context and reduce adherence") and move the rules that must hold into hooks.

Open-source repos named in the video (licences checked on GitHub, 15 December 2026):
- Ghostty (MIT): Hashimoto's example AGENTS.md, where "each line in that file is based on a bad agent behavior": https://github.com/ghostty-org/ghostty/blob/ca07f8c3f775fe437d46722db80a755c2b6e6399/src/inspector/AGENTS.md
- Codex, OpenAI's coding agent (Apache-2.0), which has PreToolUse hooks with a "deny" decision too: https://github.com/openai/codex
- Claude Agent SDK for Python (MIT), where hooks are Python functions: https://github.com/anthropics/claude-agent-sdk-python
- pre-commit (MIT), "a framework for managing and maintaining multi-language pre-commit hooks": https://github.com/pre-commit/pre-commit
- agents.md, the instructions-file format's own repo (MIT): https://github.com/agentsmd/agents.md

Not affiliated with Anthropic, OpenAI, HashiCorp, LangChain, the Ghostty project, the pre-commit project, the Agentic AI Foundation or the Linux Foundation. Product names are trademarks of their owners.
