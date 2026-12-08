# Reviewing an A.I.-assisted bank reconciliation (checked 2026-12-08)

To keep a copy: paste this into Notepad and save it as reconciliation-review-steps.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

A reconciliation means checking each line on your bank statement against an entry in your books, so nothing is missing or counted twice. Auto-matching does the first pass; these steps are the review. Not financial or tax advice: a qualified accountant signs it off.

## Every week
- [ ] Open the list of lines the app reconciled by itself, not only the ones it left. Xero says JAX reconciles by itself only "if there's high confidence in the suggestion"; high confidence is not the same as checked.
- [ ] Pick a sample of auto-matched lines and open each one: same amount, a date within a few days, the right contact and account.
- [ ] Clear the lines left for you by hand, and write a note on any you can't explain.
- [ ] Spot-check documents from your receipt app: supplier, amount, date, tax.

## At month-end
- [ ] The bank balance in your books equals the statement's closing balance on the same date.
- [ ] Re-add the totals with a formula in a spreadsheet, for example =SUM(D2:D40) for the bank lines and the same for the ledger lines, and compare: =SUM(D2:D40)-SUM(H2:H40) should be 0, or every difference is explained by the unmatched lines below.
- [ ] No entry appears twice: in a helper column, =COUNTIFS(A:A,A2,D:D,D2) above 1 means the same date and amount appear more than once.
- [ ] Every unmatched line has a reason: timing, a missing entry, a bank fee, or an error.
- [ ] Auto-reconcile rules and bank accounts it is switched on for are still the ones you meant.
- [ ] A qualified accountant reviewed it before the month was signed off.

## Before you switch auto-reconcile on
- [ ] Your employer has approved the tool for real figures.
- [ ] You know which plan includes it (Xero's US pricing page, 2026-12-08: an add-on on Early, included on Growing and Established).
- [ ] You know which bank accounts it is switched on for (it is turned on per bank account).

Sources: https://www.xero.com/us/campaign/auto-bank-reconciliation/ , https://blog.xero.com/product-updates/automatic-bank-reconciliation-jax-beta/ , https://www.xero.com/us/pricing-plans/ , https://quickbooks.intuit.com/ai-accounting/ , https://dext.com/en
