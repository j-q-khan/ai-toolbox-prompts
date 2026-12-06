# CLAUDE.md checklist (facts checked 2026-12-05 against code.claude.com/docs and support.claude.com)

## Make it and check it
- [ ] In Claude Code, inside your code folder, type /init. It writes a first version; check what it wrote.
- [ ] Type /context all and find CLAUDE.md under Memory files. Missing? Start Claude Code inside that folder.

## Where each file goes (all are joined; none overrides another)
- [ ] ~/.claude/CLAUDE.md: your preferences for every folder
- [ ] ./CLAUDE.md or ./.claude/CLAUDE.md: shared with your team through Git
- [ ] ./CLAUDE.local.md: only yours, in this folder; add CLAUDE.local.md to .gitignore
- [ ] A CLAUDE.md in a subfolder loads when Claude works on a file in that subfolder
- [ ] Organisations can add a managed policy CLAUDE.md for every machine they manage
- [ ] Two lines that clash? Claude may pick one arbitrarily, so remove one. /memory opens any of these files.

## What to keep (under 200 lines)
- [ ] The exact test, typecheck and lint commands, and how to run one test file
- [ ] Places where the code is misleading
- [ ] Decisions that aren't written down in the code
- [ ] Anything you've had to correct twice
- [ ] Concrete lines: "Use 2-space indentation", not "Format code properly"

## What to cut
- [ ] Anything Claude can work out from the code (/doctor suggests cuts)
- [ ] Long descriptions of your architecture and folder layout
- [ ] IMPORTANT, ALL CAPS and other piled-on emphasis
- [ ] Stale or clashing lines (/doctor prompt-audit, Claude Code v2.1.283 or later)
- [ ] Rules that must always hold: use a hook or a deny rule instead, because CLAUDE.md is guidance, not enforcement

## Auto memory (on by default)
- [ ] Claude's own notes, one set per code folder: ~/.claude/projects/<project>/memory/, indexed by MEMORY.md
- [ ] The first 200 lines or 25KB of MEMORY.md load each session, whichever comes first
- [ ] "Remember this" goes to auto memory. For CLAUDE.md, say "add this to CLAUDE.md" or edit it in /memory
- [ ] The # quick-memory shortcut was removed in v2.0.70 (December 15, 2025)
- [ ] Turn auto memory off with the switch in /memory. Its files are plain text you can edit or delete.

## AGENTS.md (Claude Code v2.1.277 or later)
- [ ] By default, loaded only when there's no CLAUDE.md or CLAUDE.local.md in your folder or above it (the Project instructions setting in /config changes this)
- [ ] To share one file, put @AGENTS.md at the top of a CLAUDE.md next to it (on Windows, use this, not a symlink)

## Bigger setups
- [ ] Long reference material: a skill (.claude/skills/<name>/SKILL.md), opened only when a task needs it
- [ ] Rules for some files only: .claude/rules/<topic>.md with paths: in its frontmatter

## Cowork's names for it
- [ ] Global instructions: Settings > Cowork (newer layout: Instructions for Claude in Settings > Your Claude)
- [ ] Folder instructions: when you pick a local folder in the desktop app
- [ ] In a folder with no CLAUDE.md, the desktop app loads AGENTS.md
