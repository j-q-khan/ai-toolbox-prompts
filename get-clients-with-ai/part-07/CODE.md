# Full code: Cold Email with AI: Messages That Get a Reply



### cold-email-checklist.md
```
# One honest cold email: checklist (2026-12-19)

From "Cold Email with AI: Messages That Get a Reply" (How to Make Money with AI, Get Clients, Part 7).
Practise on a made-up sample first (Test Bakery, test@example.com). Nothing here is a promise of replies, clients or income.

## 1. Write
- [ ] Pick one business from your list, for a reason you found on their own website or public listing
- [ ] Paste the email request into Claude: one short email, an honest title, one small question
- [ ] Check every fact and change anything that doesn't sound like you
- [ ] Never pretend someone referred you, or that you've worked with them before

## 2. Your domain
- [ ] Send from email on a domain you own (for example Google Workspace Business Starter), not a free webmail account
- [ ] SPF set up: the guest list of who may send for your domain
- [ ] DKIM set up: the signature that proves nobody changed the email
- [ ] DMARC set up: what to do when a check fails, plus reports (start at a policy of "none")
- [ ] checkdmarc: test your SPF and DMARC settings and fix each warning

## 3. Test and send
- [ ] Mailpit: send the draft to a pretend inbox on your computer; check the phone view and the links
- [ ] Keep the cold email plain text; MJML only for a tidy signature
- [ ] Mailspring: a template with blanks; fill the blanks by hand for each business
- [ ] One email to one business; one polite follow-up a week later at most, then stop

## 4. Every email (US CAN-SPAM; it covers emails to businesses too)
- [ ] Honest title and sender
- [ ] Clear that it's an offer
- [ ] A real postal location (a street location or a registered post office box)
- [ ] A working opt-out, like "Reply 'no thanks' and I won't write again"
- [ ] Honour every opt-out within 10 business days, and never write to that business again
- [ ] Penalties: up to $53,088 per email that breaks the law

## 5. Never
- [ ] No bulk sending (Google Workspace's 2,000 a day per account is a ceiling, not a goal)
- [ ] Keep spam reports under Gmail's 0.3%
- [ ] No people's personal details copied from websites, and no bought lists of emails
- [ ] No tracking you don't need
- [ ] A client or platform says no to AI? Follow their rule
- [ ] After a week, check parsedmarc's summary: SPF and DKIM passing

## Five tools (checked 2026-12-19)
| Tool | What it does here | Licence, in plain words | Safety |
|---|---|---|---|
| checkdmarc https://github.com/domainaware/checkdmarc | checks your SPF and DMARC settings | Apache-2.0: client work fine | looks only at public information |
| parsedmarc https://github.com/domainaware/parsedmarc | turns DMARC reports into pass or fail | Apache-2.0: client work fine | reports show your sending servers: keep them private |
| Mailpit https://github.com/axllent/mailpit | a pretend inbox for testing drafts | MIT: client work fine | test-only; nothing leaves your machine |
| MJML https://github.com/mjmlio/mjml | a phone-friendly signature | MIT: client work fine | keep the cold email itself plain text |
| Mailspring https://github.com/Foundry376/Mailspring | send each email yourself, from templates | GPL-3.0: client work fine | paid Pro adds tracking: not needed; download only from getmailspring.com |

Install any of them in a test folder, with made-up data, using the install request in the description.
Rules differ by country and change; this isn't legal advice.
```
