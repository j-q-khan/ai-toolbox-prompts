# How to Make Money with AI, Automate a Business Part 4: How to Make Money with AI Automation: Law Firms and New Client Enquiries (Part 4)

Files for the video (checked 2026-12-20):

- `intake-form-questions.md`: the form's top line (automated, not a lawyer, no legal advice, not yet a client) and the five short questions; phone enquiries are typed into the same form.
- `sorting-prompt.md`: the prompt for the AI step. It sorts one enquiry against the firm's practice areas and returns the same fields every time (name, contact, matter type, the other side's names, any deadline, fit yes / no / unsure). It never says whether someone has a case.
- `workflow-outline.md`: the steps in n8n: Formbricks webhook, the sort, a line in the firm's spreadsheet, a draft email (never sent automatically), the lawyer's conflict check and decision, the off switch, and the monthly checks.
- `BUILD-PROMPT.md`: a copy-paste prompt for Claude that plans the whole sorter for a made-up firm and saves `my-law-intake-plan.md`. It signs in to nothing, contacts no one and installs nothing.
- `install-request.md`: a copy-paste request for Claude Code to try Formbricks, docassemble or n8n in a test folder on made-up enquiries, showing each command before it runs.
- `SOURCES.md`: every page used, with the date.

Nothing here is a promise of income or of clients, and it isn't legal advice; rules differ by state. Nothing was installed, run or signed up for.

Not affiliated with Formbricks, docassemble, n8n, Anthropic, the Florida Bar, the State Bar of California or Google.
