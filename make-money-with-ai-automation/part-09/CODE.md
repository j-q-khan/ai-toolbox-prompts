# Full code: How to Make Money with AI Automation: Dental Offices and Empty Appointment Slots (Part 9)



### sample-waitlist.md
```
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
```

### text-wording.md
```
# Text wording (template, 2026-12-20)

From "How to Make Money with AI Automation: Dental Offices and Empty Appointment Slots (Part 9)".
Drafted with Claude from made-up names only, for the office manager to approve word for word before any real use. The office's own scheduling or texting software fills in the parts in double curly brackets. Each text holds only a first name, the office name, the date and time and how to stop: never a treatment, a dentist's specialty or an insurance detail, because anyone might see a phone screen. No offers or deals in any text.

## 1. The offer (to one patient at a time)

Hi {{first_name}}, a spot opened up {{day}} {{date}} at {{time}} at {{office_name}}. Reply YES to take it. Reply STOP to opt out.

## 2. Already taken (to anyone who answers YES after the slot is booked)

Thanks, {{first_name}}, that time's just been taken. You're still on our list, and we'll text you when another spot opens. Reply STOP to opt out.

## 3. Confirmed (sent after staff have booked the slot themselves)

You're booked, {{first_name}}: {{day}} {{date}}, {{time}}, {{office_name}}. Questions? Call us at {{office_phone}}.

## 4. Opt-out confirmation (sent once, after STOP or any plain request to stop; nothing after it)

{{office_name}}: you won't get any more waitlist texts from us. Call {{office_phone}} if you'd like to rejoin.

## Example, made up

Hi Maya, a spot opened up Tue Mar 9 at 10:30 AM at Bright Oak Dental. Reply YES to take it. Reply STOP to opt out.
```

### workflow-outline.md
```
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
```

### safety-checklist.md
```
# Safety checklist: before you touch any real patient (2026-12-20)

From "How to Make Money with AI Automation: Dental Offices and Empty Appointment Slots (Part 9)".
For you, the outside helper. This isn't legal advice; the office and its lawyer decide.

Why: under HIPAA (45 CFR 160.103), a dental office that sends insurance claims electronically is a covered entity, and a patient's name with an appointment time is protected health information. Anyone outside the office's workforce whose account, tool or automation creates, receives, keeps or sends it for the office is a business associate, and so is every service under them; the office needs a written agreement with each before any real data (45 CFR 164.502(e)).

- [ ] I build and test with made-up patients only (sample-waitlist.md).
- [ ] The real waitlist lives only in the office's own scheduling software; the office fills it in.
- [ ] A staff member signs in and does the clicks; I never hold the password.
- [ ] The real schedule and patient list stay out of my view during setup and monthly work; if they would be on screen, the business associate agreement comes first.
- [ ] Nothing about a real patient ever sits on my computer, my accounts or my automation (n8n, Baserow or anything else).
- [ ] Any texting service that holds the texts signs a business associate agreement with the office, never with me as the go-between.
- [ ] No AI tool sees a real patient.
- [ ] Texts hold only a first name, the office name, the date and time and how to stop; patients agreed to them when they joined; the number is registered for A2P 10DLC; every STOP is honoured at once.
- [ ] A maker's "HIPAA compliant" label on a tool doesn't change who holds the list: if it's on my account, I'm the business associate.
- [ ] LibreBooking, or any second calendar or table: made-up patients only (LibreBooking 8.0.0 or later even then; its README warns that earlier versions let signed-out visitors collect users' names, e-mails and phone numbers).
- [ ] If my monthly work would ever mean seeing real patients: the office and I sign a business associate agreement first, I see only what the job needs, and the office removes my access when we stop.
```
