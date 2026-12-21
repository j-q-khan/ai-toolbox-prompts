# Safety checklist: before you touch any real client data (2026-12-20)

From "How to Make Money with AI Automation: Accounting Firms and Missing Tax Documents (Part 8)".
For you, the outside helper. This isn't legal advice; the firm and its lawyer decide.

Why: under 26 CFR 301.7216-1, tax return information includes "a taxpayer's name, address, or identifying number" given for a tax return, so even the checklist counts. A contractor who receives it is treated as a tax return preparer (301.7216-2(d)(2)), and misuse or careless sharing can be a crime under section 7216. Tax preparation firms are also covered by the FTC Safeguards Rule, which asks them to oversee service providers by contract (16 CFR 314.4(f)).

- [ ] I build and test with made-up clients only (sample-checklist.md).
- [ ] The firm loads its real checklist itself, on its own computer.
- [ ] n8n, the mailbox and any Nextcloud are the firm's own; nothing runs on my computer or my accounts.
- [ ] No AI tool sees a real client, a form or a document.
- [ ] Clients upload only to the firm's own portal or its own Nextcloud file drop, with a password and an expiration date.
- [ ] Reminders never ask for forms by e-mail and never contain an amount or ID number.
- [ ] I keep no copies of anything from the firm.
- [ ] The firm can show where this setup fits in its written information security plan.
- [ ] If my monthly work would ever mean seeing real data (the checklist, the files, or n8n's run history, which shows real names): the firm first gives me, in writing, the notice about sections 6713 and 7216, and our agreement spells out how I keep their data safe. Only what the job needs, and the firm removes my access when we stop.
- [ ] Paperless-ngx or any tool that opens tax documents: made-up files only, never connected to n8n or an AI.
