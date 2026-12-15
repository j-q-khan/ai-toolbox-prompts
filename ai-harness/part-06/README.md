# 10 Open-Source Repos for AI Harness Engineering (AI Harness Engineering, Part 6)

Files for the video, the last part of the series. Written from each repo's README, licence and install step, read as text on 2026-12-15, and the GitHub API. **Nothing here was installed, cloned or run for the video.** Options to consider, not endorsements.

| File | What it is |
|---|---|
| `repos.md` | The ten repos: maker, licence, what each does, one or two use cases, what its install step runs and writes, and the date checked. Plus the repos we checked and left out, and why. |
| `BUILD-PROMPT.md` | A prompt for Claude Code that checks one repo with you before you install it: maker, licence, status, what the install step runs, and anything that runs on its own or reaches the internet. It reads the repo as text only, installs and runs nothing, and writes one file, `repo-check.md`, after your yes. |

## The ten, by job
- **Build your own harness:** Claude Agent SDK for Python (Anthropic, MIT), Deep Agents (LangChain, MIT), mini-swe-agent (the Princeton & Stanford SWE-bench team, MIT).
- **Rules and fences:** Ruler (Eleanor Berger, MIT, beta), Sandbox Runtime (Anthropic, Apache-2.0, beta).
- **Run it on GitHub, from a spec:** Claude Code Action (Anthropic, MIT), Spec Kit (GitHub, MIT), OpenSpec (Fission AI, MIT).
- **Check every change:** pre-commit (the pre-commit project, MIT), Promptfoo (now part of OpenAI, MIT).

## Before you install any of them
1. Pick one tagged release, not the main branch, so the files can't change after you've looked.
2. Read its install line: a `curl … | sh` or `npx` line runs code from the internet on your machine; `npm install -g` and `uv tool install` put a program on your PATH.
3. Look at what it writes: `.claude/settings.json` (hooks), `.git/hooks/`, `CLAUDE.md` or `AGENTS.md`, `.gitignore`, your home folder.
4. Look for telemetry (OpenSpec sends anonymous usage stats by default) and API keys (Promptfoo, Claude Code Action and the SDKs need a model key: use a throwaway key with a spending limit).
5. Try it first in a scratch copy of your repo, or a container, and commit before anything that rewrites files (Ruler has `ruler revert`).

`BUILD-PROMPT.md` walks through steps 2–4 with Claude Code. For the full check of a skill or plugin from GitHub, see our Claude Skills series, Part 5: https://youtu.be/1TPjAuNcSp0

## The series
1. Agent Harness Explained · 2. AGENTS.md Explained · 3. Harness Engineering · 4. Loop Engineering with Claude Code · 5. Spec Driven Development with Claude Code · 6. 10 Open-Source Repos for AI Harness Engineering. The whole series is in the playlist, in order.
