# Full code: Claude Code Setup: Rethinking Claude Code Best Practices, Anthropic's New Guide Explained

The checklist the description links to, written from Anthropic's guide and the Claude Code docs, checked 2026-12-23; not run for this video.

### claude-code-setup-checklist.md
```
# Claude Code setup: a checklist from "Rethinking Claude Code best practices" (facts checked 2026-12-23)

Guide: Lydia Hallie, Anthropic, Dec 16, 2026
https://claude.dev/blog/rethinking-claude-code-best-practices/
This is our own checklist of the guide's four parts, not the guide's text. Read the guide for the details.

## Before you start
- [ ] claude --version shows 2.1.283 or later (claude update if not).

## 1. Steering: CLAUDE.md
- [ ] CLAUDE.md keeps only what Claude can't see in the code, like the exact test command.
- [ ] Every rule has its reason; no rules in capitals.
- [ ] Run /doctor prompt-audit; it changes nothing until you ask.
Video: Claude Code Best Practices, Part 2.

## 2. Approving: auto mode
- [ ] Interactive sessions start in auto mode (2.1.283 or later).
- [ ] Auto mode lowers the risk, but doesn't remove it entirely (the guide).
Video: Claude Code Best Practices, Part 3.

## Saying no: deny rules and the environment
- [ ] Deny rules in .claude/settings.json for what can't be undone. Adapt the guide's examples; a wrong rule can block your own work.
- [ ] A sandbox, or a cloud session (paid plans that include Claude Code).
- [ ] Neither is a wall: a deny rule for a command only matches its text, and the sandbox isn't a security boundary.
Video: Claude Code Best Practices, Part 4.

## 3. Checking: tests, hooks, CI, review
- [ ] Tests that say what done means, looked over before Claude changes code.
- [ ] A Stop hook that runs them when Claude tries to finish.
- [ ] The same checks in CI on every PR.
- [ ] A fresh Claude review on every PR (Code Review on Team and Enterprise; /code-review on any plan).
Videos: Claude Code Best Practices, Parts 5 and 6.

## 4. Orchestrating: one session starts the others
- [ ] Projects: public beta on Pro, Max, Ultra, Team and Enterprise; rolling out with a waitlist on Pro, Max and Ultra; on Team and Enterprise an Owner turns it on.
- [ ] Ask for three threads at a time at most (a request, not a setting).
Video: Claude Code Best Practices, Part 7.

## Then
- [ ] Run the guide's setup prompt from the root of your repo (on the guide's page).
- [ ] Give Claude big tasks and let it run, then see where your sessions still get stuck.
```
