# Sample waitlist for the cancelled-appointment demo (2026-12-20)

From "How to Make Money with AI Automation: Dental Offices and Empty Appointment Slots (Part 9)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the office (Bright Oak Dental), the patients, the phone numbers (555-0100 to 555-0199 are set aside for examples), the dates and the times. Save each block as its own file, with the file name shown, in one test folder. A real waitlist is protected health information under HIPAA (a name with an appointment time is enough): it stays in the office's own scheduling software, and the office fills it in, not you. This isn't legal advice.

## waitlist.csv (one line per patient who asked to be offered an earlier time; texts_ok is yes only if they agreed to texts when they joined)

patient_id,first_name,phone,visit_length,wants,texts_ok,joined,status
P01,Maya,555-0131,60,weekday mornings,yes,2027-02-02,waiting
P02,Leo,555-0147,30,any time,yes,2027-02-04,waiting
P03,Priya,555-0158,60,Tuesdays,yes,2027-02-09,waiting
P04,Tom,555-0162,60,any time,no,2027-01-28,waiting
P05,Ana,555-0174,60,weekday mornings,yes,2027-02-11,waiting

## cancellation.csv (staff mark one cancellation)

date,time,length
2027-03-09,10:30,60

## What the demo should give for this cancellation (Tuesday 2027-03-09, 10:30, 60)

- Tom: skipped (texts_ok is no; staff may phone him instead).
- Leo: skipped (his visit is 30, the opening is 60).
- Offered first: Maya (texts ok, 60 fits, Tuesday morning is a weekday morning, joined 2027-02-02).
- If Maya doesn't answer YES in time: Priya (Tuesdays; joined 2027-02-09).
- Then: Ana (joined 2027-02-11).
- When someone says YES: staff book the slot themselves, then send the confirmation; anyone who answers YES after that gets the "already taken" reply and stays on the list.
