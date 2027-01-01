# Full code: AI Resume Checker: Compare Your Resume with the Job Description, Free

Two files from this video: the prompt and the example result. Paste your own advert and resume into the prompt. Written from the official pages, checked 2026-12-31; not run.

### resume-check-prompt.md
```
Compare my resume with the job advert below, and use only my resume and my answers.
Never add a skill, a date or a number.

Sort what the advert asks for into three groups.
- MATCHES: what it asks for that my resume shows. Quote my resume line beside each match.
- GAPS: what it asks for that my resume doesn't show.
- QUESTIONS: daily tasks in the advert where my resume isn't clear.
Don't give me a score, and don't rewrite my resume yet.

Then ask me about each gap and each question, one at a time.
If I say no, leave it as a gap and don't hint that I have it.
If I say yes, ask what I did, when and in which job, and suggest one line that says only that.
At the end, list anything I should check.

JOB ADVERT:
[paste the whole advert here]

MY RESUME:
[paste it here, without your street address, phone number or email]
```

### example-check.txt
```
MATCHES
- Stock control experience: "Ran the stockroom count"
- Confidence with spreadsheets: "Built the weekly staff schedule in a spreadsheet"
- Experience of supplier contact: "Emailed two suppliers when deliveries came up short"
- Handle returned goods (a daily task): "Handled returned goods"

GAPS
- Warehouse management software experience: not on the resume

QUESTIONS
- "Count stock every week and fix differences in our records": how often did you run the stockroom count?
- "Keep the stock list up to date in a spreadsheet": your spreadsheet was the staff schedule. Have you kept a stock list too?
- "Contact suppliers about late, short or damaged deliveries": you emailed two about short ones. Have you dealt with late or damaged ones too?
- "Show new team members how the stockroom works": what did you train new team members to do?
```
