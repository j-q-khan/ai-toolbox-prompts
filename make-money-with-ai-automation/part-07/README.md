# How to Make Money with AI, Automate a Business Part 7: How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)

Files for the video (checked 2026-12-20):

- `text-wording.md`: the clinic's short message when nobody picks up (press 1 for a text, in a staff member's own voice), the one text (who's writing, a call back, the emergency line, "Reply STOP to opt out"), the one opt-out confirmation, and the urgent alert staff see. Made-up clinic and numbers.
- `sample-calls.md`: made-up calls (answered, unanswered, busy, no press of 1, an opted-out number, a repeat caller) and made-up replies (common questions, two urgent ones, a STOP), each with what should happen.
- `clinic-questions.md`: a made-up clinic's list of common questions and answers, to load into AnythingLLM as its only document.
- `answer-settings.md`: the urgent-word list n8n checks before any AI step, the AnythingLLM workspace settings (query mode, telemetry off, the clinic's own Anthropic account) and the system prompt that drafts answers only from the clinic's list and never gives medical advice.
- `texting-checklist.md`: for the clinic and its lawyer before the first real text: A2P 10DLC registration, the press of 1, one informational text, STOP honoured at once, a log, quiet hours, privacy, people decide, the off switch.
- `workflow-outline.md`: the steps: Twilio rings the front desk first, the message and the press of 1, n8n's one text, replies in Chatwoot's texting inbox, the urgent check, AnythingLLM's draft, the private note a person sends, the off switch and the monthly checks.
- `BUILD-PROMPT.md`: a copy-paste prompt for Claude that plans the whole thing for a made-up clinic and saves `my-missed-call-plan.md`. It signs in to nothing, contacts no one and installs nothing.
- `install-request.md`: a copy-paste request for Claude Code to try Chatwoot, AnythingLLM or n8n in a test folder on made-up calls, showing each command before it runs.
- `CODE.md`: every file above in one page. `SOURCES.md`: every page used, with the date.

Nothing here is a promise of income, of clients or of bookings. A text doesn't answer the phone, and landlines can't get one. Texting needs A2P 10DLC registration first, every STOP is honoured at once, and whether a missed call counts as agreeing to a text isn't settled: the clinic checks with its own lawyer. This isn't legal advice. Nothing was installed, run or signed up for.

Not affiliated with Chatwoot, Mintplex Labs, AnythingLLM, n8n, Twilio, Bandwidth, Anthropic, The Ohio State University or Google.
