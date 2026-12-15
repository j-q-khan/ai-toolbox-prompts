# AI Harness Engineering, Part 2: AGENTS.md Explained

Files for the video "AGENTS.md Explained: One Instructions File for Codex, Copilot and Claude Code". Facts checked 15 December 2026 from the agents.md site, Anthropic's Claude Code docs, OpenAI's Codex docs and GitHub's Copilot docs. Nothing here was run for the video.

AGENTS.md is a plain Markdown file of instructions in your repo. Codex and GitHub Copilot's cloud agent pick it up, and Claude Code does too from v2.1.277, but only when there's no CLAUDE.md (or CLAUDE.local.md) in your folder or above it. The one-line CLAUDE.md here makes Claude Code load AGENTS.md either way.

- `AGENTS.md`: a template with the five sections the agents.md site suggests (Project overview, Build and test commands, Code style guidelines, Testing instructions, Security considerations). Put it in your repo's top folder and swap each REPLACE for your own details.
- `CLAUDE.md`: one line, `@AGENTS.md`. That's an import: Claude Code pulls the whole of AGENTS.md in at that spot. Put it in your repo's top folder, next to AGENTS.md (the import is looked up from the file that holds it, so it won't work from .claude/CLAUDE.md). If you already have a CLAUDE.md there, add `@AGENTS.md` as its first line instead, and keep anything Claude-only underneath. Anthropic's docs say to use this import, not a symlink, if anyone who clones the repo works on Windows.
- `BUILD-PROMPT.md`: a prompt for Claude Code that drafts AGENTS.md from what it finds in your repo and adds the import to CLAUDE.md. It runs no commands, never replaces an existing file, and asks before every change.

How to check each tool picked it up (from each maker's docs):
- Claude Code: start a new session in the repo's top folder, type `/context all`, and look for CLAUDE.md under Memory files.
- Codex: open a terminal in your repo's top folder, start Codex and ask it to "Summarize the current instructions."; it should repeat the items from your file.
- Codex adds files from the repo's top folder down to yours, one per folder, and stops at 32 KiB in total by default. An `AGENTS.override.md` is used instead of AGENTS.md in its folder.
- GitHub Copilot's cloud agent goes by the nearest AGENTS.md, or one CLAUDE.md or GEMINI.md at the top of the repo.
- Claude Code's `/config` has a Project instructions setting; `claude-md-and-agents-md` loads both files.

Open-source repos named in the video (licences checked on GitHub, 15 December 2026):
- agents.md, the format's own repo (MIT): https://github.com/agentsmd/agents.md
- Codex, OpenAI's terminal coding agent (Apache-2.0): https://github.com/openai/codex
- goose, which looks for AGENTS.md by default (Apache-2.0): https://github.com/aaif-goose/goose
- OpenCode, which loads AGENTS.md from your folder upward (MIT): https://github.com/anomalyco/opencode
- Gemini CLI, which can be set to load AGENTS.md through `context.fileName` in its settings.json (Apache-2.0): https://github.com/google-gemini/gemini-cli

Not affiliated with Anthropic, OpenAI, GitHub, Google, the OpenCode project, the Agentic AI Foundation or the Linux Foundation. Product names are trademarks of their owners.
