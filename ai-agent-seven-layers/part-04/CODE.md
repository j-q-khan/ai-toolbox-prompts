# Full code: AI Agent Memory With MEMORY.md: Layer 4 | Yarchi's 7 Layers Between the Model and the Result

This video's files, from our test run of 24 December 2026 (made-up data). Keep to your test folder; MEMORY.md sits beside CLAUDE.md in weekly-report. Our MEMORY.md here has notes 1 and 2 only: its third note, from the approval run, belongs to layer 7.

### Your folder after this part
```
weekly-report/
  .claude/
    settings.json
  CLAUDE.md
  MEMORY.md
  SOP.md
  data/
    sales.csv
```

### The memory block: paste it at the very end of CLAUDE.md (from Yarchi's article)
```
## Memory

Before starting any task:
1. Read MEMORY.md. Follow every rule in it.
After finishing any task:
2. Add to MEMORY.md only what will matter next time:
a decision and why, a correction from a human,
a new preference, a step that failed and the fix.
3. Keep each note to one line. Delete notes that are wrong.
Never store passwords, keys or personal data in MEMORY.md.
```

### Type this in Claude Code to start the notebook (our line; a route we didn't run)
```
Create MEMORY.md with exactly this line: # Notes for the weekly report agent
```

### For our sample data, start the run with
```
Run the weekly sales report for the week of 14 December 2026.
```

### When it asks to send, say not yet, then give the correction (our line; our test run's exact wording wasn't kept)
```
The head of sales wants revenue rounded to the nearest hundred dollars in future reports. Add that to MEMORY.md.
```

### MEMORY.md from our test run (notes 1 and 2 of 3; note 2 was written by the agent)
```
# Notes for the weekly report agent

- Correction from a human (2026-12-24): the sales lead wants revenue rounded to the nearest hundred dollars in future reports.
- Rounding (2026-12-24): round revenue in both summary and email, and add the line "Revenue is rounded to the nearest $100." Check figures against the CSV before rounding.
```

### The agent's question in our interactive run, when the note clashed with the exact figures
```
Should I send the draft as it is, with exact figures, or round the revenue first?
```

### If your agent ever skips its notebook: a line for CLAUDE.md, from Claude Code's memory docs (not in our test run)
```
@MEMORY.md
```
