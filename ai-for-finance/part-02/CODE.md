# Full code: AI for Accounting: Bookkeeping, Reconciliations and Audit

The checklist and the review steps for this video, written from each maker's and the professional body's own pages (checked 2026-12-08). They were written from the docs, not run for this video.

### 1. bookkeeping-ai-checklist.md
```
# What the A.I. in bookkeeping apps does, and what you still check (facts checked 2026-12-08)

To keep a copy: paste this into Notepad and save it as bookkeeping-ai-checklist.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Use real figures only in a tool your employer has approved, and check your employer's rules first. None of this is financial or tax advice: every output is a draft a qualified accountant checks, and every total is re-added with a formula.

## QuickBooks Online (Intuit)
- What it automates: on Essentials, "Cleans up your books" "with Accounting AI"; Intuit says Accounting AI handles "routine work first, such as context gathering, suggested categorization and matching". Plus ("Everything in Essentials, and:") adds "Reconciles your books" and "Finds and fixes anomalies". Every plan lists "AI Chat for instant insights" (BETA, "Limited capacity").
- Plans and prices: Simple Start was $38, Essentials $85, Plus $140, Advanced $340 a month (US, regular price, when checked, on 2026-12-08). https://quickbooks.intuit.com/ai-accounting/
- Data, Intuit's own words: "We train our AI with Intuit's proprietary data – for example, our knowledge articles, help content, and customer data as described in our Global Privacy Statement." https://www.intuit.com/privacy/responsible-ai/governance/
- You check: every category and match it suggests, and every anomaly it flags, before the month is signed off.

## Xero: Auto Bank Reconciliation, powered by JAX
- What it automates: "Auto Bank Reconciliation, powered by JAX, categorizes and matches transactions as they arrive." "JAX only automatically reconciles a transaction if there's high confidence in the suggestion." Lower-confidence lines stay for you to reconcile by hand.
- Turning it on: "You'll need to turn automation on for each bank account you want JAX to help you reconcile" (Xero blog, November 20, 2025, when it launched in beta).
- Plans and prices: on Xero's US pricing page, Early was $27 a month with auto-reconcile an optional $5.00 a month add-on; Growing ($59) and Established ($97) include it (regular prices, when checked, on 2026-12-08). Xero's campaign page names plans three different ways; this list follows the pricing page. https://www.xero.com/us/pricing-plans/
- Data, Xero's own words: "We don't use customer data to train our Auto Bank Reconciliation models unless it is anonymised or we have permission to do so." https://www.xero.com/us/campaign/auto-bank-reconciliation/
- You check: "You can review every line in one place. See how it was made, make changes and keep the final say." Review what it reconciled, not only what it left.

## Dext
- What it automates: "Send receipts, invoices and statements by mobile, email, WhatsApp or desktop. Dext extracts the data at over 99% accuracy, categorises it and syncs it to your accounting software." (Dext's own claim.) https://dext.com/en
- Plan: the Business plan was $25.21 a month billed annually ($302.50 a year, excluding VAT), 250 documents a month, 5 users, when checked, on 2026-12-08.
- You check: the supplier, the amount, the date and the tax on a sample of documents every week, and every line it couldn't categorise.

## Audit work with an assistant
- Our own example, not a maker's feature or a professional body's standard: use invented or approved data only, ask for a list of unusual entries (round amounts, weekend postings, entries just under an approval limit) and treat the list as a draft for you to test.
- AICPA (the American Institute of CPAs), guidance released October 13, 2026: "Ultimately, the auditor remains responsible for the audit and the audit opinion." Engagement partners should understand the AI tools they use and ensure they're "approved by the firm". https://www.aicpa-cima.com/news/article/aicpa-releases-guidance-to-help-auditors-address-the-use-of-ai-in-financial-reporting-and-auditing

## Open-source apps and connectors (try with invented data first)
- GnuCash: "a personal and small business double entry accounting application." GPL. https://github.com/Gnucash/gnucash
- Bigcapital: "Simple, smart online accounting software for small and medium businesses." AGPL. https://github.com/bigcapitalhq/bigcapital
- ERPNext: "Open-Source ERP" (one system for accounts, stock, sales and more). GPL. https://github.com/frappe/erpnext
- QuickBooks Online MCP Server, made by Intuit: connects an AI assistant to "either a sandbox (for development) or your production QBO company". Start on the sandbox. Apache 2.0. https://github.com/intuit/quickbooks-online-mcp-server
- Xero MCP Server, made by Xero: "We recommend using a Demo Company to start with because it comes with some pre-loaded sample data." MIT. https://github.com/XeroAPI/xero-mcp-server
```

### 2. reconciliation-review-steps.md
```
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
```
