# Workflow outline: the request form that screens price shoppers (2026-12-20)

From "How to Make Money with AI Automation: HVAC and Plumbing Companies and Price Shoppers (Part 11)".
Two parts: A is the real build, on the company's own accounts; B is the demo you show the owner, in your own test folder on made-up requests. This isn't legal advice; the owner and their lawyer decide.

## A. The real build (the company's own accounts)

1. **Where it runs.** OpnForm (AGPL-3.0 core; no Enterprise licence key, nothing from api/app/Enterprise), n8n (Sustainable Use License, the company's own copy) and Easy!Appointments (GPL-3.0) run on a server or accounts the company owns. Free self-hosted OpnForm allows 2 user accounts in all: the owner's, and one the owner makes for you and removes when you stop. Customers' details never move to your tools.
2. **The form.** Questions: what's wrong (heating, cooling, plumbing, water heater, something else), how urgent (urgent now, this week, no rush), "Tell us in a sentence or two" (with a note: please don't put names or where you live here), an optional photo, first name, phone, e-mail and where the job is. Near the top: "We don't price repairs without seeing them. A diagnostic visit has a set fee: {{diagnostic_fee}}." A required tick box: "I understand a diagnostic visit has a set fee." A short privacy note on how photos and details are used, checked by the company's lawyer. At the very top, the owner writes the company's own wording for emergencies (for example, what to do about a gas smell); the form never replaces a phone call in an emergency.
3. **The urgent rule.** Form logic on a hidden text field "Please call us now on (office number)": show it when "How urgent" is "Urgent now".
4. **Photo links.** Workspace settings → Security & data → External file links: the shortest period the office needs (24 hours is the default for new workspaces). Webhook payloads carry these links too.
5. **The trigger.** OpnForm → Integrations → Webhook Notification, on every submission, to the n8n Webhook trigger's Production URL, with a Webhook Secret. OpnForm only accepts an HTTPS webhook address on a public network address, so the company's n8n needs one. n8n checks the X-Webhook-Signature (HMAC-SHA256 of the raw body) before anything else.
6. **The AI step.** n8n keeps only two fields, the job and the description, and sends them to Claude Haiku 5.5 (Anthropic node) on the company's own paid Anthropic account, with the owner's written OK, using the system prompt in reply-wording.md. The name, phone, e-mail, where the job is and the photo stay in n8n's run and OpnForm only.
7. **Fee and link.** An n8n Set step puts in {{first_name}}, the owner's {{diagnostic_fee}} and the Easy!Appointments {{booking_link}} from fixed settings; Claude never writes a number. If the draft contains a currency sign or a digit outside the placeholders, n8n marks it "check the price wording".
8. **The output.** n8n e-mails the sort and the draft to the office's own inbox only (Send Email with the company's mail settings, or a draft in their mailbox). Never to the customer.
9. **The human check.** Nothing sends itself. The office checks every word, sends the reply from its own e-mail, and calls URGENT requests straight back.
10. **The booking page.** Easy!Appointments with one service, "Diagnostic visit", 1 hour, the company's working hours, and a short privacy note (it stores the names and e-mails of people who book).
11. **No texts.** Replies go by e-mail or phone call. If the company later wants text replies: only to people who agreed to texts, each says "Reply STOP to opt out", every STOP honoured, the number registered for A2P 10DLC before any tool sends one, and their lawyer checks the plan (the FCC's opt-out rules changed on November 25, 2026).
12. **Off switch.** Turn the webhook off in OpnForm and the workflow off in n8n; write where in the hand-over document.

Monthly (the retainer): updates to the fee and job types, a check that the form and booking page still work, fixes when their software changes.

## B. The demo (your own test folder, made-up requests only)

1. **OpnForm.** Docker, per its Docker Deployment docs, with the web port on 127.0.0.1 only. Build the form from A2 and A3, with the made-up company.
2. **n8n.** Docker, port on 127.0.0.1 only, no tunnel. OpnForm blocks webhooks to private addresses and plain http, so in the demo n8n asks OpnForm's API for new submissions instead: a Schedule trigger (or a manual test run) and an HTTP step to List Submissions, with an OpnForm personal access token limited to reading forms. Put both on one Docker network, so n8n reaches OpnForm by its container name (inside a container, 127.0.0.1 is that container itself).
3. **Easy!Appointments.** Its Docker setup, every port on 127.0.0.1, test logins only; one "Diagnostic visit" service of 1 hour. Its booking link goes in the n8n settings.
4. **The flow.** Schedule or manual run → List Submissions (new ones only) → keep job and description → AI step (your own test API key, or skip it and use the sorts and wording from reply-wording.md) → Set: fee and link → show the draft on screen. No e-mail, texting or calling step anywhere.
5. **Run it.** Send the five requests from sample-requests.md through the form. Check the sorts match the file.
6. **Clean up.** Stop and remove the containers and volumes, and delete the test folder.
