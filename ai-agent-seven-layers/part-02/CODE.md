# Full code: AI Agent Instructions From Your SOP: Layer 2 | Yarchi's 7 Layers Between the Model and the Result

This video's files, from our test run of 24 December 2026 (made-up data; the whole generated CLAUDE.md is in the GitHub folder, about 1,400 words). Keep to your test folder.

### Your folder after this part
```
weekly-report/
  CLAUDE.md
  SOP.md
  data/
    sales.csv
```

### Start Claude Code inside the folder
```
cd weekly-report
claude --model claude-opus-5-6
```

### The rewrite prompt (from Yarchi's article; paste the whole of SOP.md under its last line, then the paragraph below)
```
You are writing instructions for an AI agent that will do this job.
Below is our existing procedure document.
Rewrite it as numbered steps. Rules:
1. Every step must be one specific action or one specific output.
2. Name the tool or data source used in each step.
3. List the edge cases explicitly and say what to do in each.
4. Add 2 to 3 short, realistic examples of a correct result.
5. Mark every step that sends, pays, deletes or publishes as
"REQUIRES HUMAN APPROVAL".
6. If information is missing, the agent must ask, not guess.
Procedure document:
```

### The paragraph we added after SOP.md (from our test run)
```
The export is the file data/sales.csv with columns date, region, product, units, revenue_usd. The summary goes in out/summary.md and the draft email in out/draft-email.md. Reply with only the finished instructions, in Markdown. Do not create any files.
```

### Then type this to save the reply (our line; we saved it ourselves, so this route wasn't run by us)
```
Save that as CLAUDE.md.
```

### The two settings Claude left NOT SET (as it wrote them)
```
| Sales lead's email address | **NOT SET** |
| Tool for sending email | **NOT SET** |
```

### The same two settings, filled (our test run)
```
| Sales lead's email address | sales.lead@example.com |
| Tool for sending email | Copy the approved `out/draft-email.md` into `outbox/`. Writing to `outbox/` counts as sending. |
```

### For our sample data, start each run with
```
Run the weekly sales report for the week of 14 December 2026.
```
