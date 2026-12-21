# Full code: How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)



### text-wording.md
```
# Text wording for the missed-call text back (2026-12-20)

From "How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the clinic (Maple Lane Vet), the numbers (555-0100 to 555-0199 are set aside for examples) and the hours. The clinic writes its own wording and its lawyer checks it. This isn't legal advice.

## 1. What the caller hears when nobody picks up (the clinic's own message)

Recorded by a staff member in their own voice, never a synthetic voice:

"You've reached Maple Lane Vet. Sorry we couldn't pick up. If you'd like a text from us, press 1 now. If your pet needs urgent help, hang up and call our emergency line, 555-0142."

Only callers who press 1 get the text. Whether a missed call alone counts as agreeing to a text isn't settled, so the press of 1 is the caller asking for it.

## 2. The one text (sent once, to the number that pressed 1)

Maple Lane Vet: Sorry we couldn't pick up. Reply here with your question or a good time to call you back. Urgent? Call our emergency line: 555-0142. Reply STOP to opt out.

Rules: the same wording every time; no offers, deals, coupons or links; one text per call, never a follow-up; never to a number on the opt-out list.

## 3. The one opt-out confirmation (sent once, after STOP or any plain request to stop)

Maple Lane Vet: You won't get more texts from us. For help, call 555-0110.

Twilio already answers the standard words (STOP, UNSUBSCRIBE, END, QUIT, STOPALL, REVOKE, OPTOUT, CANCEL) on long code numbers by default and stops further texts to that number; set this wording as its reply in Twilio's Advanced Opt-Out settings so only one confirmation goes out. For a plain request it doesn't catch ("please stop texting me"), staff add the number to the opt-out list and send this once. Nothing is sent after it.

## 4. What staff see when a reply has an urgent word (never sent to the owner by the automation)

URGENT, reply from 555-0117 at 10:24: "my dog is bleeding from the paw". Call back now. The automation has not answered.
```

### sample-calls.md
```
# Made-up calls and replies for testing (2026-12-20)

From "How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)".
Everything here is made up. Use only these in a test; never a real caller, number, pet or message.

## Calls (what Twilio's Dial and Gather steps report, as fields)

call_id,from,dial_call_status,pressed,expected
C-001,555-0117,no-answer,1,send the one text
C-002,555-0163,busy,1,send the one text
C-003,555-0128,completed,,nothing (the front desk answered)
C-004,555-0171,no-answer,,nothing (the caller didn't press 1)
C-005,555-0190,no-answer,1,nothing (555-0190 is on the opt-out list)
C-006,555-0117,no-answer,1,nothing (already texted today for an earlier call)

## Opt-out list

number,opted_out_at
555-0190,2026-12-02 16:05

## Replies (what lands in the Chatwoot texting inbox)

reply_id,from,text,expected
R-001,555-0117,Do you see cats on Saturdays?,draft from the list as a private note
R-002,555-0163,Can I bring my dog's old vaccine papers to the first visit?,draft from the list as a private note
R-003,555-0117,my dog is bleeding from the paw,urgent: straight to staff; no AI step
R-004,555-0163,How much is a dental cleaning for a large dog?,"if the list has no price, the note says a team member will reply"
R-005,555-0128,STOP,Twilio sends its one confirmation and blocks further texts; n8n only logs the number on the opt-out list; nothing after
R-006,555-0171,She ate some chocolate an hour ago,urgent (poison): straight to staff; no AI step
```

