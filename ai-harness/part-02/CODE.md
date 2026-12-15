# Full code: AGENTS.md Explained: One Instructions File for Codex, Copilot and Claude Code

Two files from this video: an AGENTS.md template with the five sections the agents.md site suggests, and a one-line CLAUDE.md that makes Claude Code load it (written from the makers' docs, checked 2026-12-15, and not run). Put both in your repo's top folder, then swap each REPLACE in AGENTS.md for your own details.

### AGENTS.md
```
# AGENTS.md

Instructions for coding agents working in this repo.
Swap each REPLACE for your own details, and delete what you don't need.

## Project overview
- What this repo is: REPLACE WITH ONE SENTENCE
- Main folders: REPLACE, for example src/ for the code and tests/ for the tests

## Build and test commands
- Install: REPLACE WITH YOUR INSTALL COMMAND
- Run the tests: REPLACE WITH YOUR TEST COMMAND
- Lint: REPLACE WITH YOUR LINT COMMAND

## Code style guidelines
- REPLACE, for example: Python 3.12, type hints on every function
- Match the style of the file you are editing.

## Testing instructions
- Run the tests after every change, and fix what fails before you finish.
- Add or update a test for any code you change.

## Security considerations
- Never print, commit or log secrets, keys or tokens.
- Don't edit .env files.
```

### CLAUDE.md
```
@AGENTS.md
```
