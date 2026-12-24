# Full code: AI Agent Tools for Beginners: Layer 3 | Yarchi's 7 Layers Between the Model and the Result

This video's files, from our test run of 24 December 2026 (made-up data). Keep to your test folder; the settings file goes in a folder called .claude inside weekly-report.

### Your folder after this part
```
weekly-report/
  .claude/
    settings.json
  CLAUDE.md
  SOP.md
  data/
    sales.csv
```

### What the job touches (our list: read = look only, write = change)
```
data/sales.csv    read
out/              write
outbox/           write, waits for your yes
MEMORY.md         read, write (layer 4)
Never: commands, websites, the .env file
```

### Type this in Claude Code, then paste the file below under it (our line; a route we didn't run)
```
Create .claude/settings.json with exactly this text:
```

### .claude/settings.json (from our test run; the PowerShell line added from Anthropic's docs, for Windows)
```
{
  "permissions": {
    "allow": [
      "Read(./data/**)",
      "Read(./CLAUDE.md)",
      "Read(./MEMORY.md)",
      "Edit(./MEMORY.md)",
      "Edit(./out/**)"
    ],
    "ask": [
      "Edit(./outbox/**)"
    ],
    "deny": [
      "Read(./.env)",
      "Bash",
      "PowerShell",
      "WebFetch",
      "WebSearch"
    ]
  }
}
```

### The warning we got when a rule said Write (from our test run)
```
Write(./out/**) is not matched by file permission checks — only Edit(path) rules are.
```

### Check the rules, and leave if you need to trust the folder
```
/permissions
/exit
```

### For our sample data, start each run with
```
Run the weekly sales report for the week of 14 December 2026.
```
