# Full code: CLAUDE.md Explained: How to Set Up the File Claude Code Reads Every Session (With Examples)

Written from Anthropic's Claude Code docs (checked 2026-12-05), not run for this video. Every example line is made up and generic: change each one to fit your own folder.

### 1. claude-md-template.md
```
<!-- An example CLAUDE.md, written from Anthropic's Claude Code docs (checked 2026-12-05).
     Save it as CLAUDE.md in your code folder, then change every line to fit your folder and delete what doesn't apply.
     Keep only what Claude can't work out from the code, and keep the whole file under 200 lines.
     HTML comments like this one are hidden from Claude, so notes for people cost nothing.
     Check it loaded: in Claude Code, type /context all and look under Memory files. -->
# Commands
- Typecheck: npm run typecheck
- Run all tests: npm test
- Run one test file: npx vitest run path/to/file.test.ts
- Run npm test before committing

# Conventions
- Use 2-space indentation
- Use the error helpers in src/lib/errors.ts, never throw raw strings
- Write dates on pages as 5 December 2026
- Explain each change in plain words

# Gotchas
- Integration tests need DATABASE_URL set, see .env.example
- src/legacy/ is still in use, but don't copy its patterns into new code
```

### 2. claude-local-md-example.md
```
<!-- Save as CLAUDE.local.md in your code folder: notes only you need, in this folder only.
     Add the line CLAUDE.local.md to your .gitignore file so Git leaves it out.
     While this file exists, Claude Code doesn't load an AGENTS.md here by default. -->
# My notes for this folder
- My test site runs at http://localhost:3000
- Use the sample data in test-data/sample.json, never real customer data
```

### 3. agents-md-import.md
```
<!-- A CLAUDE.md that shares one AGENTS.md with other coding tools. Save it as CLAUDE.md next to your AGENTS.md.
     The @AGENTS.md line pulls AGENTS.md in; Claude-only notes go under it. This works on Windows too, with no symlink.
     Imports keep things tidy but don't reduce the cost: the imported file loads with this one. -->
@AGENTS.md

## Claude Code
- Explain each change in plain words
```

### 4. rules-example.md
```
---
paths:
  - "tests/**/*.test.ts"
---
<!-- Save as .claude/rules/testing.md in your code folder. The paths lines above mean these rules
     apply only when Claude works with files that match. A rules file without paths loads every session. -->
# Testing
- Name each test file after the file it tests: src/cart.ts is tested in tests/cart.test.ts
- Run one test file with: npx vitest run path/to/file.test.ts
```

### 5. claude-md-checklist.md
```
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
```
