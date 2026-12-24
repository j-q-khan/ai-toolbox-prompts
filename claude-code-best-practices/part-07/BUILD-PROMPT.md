# Claude build prompt: Claude Code Projects: One Session That Starts the Others | Rethinking Claude Code Best Practices

Part 7 of the Claude Code Best Practices series.

Paste this into Claude Code on your own machine, from the root of your repo. It gets your repo ready for Projects from Anthropic's guide, "Rethinking Claude Code best practices", and the Claude Code docs, and changes nothing unless you say yes. It was written from the guide and the docs, checked 2026-12-23. Nothing here was run for the video.

Goal: help me get this repo ready for Claude Code Projects, using Anthropic's guide "Rethinking Claude Code best practices" (https://claude.dev/blog/rethinking-claude-code-best-practices/) and the Projects docs (https://code.claude.com/docs/en/claude-projects): know what a cloud thread won't load from this repo, have checks that catch it anyway, and draft the project instructions and my first task prompt.
Steps, in order:
1. Look first, and change nothing. List what's in CLAUDE.md, .claude/CLAUDE.md, .claude/rules/, .claude/skills/, the agents and commands under .claude/, .mcp.json, and the hooks, permission rules and env in .claude/settings.json. Leave .env files and ~/.claude.json closed, and never print an env value or a key.
2. Using the docs' table, tell me which of those a cloud thread in a Project loads and which it doesn't (permission rules not applied, hooks not run, env not applied, .mcp.json not loaded), and what each missing one was protecting.
3. Check that scripts/check.sh and .claude/skills/verify/SKILL.md exist and are on my default branch, because threads start from the default branch. If they're missing, say so and point me to the Part 5 build prompt; don't write them here.
4. Check that CI runs the checks on every pull request (read the CI config, use gh read-only), since the guide says that's where a cloud thread's work has to be caught.
5. Draft project instructions from the guide's template (in project-instructions-example.md), filled in for this repo: what done means, which tests and files are off limits, and what to ask me before. I'll paste them into Project settings, General, myself.
6. Draft my first task prompt from the guide's example (in task-prompt-example.md), keeping "Propose the threads and wait for my go-ahead. Run three at a time at most". Tell me plainly that this limit is a request, not an enforced setting.
7. For any task that needs my hooks and permission rules, tell me to ask the coordinator to run that thread on my own computer through Remote Control (Claude Code v2.1.302 or later), and list which tasks those are.
8. Check everything against the Projects docs. If the docs and the guide disagree, go with the docs and tell me.
9. Don't recommend --dangerously-skip-permissions, broad allow rules, or switching any check off.
10. Ask me before every change, one at a time, on a new branch, and show me the diff first. Leave pushing, Project settings and GitHub settings to me.
Output: a table of what a cloud thread gets and doesn't get from this repo, the gaps CI doesn't cover, the drafted project instructions, the drafted task prompt, and the one change I should make first.
