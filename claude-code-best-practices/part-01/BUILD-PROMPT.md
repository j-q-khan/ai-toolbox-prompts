# Claude build prompt: Claude Code Setup: Rethinking Claude Code Best Practices, Anthropic's New Guide Explained

Part 1 of the Claude Code Best Practices series.

Paste this into Claude Code from the root of your repo. It compares your setup with the four parts of Anthropic's guide, "Rethinking Claude Code best practices", and changes nothing unless you say yes. It was written from the guide and the Claude Code docs, checked 2026-12-23. Nothing here was run for the video.

Goal: show me where my repo's Claude Code setup stands against the four parts of Anthropic's guide "Rethinking Claude Code best practices" (https://claude.dev/blog/rethinking-claude-code-best-practices/), and which change to make first.
Steps, in order:
1. Look first, and change nothing. Check my Claude Code version (claude --version), my CLAUDE.md files, whether I start in auto mode, my deny rules in .claude/settings.json, any hooks, how tests and CI run, and whether PRs get a review. Leave .env files and ~/.claude.json closed; for settings files, list the keys and count the rules only.
2. Give me one short table with a row for each of the guide's five rows (steering, approving, saying no, checking, starting sessions): what I have, what's missing, and what doesn't apply.
3. Tell me which one gap is the riskiest and why, in two sentences.
4. Check each setting you suggest against my version and the Claude Code docs. If the docs and the guide disagree, go with the docs and tell me.
5. Don't recommend --dangerously-skip-permissions, broad allow rules, or switching any check off.
6. Ask me before every change, one at a time, on a new branch, and show me the diff first. Leave pushing and GitHub settings to me.
Output: the table, the riskiest gap, and the one command or file I should look at next.
