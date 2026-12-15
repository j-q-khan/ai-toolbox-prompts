# Agent Orchestration, Part 3: Ralph Loop Explained

Files for the video "Ralph Loop Explained: The Simplest Agent Loop for Claude Code" (The AI Toolbox).

- `PROMPT.md`: an example prompt file for a Ralph loop, for an invented small shop adding a new handmade mug. Three jobs (research, write, check), one job per pass, a plan file to tick them off, rules that keep it in one folder and leave publishing to a person, and the completion promise DONE at the end. Put the mug's facts in a `mug.txt` beside it (the research job uses only those). Copy it and change the jobs for your own task. Claude Code follows it once the loop is started.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It asks about your task, helps you split it into one-pass jobs with a clear finish for each, writes one `PROMPT.md` in a folder you name, only after you say yes, and gives you the start command with a limit. It shows you what to check before installing the plugin. It installs nothing and starts no loop.

## Before you install the Ralph Loop plugin (checked 2026-12-15, read as text, nothing run)

- Who makes it: Anthropic. It's in `anthropics/claude-plugins-official` under `plugins/ralph-loop`, version 1.0.1. That repo's README says its `/plugins` folder holds "Internal plugins developed and maintained by Anthropic", and also: "Make sure you trust a plugin before installing, updating, or using it."
- Licence: Apache License, Version 2.0 (`LICENSE` in the plugin's folder).
- What it adds: a Stop hook, `hooks/stop-hook.sh`, which runs each time Claude stops and does nothing unless a loop is on; a setup script, `scripts/setup-ralph-loop.sh`, which writes the loop's state to `.claude/ralph-loop.local.md` in your folder; and the commands `/ralph-loop` and `/cancel-ralph`.
- What it needs: bash, jq and perl. On Windows, the plugin's README says the hook needs Git for Windows' bash.
- Install line (from the marketplace README): `/plugin install ralph-loop@claude-plugins-official`

## Start it, always with a limit

```text
/ralph-loop "Follow PROMPT.md" --max-iterations 10 --completion-promise "DONE"
```

- Passes are unlimited by default ("Stop after N iterations (default: unlimited)"), so the limit always goes in. Ten is the plugin directory page's own example, not a rule.
- The plugin's README: "Always rely on --max-iterations as your primary safety mechanism."
- `/cancel-ralph` stops a loop.
- Each pass is another agent run you pay for.
- Geoffrey Huntley, who created the Ralph loop, wrote: "There's no way in heck would I use Ralph in an existing code base." Start in a fresh folder.

Written from these sources, checked 2026-12-15:
- Ralph Loop plugin: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ralph-loop
- Geoffrey Huntley, Ralph Wiggum as a "software engineer" (14 July 2025): https://ghuntley.com/ralph/
- Geoffrey Huntley, everything is a ralph loop (17 January 2026): https://ghuntley.com/loop/

The mug shop, its three jobs and the limit of ten are our example, not defaults from any tool.

Nothing here was run for the video. Not affiliated with Anthropic, Geoffrey Huntley, Vercel, Amp, The Simpsons, or the makers of Ralph Orchestrator, snarktank/ralph or ralph-claude-code.
