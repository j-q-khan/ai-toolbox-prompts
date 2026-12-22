# Sample follow-up list for the morning-drafts demo (2026-12-20)

From "How to Make Money with AI Automation: Real Estate Agents and Missed Follow-Ups (Part 10)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the agent (Jordan), the business (Cedar Lane Homes), the people, the notes, the phone numbers (555-0100 to 555-0199 are set aside for examples), the places and the dates. Save the block below as follow-ups.csv in one test folder. A real agent's contacts are their business: they stay on the agent's own computer or accounts, never in your tools.

## follow-ups.csv (one line per person the agent promised to get back to; agreed says which channel they agreed to)

person_id,first_name,phone,note,due,channel,agreed,status
C01,Maya,555-0121,"2-bed near Cedar Park, after Friday",2027-03-09,email,yes,open
C02,Leo,555-0134,"might sell in spring, wants a rough valuation",2027-03-09,text,yes,open
C03,Priya,555-0146,"saw the open house on Birch Lane, wants similar",2027-03-11,email,yes,open
C04,Tom,555-0152,"said stop on 2027-03-02",2027-03-09,text,no,stopped
C05,Ana,555-0168,"first-time buyer, asked how offers work",2027-03-08,email,yes,open

## What the demo should give on the morning of Tuesday 2027-03-09

- Maya: draft (due today, open).
- Leo: draft (due today, open).
- Ana: draft (due yesterday, still open, so one day overdue).
- Priya: no draft yet (due Thursday 2027-03-11).
- Tom: never a draft (he said stop; status stopped).
- Nothing is sent: each draft shows on screen and goes on its task as a comment.
