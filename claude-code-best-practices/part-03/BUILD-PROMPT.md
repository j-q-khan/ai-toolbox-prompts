# Claude build prompt: Claude Code Auto Mode: Stop Approving Every Command | Rethinking Claude Code Best Practices

Part 3 of the Claude Code Best Practices series.

Paste this into Claude Code from the root of your repo. It checks your permission setup against Anthropic's guide, "Rethinking Claude Code best practices", and the Claude Code docs, and changes nothing unless you say yes. It was written from the guide and the docs, checked 2026-12-23. Nothing here was run for the video.

Goal: help me stop approving every command by moving my repo's Claude Code permissions to the setup in Anthropic's guide "Rethinking Claude Code best practices" (https://claude.dev/blog/rethinking-claude-code-best-practices/): fewer old allow rules, auto mode told what I trust, and deny rules for what can't be undone.
Steps, in order:
1. Look first, and change nothing. Check my Claude Code version (claude --version; auto mode is the starting mode from 2.1.283). List the allow rules in .claude/settings.local.json, .claude/settings.json and ~/.claude/settings.json, rule text only. Leave .env files and ~/.claude.json closed, and never print an env value or a key.
2. Give me a table of my allow rules: the rule, the file it's in, and whether auto mode drops it (broad, like Bash(*)) or still lets its command skip the classifier (narrow, like Bash(git push *), which also matches git push --force). Mark the ones that look like old one-off approvals.
3. Tell me whether ~/.claude/settings.json has an autoMode block, and whether each list keeps "$defaults". If any autoMode block sits in .claude/settings.json or .claude/settings.local.json, tell me it's ignored there. Don't write autoMode yourself: remind me to run /auto-mode-setup and check its draft.
4. Go through our scripts, CI config and README and list the commands that can't be undone here (anything that publishes, deploys, deletes data or throws away uncommitted work). For each, propose a deny rule for .claude/settings.json and say which other ways to run it wouldn't match. Run none of them.
5. Check every rule you suggest against the Claude Code permissions docs (https://code.claude.com/docs/en/permissions). If the docs and the guide disagree, go with the docs and tell me.
6. Don't recommend --dangerously-skip-permissions, broad allow rules, or switching any check off.
7. Ask me before every change, one at a time, on a new branch, and show me the diff first. Add the deny rules last, in one edit, because they apply right away and can block your own edits. Leave pushing to me.
Output: the allow-rule table, the autoMode check, the proposed deny rules, and the one change I should make first.
