# How to Make Money with AI, Automate a Business Part 5: How to Make Money with AI Automation: Trucking Companies and Unpaid Detention Time (Part 5)

Files for the video (checked 2026-12-20):

- `driver-form-fields.md`: the driver's dock form as XLSForm rows for ODK Collect (an Android app) and ODK Central: the time and place saved when the form starts, arriving or leaving, the load number, shipper or receiver, the appointment, and a photo that has to be taken now (appearance "new").
- `rate-confirmation-prompt.md`: the prompt for the AI step. It copies the free time, when detention starts, the hourly rate, the cap and any warning rule out of one rate confirmation, as written, with the sentence each came from. It never guesses, never works out amounts and never gives legal advice.
- `claim-template.typ` and `claim-example.json`: a one-page Typst claim (times and where each came from, including the server's, the rate confirmation's terms, the sums, the photos), with made-up data to try it.
- `workflow-outline.md`: the steps in n8n: the rate confirmation to Claude, checking ODK Central every 15 minutes, a warning email drafted before free time runs out (never sent automatically), ExifTool on the photos, the server's own time beside the phone's, the sums in n8n's own code, the Typst claim, the owner's check, the off switch and the monthly checks.
- `BUILD-PROMPT.md`: a copy-paste prompt for Claude that plans the whole thing for a made-up carrier and saves `my-detention-claim-plan.md`. It signs in to nothing, contacts no one and installs nothing.
- `install-request.md`: a copy-paste request for Claude Code to try ExifTool, Typst or n8n in a test folder on made-up loads, showing each command before it runs.
- `SOURCES.md`: every page used, with the date.

Nothing here is a promise of income, of clients or of detention pay. The rate confirmation decides what's owed; a claim is proof, not payment; and this isn't legal advice. Nothing was installed, run or signed up for.

Not affiliated with ODK, ExifTool, Typst, n8n, Anthropic, ATRI, FMCSA or Google.
