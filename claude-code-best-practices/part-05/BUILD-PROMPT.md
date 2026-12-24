# Claude build prompt: Claude Code Hooks: Make Claude Pass Your Checks | Rethinking Claude Code Best Practices

Part 5 of the Claude Code Best Practices series.

Paste this into Claude Code from the root of your repo. It sets up a Stop hook from Anthropic's guide, "Rethinking Claude Code best practices", and the Claude Code docs, and changes nothing unless you say yes. It was written from the guide and the docs, checked 2026-12-23. Nothing here was run for the video.

Goal: help me make Claude pass my checks before it stops, using the Stop hook in Anthropic's guide "Rethinking Claude Code best practices" (https://claude.dev/blog/rethinking-claude-code-best-practices/): one command that runs my checks, a Stop hook that exits 2 when they fail, and deny rules that protect the checks.
Steps, in order:
1. Look first, and change nothing. Tell me which command runs my tests (from package.json, a Makefile, our CI config or the README), how long it takes, and what exit code it gives when a test fails. List any hooks already in .claude/settings.json, .claude/settings.local.json and ~/.claude/settings.json. Leave .env files closed, and never print an env value or a key.
2. Propose scripts/check.sh with the checks that have to pass before a pull request, and say which slow ones you'd leave for CI so the hook stays well under the 600-second default timeout.
3. Propose .claude/hooks/on-stop.sh from the guide's example: it runs the checks, sends their output to stderr, and exits 2 when they fail, never 1, because exit 1 lets Claude stop anyway. Keep the guide's last echo line. If you suggest a retry limit, use the guide's three-tries version and tell me failing code can then still get past the hook.
4. Propose the guide's Stop block for .claude/settings.json, merged into what's there, and check it parses as JSON.
5. Propose deny rules for .claude/settings.json: Edit(/.claude/hooks/**), Edit(/.claude/settings*.json), Edit(/scripts/check.sh), and one for my acceptance tests folder if I have one. Say which edits they would also block for me.
6. Check every file against the Claude Code hooks docs (https://code.claude.com/docs/en/hooks). If the docs and the guide disagree, go with the docs and tell me.
7. Don't recommend --dangerously-skip-permissions, broad allow rules, or switching any check off.
8. Ask me before every change, one at a time, on a new branch, and show me the diff first. Add the deny rules last, in one edit, because they apply right away and can block your own edits. Leave pushing to me.
9. When it's in, tell me how to break one test on purpose and run /hooks, so I can see the hook send you back.
Output: my test command and its failing exit code, the proposed files, the deny rules, and the one change I should make first.
