# Claude build prompt: Claude Code CLAUDE.md: Run /doctor prompt-audit | Rethinking Claude Code Best Practices

Part 2 of the Claude Code Best Practices series.

Paste this into Claude Code from the root of your repo. It looks through your CLAUDE.md and instruction files the way Anthropic's guide, "Rethinking Claude Code best practices", suggests, and changes nothing unless you say yes. It was written from the guide and the Claude Code docs, checked 2026-12-23. Nothing here was run for the video.

Goal: help me trim my CLAUDE.md files to what Claude can't see in the code, following Anthropic's guide "Rethinking Claude Code best practices" (https://claude.dev/blog/rethinking-claude-code-best-practices/) and the Claude Code memory docs (https://code.claude.com/docs/en/memory).
Steps, in order:
1. Look first, and change nothing. Find my CLAUDE.md, CLAUDE.local.md and AGENTS.md files and the rules and skills under .claude/. Leave .env files, ~/.claude.json and settings files closed.
2. For each file, give me its line count and a short table of lines you'd take out, each with one of these reasons: describes the code (like the folder structure); asks for effort ("think hard", "be thorough"; I set that with /effort); written in capitals (IMPORTANT, MUST, NEVER); a step-by-step procedure that fits better in a skill; a fix for an old mistake; something a tool can check, like formatting.
3. For each line you'd keep, check the docs' two questions: could you find this by reading the code, and would you actually go and look? If both are yes, say so. For each rule that stays, suggest one plain sentence with its reason.
4. List every hard rule (never, always, must, don't) and say whether it could be a deny rule, a hook or a CI check, or needs judgment and should stay. Don't write any deny rule or hook yet.
5. Remind me to run /doctor prompt-audit myself (Claude Code 2.1.283 or later), and tell me if your findings and its report disagree.
6. Ask me before every edit, one file at a time, on a new branch, and show me the diff first. Leave pushing to me.
Output: the tables, the hard-rule list, and the one file I should trim first.
