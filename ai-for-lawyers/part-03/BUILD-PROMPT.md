# Claude build prompt: AI for Lawyers, Part 3 (facts checked 2026-12-12)

Paste this into Claude Code in a new, empty folder. It writes a small deadline-reminder script in Python that takes an invented court date and the day counts you type in, works out each date, and writes calendar (.ics) reminders, each labelled "check against your court's rules". It sends nothing anywhere and writes three files in that folder.

Goal: make deadline_reminders.py, a small command-line tool that takes a start date and a list of day counts I type in (for example "answer due, 21 days"), works out each due date, and writes one calendar file with a reminder for each, so a person can check every date against the court's rules before relying on it.
Inputs: typed at the prompt, never read from other files: a start date (YYYY-MM-DD), then one line per deadline with a short name and a number of calendar days, then a blank line to finish. Use invented dates and names only.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If deadline_reminders.py, example-reminders.ics or README.txt already exists, stop and tell me.
2. Write deadline_reminders.py using only Python's standard library (no installs). It counts plain calendar days from the start date. If a due date lands on a Saturday or Sunday, it shows that on screen with a warning, and it does not move the date itself, because weekend, holiday and service rules differ by court.
3. For each deadline, print the name, the due date and the weekday, followed by "check against your court's rules".
4. Write one .ics file named after the start date. Give each deadline an all-day event whose title starts "CHECK AGAINST YOUR COURT'S RULES:" and then the name, with two reminders, three days and one day before. Use a unique ID for each event and proper .ics line endings.
5. Never overwrite a file: if the .ics name is taken, add a number to the name.
6. Write example-reminders.ics by running the logic once on an invented start date of 2027-03-01 with two invented deadlines, "invented answer due, 21 days" and "invented reply due, 35 days".
7. Write README.txt: what the tool does, how to run it, how to import the .ics file into Outlook or Google Calendar, that it counts calendar days only and doesn't know any court's holidays or rules, and that it is not legal advice.
8. Send nothing anywhere: no network calls, no email, no calendar account. Use no real client, person, matter or court date.
Safety: invented dates only until your firm approves it; a person checks every date against the court's rules; don't install anything; don't overwrite any file.
Output: deadline_reminders.py, example-reminders.ics and README.txt in this folder, and a three-line note saying what you made and how to run it.
