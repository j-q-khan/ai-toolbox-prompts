# Full code: Ralph Loop Explained: The Simplest Agent Loop for Claude Code

This video's file, our own, written from the docs above (checked 2026-12-15). It's a prompt file, not a program: Claude Code follows it once the loop is started. Also in `guide/agent-orchestration-github/part-03/` with its README.md.

### PROMPT.md
```
# PROMPT.md: a new handmade mug
Example from "Ralph Loop Explained".
The shop is invented. From the docs, 2026-12-15.

Each pass, do only one thing:
1. Open plan.md. If it's missing, make it
   from the three jobs below, none done.
2. Pick the first job not marked done.
3. Do that one job, and nothing else.
4. Mark it done in plan.md, with one line
   on what you changed.

The jobs, in order:
- research: facts from mug.txt, into notes.md
- write: the mug's page, into page.md
- check: page.md against notes.md; fix it

Rules:
- Work only in this folder.
- Use only facts from mug.txt. Invent none.
- Never publish. A person does that.
- Never delete files. Send nothing anywhere.
- If a job fails, write why in plan.md.
  The next pass tries it again.

When all three jobs are marked done in
plan.md, output the completion promise
DONE, and only if it's true.
```

### The start command (also in README.md)
```
/ralph-loop "Follow PROMPT.md" --max-iterations 10 --completion-promise "DONE"
```
