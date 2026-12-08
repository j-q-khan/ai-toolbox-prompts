# Claude build prompt: AI for Finance, Part 3 (facts checked 2026-12-08)

Paste this into Claude Code in a new, empty folder. It writes one invented month of transactions as a Beancount plain-text ledger in a test folder, checks it with Beancount's own check command if Beancount is already installed, and sends nothing anywhere.

Goal: write an invented month of transactions as a Beancount plain-text ledger, bakery.beancount, in a test folder, and check it with bean-check, the check command from Beancount's own docs.
Inputs: none. You make the data yourself, and it must be invented: a made-up bakery called Fernhill Bakery, one month (November 2026), amounts in US dollars with two decimals.
Steps, in order:
1. Make a subfolder called ledger-test. If ledger-test/bakery.beancount already exists, stop and tell me.
2. Open these accounts on 2026-11-01: Assets:Bank:Checking, Income:Sales, Expenses:Supplies, Expenses:Rent, Expenses:Wages, Expenses:Utilities, Equity:Opening-Balances.
3. Give Assets:Bank:Checking an opening balance of 5000.00 USD from Equity:Opening-Balances.
4. Add about 20 balanced transactions across the month: daily sales, flour and butter from a supplier, rent, wages and an electricity bill. Every transaction must balance to nothing. Add a comment line above each week.
5. Add a balance assertion for Assets:Bank:Checking on 2026-12-01 that matches the running total you worked out, and show me that sum in your reply.
6. If the bean-check command is already installed, run bean-check ledger-test/bakery.beancount and show me what it prints (no output means no errors). If it isn't installed, don't install anything: tell me the command to run myself.
7. Write ledger-test/README.txt in plain words: what the file is, that every figure is invented, and how to check it.
8. Open nothing on the internet, send nothing anywhere, and use no real company, person or account.
Safety: invented data only; install nothing; don't overwrite any file; touch nothing outside ledger-test. This ledger is a practice file, not anyone's books.
Output: ledger-test/bakery.beancount and ledger-test/README.txt, and a three-line note saying what you made and what bean-check printed. Mark the note "Draft for review by a qualified accountant."
