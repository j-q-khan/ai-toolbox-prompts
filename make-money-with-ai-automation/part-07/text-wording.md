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
