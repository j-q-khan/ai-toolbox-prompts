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
