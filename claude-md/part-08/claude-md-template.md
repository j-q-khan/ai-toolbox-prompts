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
