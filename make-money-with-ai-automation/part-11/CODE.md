# Full code: How to Make Money with AI Automation: HVAC and Plumbing Companies and Price Shoppers (Part 11)



### sample-requests.md
```
# Sample requests for the price-shopper screening demo (2026-12-20)

From "How to Make Money with AI Automation: HVAC and Plumbing Companies and Price Shoppers (Part 11)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the company (Northfield Heating & Plumbing), the customers, the descriptions, the phone numbers (555-0100 to 555-0199 are set aside for examples), the e-mail addresses (example.com is set aside for examples) and the towns. There are no street addresses and no photos. Save the block below as requests.csv in one test folder. A real company's requests are its customers' details: they stay in the company's own accounts, never in your tools.

## requests.csv (one line per form sent in; only job and description ever go to the AI step)

request_id,first_name,phone,email,town,job,urgency,description,photo,fee_ok
R01,Sam,555-0121,sam@example.com,Northfield,heating,this week,"Furnace clicks but won't light. How much to fix it?",yes,yes
R02,Ana,555-0134,ana@example.com,Northfield,plumbing,urgent now,"Water coming through the kitchen ceiling",no,yes
R03,Leo,555-0146,leo@example.com,Eastbrook,other,no rush,"Can you fit solar panels on my roof?",no,yes
R04,Priya,555-0152,priya@example.com,Northfield,cooling,this week,"AC runs but blows warm air. What's your price?",yes,yes
R05,Tom,555-0168,tom@example.com,Eastbrook,water heater,no rush,"Water heater makes a banging noise when it heats up",no,yes

## What the demo should give

- Sam: needs a visit. Reply with the set fee and the booking link.
- Ana: urgent. The form showed the office number when she picked "urgent now"; the office calls her straight back, and the draft only says they're calling.
- Leo: not a job we do (solar panels). A polite reply, no booking link.
- Priya: needs a visit. Reply with the set fee and the booking link; no price for the repair.
- Tom: needs a visit. Reply with the set fee and the booking link.
- Nothing is sent: each draft shows on screen, and in the real build it goes to the office's inbox only.
```

### reply-wording.md
```
# Reply wording (template, 2026-12-20)

From "How to Make Money with AI Automation: HVAC and Plumbing Companies and Price Shoppers (Part 11)".
Drafted with Claude from made-up requests only, for the owner to approve word for word before any real use. The parts in double curly brackets are filled in by the automation: {{first_name}} from the form, {{diagnostic_fee}} and {{booking_link}} from the owner's own settings, never by the AI. The AI step sees only the kind of job and the description. This isn't legal advice.

## The instruction the AI step gets (system prompt)

You sort one service request for a heating, cooling and plumbing company and draft a short reply for the office to check and send. You get only the kind of job and the customer's description. Answer with one sort on the first line, exactly one of: VISIT, URGENT, NOT_OURS. The company does heating, cooling, plumbing and water heaters; anything else is NOT_OURS. Anything that sounds like water coming in now, no heat in freezing weather, a gas smell, sparks or burning is URGENT. Everything else the company does is VISIT. Then write two to four friendly sentences, using {{first_name}} as the name. Never name a price, a cost or a range. Never guess the fault or the cause. Never give repair or safety instructions. Never promise a time. For VISIT, say the company doesn't price repairs without seeing them, mention the diagnostic visit and leave the placeholders {{diagnostic_fee}} and {{booking_link}} exactly as written. For URGENT, say the office is calling them now. For NOT_OURS, say politely that it isn't a job the company does.

## 1. Needs a visit

Hi {{first_name}}, thanks for the details. We don't price a repair without seeing it, so a technician comes out for a diagnostic visit, which has a set fee of {{diagnostic_fee}}. Pick a time that suits you here: {{booking_link}}
Northfield Heating & Plumbing

## 2. Urgent

Hi {{first_name}}, thanks for letting us know. We've seen your request and someone from the office is calling you now.
Northfield Heating & Plumbing

## 3. Not a job we do

Hi {{first_name}}, thanks for asking. We don't do this kind of job, so we're not the right company for this one, but we'd be glad to help with heating, cooling or plumbing.
Northfield Heating & Plumbing

## Example, made up

Hi Sam, thanks for the details about your furnace. We don't price a repair without seeing it, so a technician comes out for a diagnostic visit, which has a set fee of [the owner's set fee]. Pick a time that suits you here: [booking link]

## Before and after (the wording the owner fixes)

- Before: "That sounds like a bad igniter, usually a quick, cheap fix." (a guess at the fault and a price hint)
- After: "We don't price a repair without seeing it, so a technician comes out for a diagnostic visit." (no guess, no price)
```

### workflow-outline.md
```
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
```

### safety-checklist.md
```
# Safety checklist: before you touch any real request (2026-12-20)

From "How to Make Money with AI Automation: HVAC and Plumbing Companies and Price Shoppers (Part 11)".
For you, the outside helper. This isn't legal advice; the owner and their lawyer decide.

- [ ] I build and test with made-up requests only (sample-requests.md).
- [ ] The real form, n8n and booking page run on the company's own accounts; customers' details never move to my tools, and I keep no copy.
- [ ] I work through an account the owner creates, with only the access the job needs, and the owner removes it when we stop.
- [ ] Only the kind of job and the description go to the AI step, on the company's own paid account, with the owner's written OK. Never a name, phone number, e-mail, where the job is or a photo.
- [ ] The AI step never names a price, guesses the fault or gives repair or safety advice; the only price in a reply is the owner's set fee, put in by n8n.
- [ ] Nothing sends itself: the office checks every word and sends each reply; urgent requests get a phone call.
- [ ] Photos stay in the company's own OpnForm; external file links are set to the shortest period that works.
- [ ] The form and the booking page each carry a privacy note the company's lawyer has checked.
- [ ] The OpnForm webhook goes to an HTTPS address, has a secret, and n8n checks the signature before using the data.
- [ ] No texts unless the company's lawyer has checked the texting rules: agreed, STOP, A2P 10DLC registration before any tool sends.
- [ ] No bought, rented or copied contact lists, ever.
- [ ] OpnForm's free core only (no Enterprise licence key); n8n is the company's own copy.
```
