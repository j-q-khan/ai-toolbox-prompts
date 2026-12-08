# Full code: AI for Finance and Accountants: Top 10 Open-Source Repos

The list for this video, written from each project's own repo (checked 2026-12-08). Written from the docs, not installed or run for this video.

### 1. top-10-finance-repos.md
```
# Top 10 open-source repos for finance and accounting (checked 2026-12-08)

To keep a copy: paste this into Notepad and save it as top-10-finance-repos.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Try every one safely first: one fixed release, in Docker or a test folder, with invented data, and nothing connected to real books. Use real figures only in a tool your employer has approved, and check your employer's rules first. None of this is financial or tax advice: every output is a draft a qualified accountant checks, and every total is re-added with a formula.

Licences in plain words:
- GPL: free to use, even at work; if you hand modified copies to others, you must share your source code under the same licence.
- AGPL: the same as GPL, plus if you change it and let other people use it over a network, you must offer them your changed source.
- MIT and Apache 2.0: use, change and share freely; keep the copyright notice.

## Plain-text books
1. Beancount with Fava. Beancount: "A double-entry bookkeeping computer language that lets you define financial transaction records in a text file". Licence: GPL v2. Safe try: a test folder and an invented file; check it with bean-check. https://github.com/beancount/beancount
   Fava, its web view: "a web interface for the double-entry bookkeeping software Beancount" (reports and charts). Licence: MIT. Safe try: the online demo at https://fava.pythonanywhere.com before installing anything. https://github.com/beancount/fava
2. hledger: "lightweight, cross platform, multi-currency, double-entry accounting software", run by typing commands. Licence: GPL v3. Safe try: an invented journal file in a test folder; check it with hledger check. https://github.com/hledgerorg/hledger

## Full accounting apps
3. GnuCash: "a personal and small business double entry accounting application" for the desktop. Licence: GPL v2 or v3. Safe try: a new, invented book file, not your company's. https://github.com/Gnucash/gnucash
4. ERPNext: "Powerful, Intuitive and Open-Source ERP" (README): one system for accounts, stock, sales and more. Licence: GPL v3. Safe try: a test install in Docker with an invented company. https://github.com/frappe/erpnext
5. Bigcapital: "Simple, smart online accounting software for small and medium businesses", hosted on your own computer or server. Licence: AGPL v3. Safe try: its README's self-hosted Docker setup, with invented data. https://github.com/bigcapitalhq/bigcapital

## Budgets and personal money
6. Firefly III: "a (self-hosted) manager for your personal finances". Its README: "No AI, no cloud and privacy-friendly". Licence: AGPL v3. Safe try: Docker, invented accounts. https://github.com/firefly-iii/firefly-iii
7. Actual Budget: "a local-first personal finance tool". Licence: MIT. Safe try: a new budget file with invented accounts. https://github.com/actualbudget/actual
8. Sure: "a community fork of the now-abandoned Maybe Finance project", credit to Maybe Finance. It can run with an AI assistant or with none ("Sure - No AI"). Licence: AGPL v3. Safe try: the No AI option first, invented data. https://github.com/we-promise/sure

## Connecting AI to your accounting app (Intermediate)
MCP (Model Context Protocol) is a standard way for an AI assistant to connect to an app.
9. QuickBooks Online MCP Server, made by Intuit (the vendor's own repo): connects an app on the Intuit Developer Portal "to either a sandbox (for development) or your production QBO company". Licence: Apache 2.0. It had no tagged releases when checked (last change 2026-09-15), so note the date of the copy you try. Safe try: the sandbox only. https://github.com/intuit/quickbooks-online-mcp-server
10. Xero MCP Server, made by Xero (the vendor's own repo): "a bridge between the MCP protocol and Xero's API" for contacts, the chart of accounts and invoices. "We recommend using a Demo Company to start with because it comes with some pre-loaded sample data." Licence: MIT. Safe try: the Demo Company only. https://github.com/XeroAPI/xero-mcp-server

## What a professional body says
ACCA, "The agentic shift" (December 2026): "Human judgement makes it safe to use." https://www.accaglobal.com/pk/en/news/2026/December/human-judgement-must-lead-as-ai-agents-move-into-finance--says-a.html

For investing and trading repos (OpenBB, Qlib, FinRL), see our AI Trading series.
```