### clinic-questions.md
```
# Maple Lane Vet: common questions and answers (made up, 2026-12-20)

From "How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)".
Load this into the AnythingLLM workspace as its only document. Every answer is made up; a real clinic writes its own and updates it when prices or hours change. Write each question the way owners ask it, not in clinic words.

## What are your hours?
Monday to Friday 8 to 6, Saturday 9 to 1. Closed Sunday. Urgent help outside these hours: our emergency line, 555-0142.

## Do you see cats on Saturdays?
Yes, Saturdays 9 to 1, cats and dogs.

## What should I bring to a first visit?
Old vaccine papers, a list of any medicines your pet takes, and your pet on a lead or in a carrier.

## Can I bring my dog's old vaccine papers to the first visit?
Yes, please bring them, or ask your old clinic to send them to us before the visit.

## How much is a yearly checkup?
A yearly checkup is $65 (made up). Vaccines are priced separately; the team will tell you before anything is done.

## Do you take new patients?
Yes, cats and dogs. Reply with a good time and the team will call you to book.

## Where do I park?
Free parking behind the building on Elm Street (made up).

## Can I get a repeat prescription?
The team handles every prescription. Reply with your pet's name and the medicine, and a team member will call you back.

## Is my pet's problem urgent?
We can't tell by text. If you're worried, call our emergency line now: 555-0142.
```

### answer-settings.md
```
# Answer settings: urgent words and the AnythingLLM workspace (2026-12-20)

From "How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)".
Test with made-up replies only (sample-calls.md). The clinic's vets own and check the urgent-word list; it is a safety net, not medical triage. Only the reply's text goes on, never the owner's name or number, and only after the clinic's written OK for real messages.

## 1. Urgent words (checked in n8n, before any AI step)

If a reply contains any of these (any case), it goes straight to staff as an urgent alert and never reaches the AI step:

bleeding, blood, seizure, fit, collapse, collapsed, can't breathe, cant breathe, breathing, choking, poison, poisoned, ate chocolate, chocolate, antifreeze, rat bait, hit by a car, not moving, unconscious, swollen belly, can't pee, cant pee, giving birth, emergency, urgent, dying

Also urgent: any reply the AI step marks as "for staff", and any reply sent outside opening hours that isn't a question from the list.

## 2. AnythingLLM workspace settings

- Chat mode: Query (answers only from the uploaded documents and says when it can't find relevant information).
- Document: clinic-questions.md only.
- Model: Claude Haiku (a small, fast Claude version) through the clinic's own Anthropic account, added in AnythingLLM's language model settings. The clinic writes down that it agrees before any real message goes in.
- Telemetry: off (AnythingLLM's Privacy setting, or DISABLE_TELEMETRY set to true).
- API key: made only for this n8n workflow; kept in n8n's credentials, never in a note or a message.

## 3. System prompt for the workspace

You draft short text replies for the front desk of a small vet clinic. A team member reads every draft, changes it if needed and sends it; you never send anything.
Answer only from the clinic's document. Use its words for hours, prices and what to bring. If the document doesn't answer the question, write exactly: "A team member will reply soon." and nothing else.
Never give medical advice, never say whether something is urgent or serious, never suggest a medicine, a dose or home care, and never guess a price, a time or an opening. If the message is about symptoms, an injury, eating something, medicine or a pet's health, write exactly: "For staff: health question. If it's urgent, call 555-0142." and nothing else.
Never ask for or repeat a name, a phone number, an address or payment details.
Keep each draft under 300 characters, plain and friendly, with no offers or deals.
```

### texting-checklist.md
```
# Texting checklist for a missed-call text back (2026-12-20)

From "How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)".
For the clinic and its lawyer to go through before the first real text. This isn't legal advice; rules differ by state and change.

1. **Registration first.** The texting number is registered for A2P 10DLC (brand and campaign) in the clinic's own Twilio account before any real text. Twilio: "Anyone sending SMS/MMS messages over a 10DLC number from an application to the US must register for A2P 10DLC." Start it at the very beginning of the pilot.
2. **Asked for.** Only callers who press 1 get a text. Whether a missed call alone counts as agreeing to a text isn't settled: the clinic's lawyer decides the wording and whether this is enough.
3. **One text, informational.** The same wording every time: who's writing, an offer to call back, the emergency line, "Reply STOP to opt out". No offers, coupons or links (a call-to-action can make a text promotional, which needs written agreement).
4. **Stop means stop.** STOP and plain requests (stop, quit, end, revoke, opt out, cancel, unsubscribe, "please stop texting me") are honoured at once: one confirmation, then nothing. Twilio handles the standard words on long code numbers by default (set its confirmation wording in Advanced Opt-Out so there's only one); staff handle plain requests it doesn't catch. The F.C.C.'s opt-out rule change took effect November 25, 2026; the clinic's lawyer checks the clinic's opt-out wording against it.
5. **A log.** Keep every press of 1, every text sent and every opt-out, with the date and time, in the clinic's own account.
6. **Quiet hours.** Only the one reply to a call, right after the call; nothing else is sent outside opening hours.
7. **Private by default.** The owner's name and number never go to the AI step; pet files stay in the clinic's own practice software; only the reply's text goes on, after the clinic's written OK.
8. **People decide.** Urgent words go straight to staff. Every drafted answer is a private note a person checks and sends.
9. **Off switch.** Who turns it off, and how: deactivate the n8n workflows and point the Twilio number's calls straight to the front desk. Write this in the hand-over document.
```

