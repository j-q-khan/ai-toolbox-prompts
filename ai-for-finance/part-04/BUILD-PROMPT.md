# Claude build prompt: AI for Finance, Part 4 (facts checked 2026-12-08)

Paste this into the Claude app (with file creation turned on) or Claude Code, in a new chat or an empty folder. It writes one skill folder for your own month-end checklist, instructions only, with no scripts, and marks it as a draft for review.

Goal: write my own agent skill, month-end-checklist, as a folder with one SKILL.md file, following the Agent Skills format (agentskills.io/specification): a short YAML header with name and description, then plain instructions.
Inputs: I'll paste my month-end checklist after this prompt, as a plain list of steps. If I don't, use this invented one for a made-up design studio, Larkfield Studio: bank reconciliation, credit card reconciliation, accruals for unbilled freelancer hours, prepaid software amortisation, payroll entry check, variance review against budget, sign-off by the finance lead.
Steps, in order:
1. Write the SKILL.md text and show it to me in your reply first. Write no file and make no folder until I say yes.
2. The header has name: month-end-checklist and a description of one or two sentences saying what the skill does and when to use it (for example "Use when I ask to run or check my month-end checklist").
3. Under the header, turn my checklist into numbered instructions: for each step, what to gather, what to compare, what to flag for a person, and what the output looks like (a table with step, status, notes, open items).
4. Add these rules to the instructions, word for word: "Never post to a ledger, approve anything or send anything. Every figure must be re-added with a formula in the spreadsheet. Use invented data unless my employer has approved this tool for real data. This is not financial, tax or audit advice."
5. Add a first line under the header: "Draft for review by a qualified accountant."
6. No scripts, no other files, no links, and no real company, person or account names.
7. After my yes: if you're in Claude Code, make a folder called month-end-checklist (if it already exists, stop and tell me), save SKILL.md in it, and zip the folder as month-end-checklist.zip, so I can upload it in the Claude app under Customize, Skills, Upload a skill. If you're in the Claude app, give me SKILL.md to download and tell me to put it in a folder called month-end-checklist and zip that folder.
Safety: instructions only; install nothing; run nothing except making the folder and the zip; touch nothing outside month-end-checklist; open nothing on the internet.
Output: month-end-checklist/SKILL.md (and month-end-checklist.zip in Claude Code), plus a three-line note saying what you made and how to add it. Mark the note "Draft for review by a qualified accountant."
