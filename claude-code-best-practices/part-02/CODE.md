# Full code: Claude Code CLAUDE.md: Run /doctor prompt-audit | Rethinking Claude Code Best Practices

The checklist the description links to, written from Anthropic's guide and the Claude Code docs, checked 2026-12-23; not run for this video.

### claude-md-trim-checklist.md
```
# Trim your CLAUDE.md: a checklist from "Rethinking Claude Code best practices" (facts checked 2026-12-23)

Guide: Lydia Hallie, Anthropic, Dec 16, 2026
https://claude.dev/blog/rethinking-claude-code-best-practices/
Docs: https://code.claude.com/docs/en/memory and https://code.claude.com/docs/en/best-practices
This is our own checklist of the guide's steering part, not the guide's text. Read the guide for the details.

## 1. Run the audit
- [ ] claude --version shows 2.1.283 or later (claude update if not).
- [ ] In a Claude Code session in your repo, run /doctor prompt-audit.
- [ ] Go through its proposed edits. Nothing in your files changes until you ask Claude to apply them.
- [ ] If it won't start: the bundled /claude-api skill must not be turned off (skillOverrides, disableBundledSkills).
- [ ] Optional: /context, to see how much space your CLAUDE.md files take up.

## 2. Take out what newer models don't need
- [ ] Descriptions of your code, like the folder structure.
- [ ] "Think hard", "be thorough": use /effort instead (for example /effort high).
- [ ] IMPORTANT, MUST, NEVER in capitals: keep the rule, as a normal sentence.
- [ ] Step-by-step procedures, like a release: move them to a skill.
- [ ] Fixes for a mistake from months ago.
- [ ] Anything a tool can check, like formatting: a linter or a hook.

## 3. Keep what Claude can't see, with its reason
- [ ] For every line: could Claude find this by reading the code? Would it actually go and look? Both yes: leave it out.
- [ ] Keep things like the exact command that runs your tests.
- [ ] Each rule you keep has its reason ("... because ...").
- [ ] Under 200 lines per CLAUDE.md file.

## 4. Hard rules
- [ ] A never or always in CLAUDE.md is still up to the model.
- [ ] A rule that can't break: a deny rule, a hook or a CI check (Claude Code Best Practices, Parts 3 and 5).

## Then
- [ ] Run /doctor prompt-audit again whenever you move to a new model.
```
