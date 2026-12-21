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
