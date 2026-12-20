# Full code: How to Make Money with AI Automation: Law Firms and New Client Enquiries (Part 4)



### intake-form-questions.md
```
# New client enquiry form: questions (2026-12-20)

From "How to Make Money with AI Automation: Law Firms and New Client Enquiries (Part 4)" (How to Make Money with AI, Automate a Business).
A template for a made-up firm. The firm approves every word before it is used. This isn't legal advice; check the firm's own state rules.

**Top line (shown first, before any question):**
This form is automated. It isn't a lawyer and can't give legal advice. Sending it doesn't make the firm your lawyer. Please give only the short facts below; a lawyer will look at your enquiry and someone from the firm will reply.

**Phone enquiries:** whoever answers types the caller's answers into this same form.

1. Your name, and the best phone number or email to reach you.
2. What kind of problem is it? (pick one: [practice area 1] / [practice area 2] / [practice area 3] / Something else)
3. The names of the other people or companies involved, if any. (The firm checks these before it can help.)
4. Is there a deadline or court date coming up? (No / Yes, on: ____ )
5. In a few lines, what happened? Please keep it short and leave out anything private you don't need to share yet.

**Thank-you page:** Thanks, we've got your enquiry. Someone from the firm will reply. If you have a deadline in the next few days, please also call the office.
```

### sorting-prompt.md
```
# Sorting prompt for the AI step (2026-12-20)

From "How to Make Money with AI Automation: Law Firms and New Client Enquiries (Part 4)".
Use only with made-up enquiries until the firm has approved, in writing, which AI tool may see real ones.

You sort new enquiries for a small law firm. You are not a lawyer and you never give legal advice.

The firm's practice areas (the kinds of cases it takes): {{practice_areas}}
Kinds of cases it does not take: {{not_taken}}

The enquiry:
{{enquiry}}

Return only this JSON, nothing else:
{
  "name": "",
  "contact": "",
  "matter_type": "one of the practice areas, or other",
  "other_side_names": [],
  "deadline_mentioned": "no, or the date as written",
  "fit": "yes | no | unsure",
  "reason": "one short line"
}

Rules:
- Never say whether the person has a case, what they should do, or what anything might cost.
- Copy names exactly as written; don't guess missing names.
- Answer "unsure" if the enquiry is unclear, fits more than one area, or mentions any deadline or court date.
- Don't write a reply to the person. A person at the firm does that.
```

### workflow-outline.md
```
# Workflow outline: sort new client enquiries (2026-12-20)

From "How to Make Money with AI Automation: Law Firms and New Client Enquiries (Part 4)".
Test with made-up enquiries only. Every account is the firm's own. This isn't legal advice.

1. **Form (Formbricks, or docassemble for longer interviews).** The questions in intake-form-questions.md. Phone enquiries are typed into the same form by whoever answers.
2. **Start (n8n Webhook trigger).** In Formbricks: Configuration → Integrations → Manage Webhooks → Add Webhook, event "Response Finished". Use n8n's own Webhook trigger, not the Formbricks community node (Formbricks' guide says version 1.0.2 fails to register). Formbricks needs an HTTPS address it can reach. Verify the webhook signature before any real data.
3. **Sort (AI step).** n8n sends the enquiry and the practice areas to Claude (a small model such as Claude Haiku) on the firm's own paid account, with sorting-prompt.md. Only the firm's written OK lets real enquiries go here.
4. **Spreadsheet line.** n8n appends one line to the firm's sheet: date, name, contact, matter_type, other_side_names, deadline_mentioned, fit, reason, and "status: waiting for the lawyer".
5. **Draft, never send.** n8n creates a draft email in the firm's inbox (for example Gmail's Draft → Create):
   - fit "yes": a short note with the firm's booking link;
   - fit "no": a polite note that the firm doesn't handle this kind of matter and that a lawyer referral service may help, with no view on the case;
   - fit "unsure", or any deadline: no draft; flag the line for the lawyer today.
6. **The lawyer.** Checks the other side's names for conflicts in the firm's own system, decides, and only then a person sends the draft (or changes it).
7. **Off switch.** Deactivate the n8n workflow and switch the form back to "email the office". Write this in the hand-over document.

Test: send one made-up form to n8n's Test URL first, then switch Formbricks to n8n's Production URL, send one more, and check exactly one run.
Monthly (the retainer): check a sample of the sorting against the lawyer's decisions, update the practice areas, and fix the steps when the form, email or spreadsheet software changes.
```
