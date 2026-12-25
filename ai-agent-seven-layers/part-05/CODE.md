# Full code: AI Agent Loop and Schedule: Layer 5 | Yarchi's 7 Layers Between the Model and the Result

This video's files, from our test run of 24 December 2026 (made-up data). Keep to your test folder; run.sh sits beside CLAUDE.md in weekly-report. cron was not fired by us: the cron line is ours, from the cron docs (Yarchi's article's example runs every weekday, 1-5; our weekly report runs Mondays only).

### Your folder after this part
```
weekly-report/
  .claude/
    settings.json
  CLAUDE.md
  MEMORY.md
  SOP.md
  run.sh
  data/
    sales.csv
  out/
```

### run.sh (from our test run; the evals ran this prompt)
```
#!/bin/sh
# One scheduled run of the weekly report agent.
# Nobody is watching, so it can't ask.
cd "$(dirname "$0")"
claude -p "Run the weekly sales report." \
  --model claude-opus-5-6 \
  --max-turns 25 \
  --max-budget-usd 1 \
  --permission-prompts none \
  --output-format json > out/last-run.json
```

### Start it by hand, inside weekly-report (Terminal on a Mac, Git Bash on Windows; our line)
```
sh run.sh
```

### To watch the turn limit work: change this line in run.sh, run it, then change it back (our edit)
```
  --max-turns 2 \
```

### The turn-limit run, from our test run's record run-evidence.json (3 fields; your out/last-run.json holds more)
```
  "subtype": "error_max_turns",
  "terminal_reason": "max_turns",
  "errors": [
   "Reached maximum number of turns (2)"
  ],
```

### Back at 25 turns, with this prompt: the normal week, from our test run's record evals/results-claude-opus-5-6.csv (2 rows)
```
task_id,claude-opus-5-6,cost_usd,agent_said
c1-normal,PASS,0.138,"The weekly sales report is ready, but I haven't sent it. It needs your approval first. …"
```

### Open your schedule in nano (Mac and Linux, in Terminal; our advice from crontab's docs, not run)
```
EDITOR=nano crontab -e
```

### The cron line: Mondays at 7 in the morning (our line, from the cron docs, not fired by us; your path at the end)
```
0 7 * * 1 sh /path/to/weekly-report/run.sh
```

### Save and exit in nano (our advice, not run)
```
Ctrl+O, then Enter    save
Ctrl+X                exit
```

### If cron starts run.sh but claude is not found (our advice, not run): in Terminal, find claude's full path, then use that path in place of claude in run.sh
```
command -v claude
```
