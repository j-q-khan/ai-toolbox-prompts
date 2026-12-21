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
