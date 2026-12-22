# Workflow outline: the cancelled-appointment waitlist (2026-12-20)

From "How to Make Money with AI Automation: Dental Offices and Empty Appointment Slots (Part 9)".
Two parts: A is the real build, inside the office's own software; B is the demo you show the office, in your own test folder on made-up patients. This isn't legal advice; the office and its lawyer decide.

## A. The real build (inside the office's own scheduling software)

1. **Which software.** Ask which scheduling software the office uses, then check its help pages for a waitlist (some call it a quick-fill or ASAP list) and for texting. Don't promise a feature until you've seen it in their help pages.
2. **Who clicks.** A staff member signs in and does every click while you guide them, in person or on a shared screen. You never hold the password, and the real schedule and patient list stay out of your view (staff open only the settings and the made-up test patient). If your work would ever mean seeing real patients, the office signs a business associate agreement with you first (45 CFR 164.502(e)).
3. **The waitlist.** Patients join it only by asking for an earlier time, and agree to texts at that moment. Staff note the visit length and the times they want.
4. **The trigger.** Staff mark a cancellation in the software.
5. **The offer.** The first patient waiting who fits (texts ok, the visit length fits, the wanted times match, joined earliest) gets text 1 from text-wording.md. If no YES comes in the time the office sets, the next patient gets it. One patient at a time.
6. **Booking.** On a YES, staff book the slot themselves, then text 3 goes out. A later YES gets text 2.
7. **Texting rules.** Every offer says "Reply STOP to opt out"; every STOP is honoured at once with text 4 and nothing after it. The office's texting number is registered for A2P 10DLC before the first real text. The office's lawyer looks over the plan, including whether patients' earlier agreement to reminders covers these offers.
8. **No texting in the software?** The office picks a texting service that signs a business associate agreement with the office. Never one on your account, and never your own automation.
9. **The AI step (once, at build time).** Claude drafts text-wording.md from made-up names; the office manager approves every word. No real patient ever goes to Claude or any AI tool.
10. **Test.** One made-up test patient (made-up name, a staff member's own phone), a made-up cancellation, and every text checked on that phone. Then the office switches it on for real.
11. **Off switch.** Staff turn the waitlist texts off in the software's settings; write where in the hand-over document.

Monthly (the retainer): wording updates, a check that every STOP is honoured, fixes when the software changes, always beside a staff member.

## B. The demo (your own test folder, made-up patients only)

1. **Baserow (free core, MIT).** One table, waitlist, with the columns of waitlist.csv; import the made-up file. Docker port on 127.0.0.1 only. Don't switch on its AI assistant or connect it to any AI tool.
2. **n8n (fair-code, Sustainable Use License).** Docker port on 127.0.0.1 only. A Manual Trigger, then a Set step holding the made-up cancellation (date, time, length).
3. **Find who fits.** Baserow node, Get many rows; then a Filter (texts_ok is yes, visit_length equals the opening's length, wants matches, status is waiting); then a Sort by joined; then a Limit of 1.
4. **Draft, never send.** A Set step fills in text 1 from text-wording.md and shows it on screen. No texting service is connected.
5. **One at a time.** A Wait step (Resume: After Time Interval). Set Wait Amount and Wait Unit yourself: the docs say the default is 5 seconds. Then check the patient's status in Baserow (in the demo you type YES into a reply column by hand); if not YES, mark them skipped for this opening and repeat from step 3.
6. **Booked.** On YES, Baserow node, Update a row: status booked; show text 3 on screen.
7. **Clean up.** Stop and remove the containers and volumes, and delete the test folder.