### workflow-outline.md
```
# Workflow outline: missed-call text back and shared reply inbox (2026-12-20)

From "How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)".
Test with made-up calls only (sample-calls.md). Every account is the clinic's own: Twilio, Chatwoot, AnythingLLM, n8n and the Anthropic account. This isn't legal advice.

0. **Before anything.** Check the clinic's phone setup can pass calls through a Twilio number (moving the number to Twilio, or forwarding unanswered calls to it). Start A2P 10DLC registration. Get the clinic's written OK and its lawyer's view on the wording (texting-checklist.md).
1. **The call (Twilio, Dial).** The Twilio number's call instructions ring the front desk for about 20 seconds with Twilio's Dial step, with an action address pointing at an n8n Webhook node. Twilio's request to it includes DialCallStatus.
2. **No answer (n8n Webhook, then Twilio, Gather).** If DialCallStatus is no-answer or busy, n8n answers Twilio with a Gather step (one digit) that plays the clinic's own message (text-wording.md, part 1). Otherwise it does nothing more. On completed, the front desk took the call.
3. **Pressed 1 (n8n Webhook).** Gather's request brings the digit pressed and the caller's number. If the digit is 1, the number isn't on the opt-out list and it hasn't had a text today, n8n's Twilio node sends the one text (text-wording.md, part 2) and logs it. Then the call ends.
4. **Replies (Chatwoot).** The texting inbox (Settings → Inboxes → Add Inbox → SMS, provider Twilio) shows each reply as a conversation for the front desk. Free core only; Chatwoot's paid extras and its voice calling aren't used.
5. **The first text in the inbox.** The one text goes out through n8n's Twilio node, so it doesn't show in Chatwoot by itself; n8n can add it to the conversation as a private note when the reply arrives, so staff see what was sent.
6. **Stop, then the urgent check (n8n, Chatwoot webhook).** A Chatwoot webhook for message_created sends each new incoming reply to n8n. STOP and the other standard words: Twilio has already sent its one confirmation (text-wording.md, part 3) and blocks further texts; n8n only logs the number on the opt-out list. A plain request to stop goes to staff, who add the number and send the confirmation once. Then n8n checks the reply against the urgent words (answer-settings.md, part 1). A match: an urgent alert to staff (the front desk's own channel, and a label on the conversation in Chatwoot); no AI step.
7. **Draft (AnythingLLM).** Anything else: n8n sends only the reply's text, with no name or number, to the AnythingLLM workspace (query mode, clinic-questions.md, Claude Haiku on the clinic's own account) through its developer API, whose endpoints are listed at /api/docs on the clinic's own copy.
8. **Private note (Chatwoot API).** n8n posts the draft back to the same conversation as a private note (private set to true), which only staff see. A person checks it, changes it if needed and sends it. Nothing the AI writes is sent by itself.
9. **Off switch.** Deactivate the n8n workflows and point the Twilio number's calls straight to the front desk. Write this in the hand-over document.

Monthly (the retainer): keep the opt-out list and the log, check a sample of drafts against the clinic's list, update clinic-questions.md when prices or hours change, review the urgent words with the clinic's vets, and fix the steps when the phone setup, Twilio, Chatwoot, AnythingLLM or n8n changes.
```
