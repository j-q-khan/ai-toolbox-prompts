# Reminder wording (template, 2026-12-20)

From "How to Make Money with AI Automation: Accounting Firms and Missing Tax Documents (Part 8)".
Drafted with Claude from made-up names only, for the firm's accountant to approve word for word before any real use. n8n fills in the parts in double curly brackets on the firm's own computer. Never ask a client to send tax forms by e-mail, and never put an amount, an account number or a tax ID number in a reminder.

## Subject lines

- Level 1: {{firm_name}}: a quick note about your tax forms
- Level 2: {{firm_name}}: still waiting on {{missing_count}} form(s)
- Level 3: {{firm_name}}: last reminder before we call

## Level 1 (friendly)

Hi {{first_name}},

We're getting your tax return ready, and we're still waiting on:
{{missing_forms}}

You can add them here, securely: {{upload_link}}
Please don't send tax forms by e-mail.

If a form hasn't come yet or you think it doesn't apply to you this year, reply and let us know.

{{staff_name}}, {{firm_name}}, {{firm_phone}}

## Level 2 (second reminder)

Hi {{first_name}},

A second reminder: we still need
{{missing_forms}}

Your return can't be finished until they're in. Add them here: {{upload_link}}
If you're stuck finding one, reply and we'll help.

{{staff_name}}, {{firm_name}}, {{firm_phone}}

## Level 3 (last before a phone call)

Hi {{first_name}},

We still don't have
{{missing_forms}}

We'll give you a call this week to sort it out together. If it's easier, add them here before then: {{upload_link}}

{{staff_name}}, {{firm_name}}, {{firm_phone}}

## One plain line per form (for the accountant to check; not tax advice)

- W-2: your yearly pay summary from each employer you worked for.
- 1099-INT: a form from your bank showing interest you earned.
- 1099-NEC: a form from each business that paid you for freelance work.
- 1098: a form from your mortgage lender showing the interest you paid.

Each missing form is listed as: {{form}}: {{plain_line}} (from {{comes_from}}).
