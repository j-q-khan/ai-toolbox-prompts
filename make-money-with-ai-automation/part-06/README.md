# How to Make Money with AI, Automate a Business Part 6: How to Make Money with AI Automation: Restaurants and Delivery App Fees (Part 6)

Files for the video (checked 2026-12-20):

- `sample-csv-files.md`: four made-up CSV files to try it with: two delivery apps' payout files with different column names (App A, App B), the till's sales file and the owner's dish-cost list (food and box per dish), with one order-number typo, one vague fee line, and dishes that lose money (the family tray and the spring rolls on both apps, once fees, food and box come out). Plus the csvkit commands to check a file before trusting it.
- `take-home.sql`: the DuckDB query. It matches each payout to its till sale by app and order number, checks each payout against its subtotal and fees, and works out per app what's kept from every $100 of sales, then the dishes and order sizes that lose money. Every sum is here, never in the AI step.
- `matching-prompt.md`: the prompt for the AI step. It gets only fee names, amounts, the app's own fee notes and order numbers (never customer names), explains each fee line from the app's notes, flags what the notes don't explain, and suggests matches for typos for the owner to confirm. It never guesses and never works out amounts.
- `report-template.md`: the one-page true take-home report, for Evidence or as a plain page, with the checks and a draft offer for regulars that never uses any app's customer details.
- `workflow-outline.md`: the monthly steps: n8n's reminder, csvkit and DuckDB on the restaurant's own computer, fee lines to Claude, the owner's checks, the report as a draft, the owner's approval of any change, the off switch and the monthly checks.
- `BUILD-PROMPT.md`: a copy-paste prompt for Claude that plans the whole thing for a made-up restaurant and saves `my-take-home-report-plan.md`. It signs in to nothing, contacts no one and installs nothing.
- `install-request.md`: a copy-paste request for Claude Code to try DuckDB, csvkit, Evidence or n8n in a test folder on made-up files, showing each command before it runs.
- `SOURCES.md`: every page used, with the date.

Nothing here is a promise of income, of clients or of savings. The report shows the fees; it doesn't lower them. The owner approves every price, menu or offer change, and this isn't legal advice. Nothing was installed, run or signed up for.

Not affiliated with DuckDB, csvkit, Evidence, n8n, Anthropic, Uber Eats, DoorDash, Grubhub, WOWT, Entrepreneur or Google.
