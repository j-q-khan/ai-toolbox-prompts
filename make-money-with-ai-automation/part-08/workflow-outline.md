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
