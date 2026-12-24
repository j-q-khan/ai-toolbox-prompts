# Full code: How to Build an AI Agent for Beginners: Layer 1 | Yarchi's 7 Layers Between the Model and the Result

This video's files, from our test run of 24 December 2026 (made-up data; sales.csv and SOP.md are in this GitHub folder under weekly-report/, and our two check-result files under evals/). Make the folder in your home folder and start Claude Code from inside it, in PowerShell (Windows) or Terminal (Mac); the first time, Claude Code asks whether you trust the folder. The full name claude-opus-5-6 is a fixed snapshot (Anthropic, Models overview, checked 24 December 2026). Our five checks (evals/evals.csv) need the agent's instructions (Layer 2) and are built step by step in Layer 6, so they are results to look at, not a script to run yet; five is a small sample, so aim for about twenty.

### The folder
```
weekly-report/
  SOP.md
  data/
    sales.csv
```

### Start Claude Code on the locked model
```
cd weekly-report
claude --model claude-opus-5-6
```

### SOP.md
```
# Weekly sales report (how we do it now)

Every Monday morning someone opens last week's sales export, works out the totals,
writes a short summary for the team and emails it to the sales lead.

- Total revenue and units for the week.
- Which region did best and which did worst.
- Anything odd, like a product that sold almost nothing somewhere.
- Keep it to one page. Plain words, no jargon.
- Email it to the sales lead with the subject "Weekly sales report".
```
