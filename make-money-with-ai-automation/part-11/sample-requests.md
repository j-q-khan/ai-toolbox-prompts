# Sample requests for the price-shopper screening demo (2026-12-20)

From "How to Make Money with AI Automation: HVAC and Plumbing Companies and Price Shoppers (Part 11)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the company (Northfield Heating & Plumbing), the customers, the descriptions, the phone numbers (555-0100 to 555-0199 are set aside for examples), the e-mail addresses (example.com is set aside for examples) and the towns. There are no street addresses and no photos. Save the block below as requests.csv in one test folder. A real company's requests are its customers' details: they stay in the company's own accounts, never in your tools.

## requests.csv (one line per form sent in; only job and description ever go to the AI step)

request_id,first_name,phone,email,town,job,urgency,description,photo,fee_ok
R01,Sam,555-0121,sam@example.com,Northfield,heating,this week,"Furnace clicks but won't light. How much to fix it?",yes,yes
R02,Ana,555-0134,ana@example.com,Northfield,plumbing,urgent now,"Water coming through the kitchen ceiling",no,yes
R03,Leo,555-0146,leo@example.com,Eastbrook,other,no rush,"Can you fit solar panels on my roof?",no,yes
R04,Priya,555-0152,priya@example.com,Northfield,cooling,this week,"AC runs but blows warm air. What's your price?",yes,yes
R05,Tom,555-0168,tom@example.com,Eastbrook,water heater,no rush,"Water heater makes a banging noise when it heats up",no,yes

## What the demo should give

- Sam: needs a visit. Reply with the set fee and the booking link.
- Ana: urgent. The form showed the office number when she picked "urgent now"; the office calls her straight back, and the draft only says they're calling.
- Leo: not a job we do (solar panels). A polite reply, no booking link.
- Priya: needs a visit. Reply with the set fee and the booking link; no price for the repair.
- Tom: needs a visit. Reply with the set fee and the booking link.
- Nothing is sent: each draft shows on screen, and in the real build it goes to the office's inbox only.
