# Claude build prompt: AI for Finance, Part 2 (facts checked 2026-12-08)

Paste this into Claude Code in a new, empty folder. It makes two invented files, a bank statement and a ledger, and a small Python checker that matches them and lists the lines a person should review. It writes four files in that folder and changes nothing else.

Goal: write a small reconciliation checker, reconcile.py, that matches an invented bank CSV file against an invented ledger CSV file and lists unmatched and duplicate lines for a person to review.
Inputs: none. You make the data yourself, and it must be invented: a made-up design studio called Larkspur Studio, one month (March), about 25 bank lines and about 25 ledger entries, amounts in dollars with two decimals.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If bank.csv, ledger.csv, reconcile.py or review.csv already exists, stop and tell me.
2. Write bank.csv with the columns Date, Description, Amount (money out as negative numbers).
3. Write ledger.csv with the columns Date, Account, Memo, Amount, using the same sign rule.
4. Make the two files mostly agree, but plant these on purpose, and list them in your reply: two bank lines with no ledger entry, one ledger entry with no bank line, one ledger entry entered twice, and one pair whose amounts differ by a few cents.
5. Write reconcile.py using only the Python standard library. It matches a bank line to a ledger entry when the amounts are equal and the dates are no more than three days apart, and uses each line only once. Then it marks what's left: a ledger entry with the same date, account, memo and amount as another one is a possible duplicate, and an unmatched bank line and an unmatched ledger entry no more than three days apart whose amounts differ by less than one dollar are an amount-differs pair.
6. It writes review.csv with the columns Status, Source, Date, Description or Memo, Amount, where Status is one of: bank line with no ledger entry, ledger entry with no bank line, possible duplicate, amount differs. It prints a short summary: lines matched, lines to review.
7. It never changes bank.csv or ledger.csv, and it stops with a plain message if a file or column is missing.
8. Run it once and show me the summary.
9. Open nothing on the internet, send nothing anywhere, and use no real company, person or account.
Safety: invented data only; standard library only, so nothing is installed; don't overwrite any file. Every line in review.csv is for a person to check; the checker decides nothing.
Output: bank.csv, ledger.csv, reconcile.py and review.csv in this folder, and a three-line note saying what you made and whether every planted problem showed up in review.csv. Mark the note "Draft for review by a qualified accountant."
