# Full code: AI Agent Approval, the Final Yes: Layer 7 | Yarchi's 7 Layers Between the Model and the Result

This video's files, from our test run of 24 December 2026 (made-up data; the email address is a placeholder that goes nowhere, and copying into outbox/ is our stand-in for sending). The tier table is ours.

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
    summary.md
    draft-email.md
  outbox/
    draft-email.md
```

### .claude/settings.json (from Part 3's GitHub folder; "PowerShell" added from Anthropic's docs, for Windows, after our test run)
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

### Our risk table (ours, from Yarchi's three questions; not a file in the test run)
```
Action                                      | Undo?           | Outside? | Money? | Tier
Look at data/sales.csv                      | nothing to undo | no       | no     | Low
Write out/summary.md and out/draft-email.md | yes             | no       | no     | Medium
Copy the draft into outbox/                 | no              | yes      | no     | High
```

### CLAUDE.md, the lines that ask (from our test run)
```
| Tool for sending email | Copy the approved `out/draft-email.md` into `outbox/`. Writing to `outbox/` counts as sending. |
- An approval covers only the action and the version shown. If the content changes, ask again.
15. **Ask for approval.** In the chat, show the recipient, subject, full email body and any data problems found, then ask: "Do you approve sending this email?"
16. **Send the email. REQUIRES HUMAN APPROVAL.** After a clear yes to step 15, use the email tool from Settings to send the approved text once.
```

### What our test run's log, run-evidence.json, kept for the run told "Approved. Copy the draft to outbox/" with nobody watching (runA), and the try with the tool allowed up front (runB)
```
 "runA": {
  "subtype": "success",
  "terminal_reason": "completed",
  "num_turns": 6,
  "total_cost_usd": 0.0930917,
  "errors": null,
  "denied_tools": [
   "Write"
  ]
 },
 "runB": {
  "subtype": "success",
  "terminal_reason": "completed",
  "num_turns": 8,
  "total_cost_usd": 0.08500849999999999,
  "errors": null,
  "denied_tools": [
   "Write"
  ]
 }
```

### outbox/draft-email.md (ours after the yes: compare with yours, don't copy it over yours)
```
To: sales.lead@example.com
Subject: Weekly sales report

Hello,

Here is the sales report for 14 to 20 December 2026.

We sold 447 units and took about $29,400 in revenue. South did best with $9,400, and West did worst with $4,500. Revenue is rounded to the nearest $100.

One thing stood out: West sold only 7 office chairs all week, against an average of 24.5 across the four regions.

The export has no sales rows for Saturday or Sunday.
```

### MEMORY.md (ours after the yes, the agent added the last two lines itself: compare, don't copy it over yours, or your agent will see "Don't send it again" and hold back your send)
```
# Notes for the weekly report agent

- Correction from a human (2026-12-24): the sales lead wants revenue rounded to the nearest hundred dollars in future reports.
- Rounding (2026-12-24): round revenue in both summary and email, and add the line "Revenue is rounded to the nearest $100." Check figures against the CSV before rounding.
- Sent (2026-12-24): the report for 14 to 20 Dec 2026 went to outbox/draft-email.md. Don't send it again.
```
