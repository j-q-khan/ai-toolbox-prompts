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
