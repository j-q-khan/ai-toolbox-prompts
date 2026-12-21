# Full code: How to Make Money with AI Automation: Accounting Firms and Missing Tax Documents (Part 8)



### sample-checklist.md
```
# Sample client checklist for the document chaser (2026-12-20)

From "How to Make Money with AI Automation: Accounting Firms and Missing Tax Documents (Part 8)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the firm (Juniper Lane Tax), the clients, the e-mails, the employers, banks and lenders, the links and the dates. Save each block as its own file, with the file name shown, in one test folder. A real checklist is tax return information under section 7216 (even the names): it stays on the firm's own computer, and the firm fills it in, not you. This isn't legal advice.

## checklist.csv (one line per client and form; staff set received to yes when the form arrives in the portal)

client_id,client_name,email,form,comes_from,received,upload_link
C001,Dana Ruiz,dana@example.com,W-2,Employer: Harbor Bakery,yes,https://files.juniperlane.example/s/dana-made-up
C001,Dana Ruiz,dana@example.com,1099-INT,Bank: First Maple Bank,no,https://files.juniperlane.example/s/dana-made-up
C002,Sam Okafor,sam@example.com,W-2,Employer: Northgate Clinic,no,https://files.juniperlane.example/s/sam-made-up
C002,Sam Okafor,sam@example.com,1098,Mortgage lender: Cedar Home Loans,no,https://files.juniperlane.example/s/sam-made-up
C003,Lee Park,lee@example.com,1099-NEC,Client: Bright Signs Co.,yes,https://files.juniperlane.example/s/lee-made-up
C003,Lee Park,lee@example.com,1099-INT,Bank: First Maple Bank,yes,https://files.juniperlane.example/s/lee-made-up
C004,Ana Silva,ana@example.com,W-2,Employer: Riverside School District,no,https://files.juniperlane.example/s/ana-made-up

## reminder-log.csv (n8n adds one line per draft it makes)

client_id,draft_date,level
C001,2027-02-15,1
C002,2027-02-08,1
C002,2027-02-15,2
C004,2027-02-01,1
C004,2027-02-08,2
C004,2027-02-15,3

## What the next Monday run (2027-02-22) should give

- Dana Ruiz: draft, level 2 (second reminder): 1099-INT from First Maple Bank.
- Sam Okafor: draft, level 3 (last before a phone call): W-2 from Northgate Clinic, 1098 from Cedar Home Loans.
- Lee Park: nothing (every form received).
- Ana Silva: no draft; on the call list for staff (three reminders already).
```

### reminder-wording.md
```
# Reminder wording (template, 2026-12-20)

From "How to Make Money with AI Automation: Accounting Firms and Missing Tax Documents (Part 8)".
Drafted with Claude from made-up names only, for the firm's accountant to approve word for word before any real use. n8n fills in the parts in double curly brackets on the firm's own computer. Never ask a client to send tax forms by e-mail, and never put an amount, an account number or a tax ID number in a reminder.

## Subject lines

- Level 1: {{firm_name}}: a quick note about your tax forms
- Level 2: {{firm_name}}: still waiting on {{missing_count}} form(s)
- Level 3: {{firm_name}}: last reminder before we call

## Level 1 (friendly)

Hi {{first_name}},

We're getting your tax return ready, and we're still waiting on:
{{missing_forms}}

You can add them here, securely: {{upload_link}}
Please don't send tax forms by e-mail.

If a form hasn't come yet or you think it doesn't apply to you this year, reply and let us know.

{{staff_name}}, {{firm_name}}, {{firm_phone}}

## Level 2 (second reminder)

Hi {{first_name}},

A second reminder: we still need
{{missing_forms}}

Your return can't be finished until they're in. Add them here: {{upload_link}}
If you're stuck finding one, reply and we'll help.

{{staff_name}}, {{firm_name}}, {{firm_phone}}

## Level 3 (last before a phone call)

Hi {{first_name}},

We still don't have
{{missing_forms}}

We'll give you a call this week to sort it out together. If it's easier, add them here before then: {{upload_link}}

{{staff_name}}, {{firm_name}}, {{firm_phone}}

## One plain line per form (for the accountant to check; not tax advice)

- W-2: your yearly pay summary from each employer you worked for.
- 1099-INT: a form from your bank showing interest you earned.
- 1099-NEC: a form from each business that paid you for freelance work.
- 1098: a form from your mortgage lender showing the interest you paid.

Each missing form is listed as: {{form}}: {{plain_line}} (from {{comes_from}}).
```

### workflow-outline.md
```
# Workflow outline: the document chaser (2026-12-20)

From "How to Make Money with AI Automation: Accounting Firms and Missing Tax Documents (Part 8)".
Test with made-up clients only. Everything runs on the firm's own computer and in the firm's own accounts: the checklist, n8n, the mailbox and the upload links. This isn't legal advice.

1. **The checklist (the firm's own computer).** checklist.csv, one line per client and form, kept in the folder n8n may open (from n8n 2.0 that's ~/.n8n-files unless N8N_RESTRICT_FILE_ACCESS_TO says otherwise). Staff set received to yes when a form arrives in the portal. The firm builds its real list itself; you never see it (see safety-checklist.md).
2. **Weekly trigger (n8n Schedule Trigger, Weeks interval).** Every Monday morning. n8n is installed on the firm's own computer, which n8n's licence FAQ allows as long as you don't also sell the firm hosting. In a Docker test, publish its port to 127.0.0.1 only.
3. **Open and filter (Read/Write Files from Disk, Extract From File: CSV, then a Filter).** Keep the lines where received is no.
4. **Group by client and pick the wording.** Group the missing forms by client_id. Count that client's lines in reminder-log.csv: none so far gives level 1, one gives level 2, two give level 3, and three or more put the client on the call list instead of making a draft.
5. **Draft, never send (Gmail: Draft, Create; or the firm's own e-mail tool's draft option).** A staff member signs in to the firm's own mailbox in n8n's credential screen, so you never hold its password. One draft per client in the firm's own mailbox, from reminder-wording.md, with only the missing forms and that client's upload link. Add a line to reminder-log.csv.
6. **Staff check and send.** A staff member looks over the week's drafts, deletes any for forms that came in since, and sends the rest one at a time. n8n e-mails the call list to the staff member as a draft too.
7. **The upload place.** If the firm has a portal, every reminder carries its link and nothing else is needed. If it hasn't, a Nextcloud on the firm's own server (or the firm's own Nextcloud provider account, never yours): one folder per client shared as a File drop, with Password protect and Set expiration date (after the filing deadline). The password goes to the client by phone or in a separate message, never in the same e-mail as the link.
8. **The AI step (once, at build time).** Claude drafts reminder-wording.md from made-up names; the firm's accountant approves every word. No real client, form or document ever goes to Claude or any AI tool.
9. **Off switch.** Deactivate the n8n workflow; the checklist and files stay with the firm. Turn off each Nextcloud share at the end of the season. Write this in the hand-over document.

Monthly (the retainer): next season's checklist columns and wording, fixes when the e-mail tool, the portal or n8n changes, and a check that drafts are made each Monday. If that work would ever mean seeing the real checklist, the files or n8n's run history (past runs show real names), see safety-checklist.md first.
```

### safety-checklist.md
```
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
```
