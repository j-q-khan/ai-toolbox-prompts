# Top 10 AI skills for finance and accounting (checked 2026-12-08)

To keep a copy: paste this into Notepad and save it as top-10-finance-skills.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

A skill is a folder with a SKILL.md file of instructions that the assistant loads when a job matches. Use invented data until your employer has approved the tool for real figures, and check your employer's rules first. None of this is financial, tax or audit advice: every output is a draft a qualified accountant checks, and every total is re-added with a formula.
Anthropic's finance plugin README: "does not provide financial, tax, or audit advice. All outputs should be reviewed by qualified financial professionals".

## From Anthropic's finance plugin (anthropics/knowledge-work-plugins, Apache 2.0)
Where to get it: Claude app, Customize, Plugins (Discover, or Add marketplace: anthropics/knowledge-work-plugins). Claude Code: claude plugin marketplace add anthropics/knowledge-work-plugins, then claude plugin install finance@knowledge-work-plugins
1. reconciliation: "Reconcile accounts by comparing GL balances to subledgers, bank statements, or third-party data."
2. journal-entry-prep: "Prepare journal entries with proper debits, credits, and supporting documentation for month-end close."
3. financial-statements: "Generate financial statements (income statement, balance sheet, cash flow) with period-over-period comparison and variance analysis."
4. variance-analysis: "Decompose financial variances into drivers with narrative explanations and waterfall analysis."
5. audit-support: "Support SOX 404 compliance with control testing methodology, sample selection, and documentation standards." (SOX: US rules on a public company's financial controls.)
https://github.com/anthropics/knowledge-work-plugins/tree/main/finance

## From Claude for Financial Services (anthropics/financial-services, Apache 2.0)
Where to get it: Claude app, Customize, Plugins, Add marketplace: anthropics/financial-services (its README says Settings, Plugins, Add plugin in Cowork). Claude Code: claude plugin marketplace add anthropics/financial-services, then claude plugin install financial-analysis@claude-for-financial-services (the README's "install first"); accrual-schedule is in the fund-admin plugin of the same marketplace: claude plugin install fund-admin@claude-for-financial-services (plugin name from the repo's marketplace.json).
README: "Nothing in this repository constitutes investment, legal, tax, or accounting advice."
6. accrual-schedule (fund-admin): "Build the period-end accrual schedule — for each accrual, compute the entry, cite the support, and draft the JE. Use during month-end close; the JE is a draft for controller approval, not a posting."
7. audit-xls (financial-analysis): "Audit a spreadsheet for formula accuracy, errors, and common mistakes."
8. clean-data-xls (financial-analysis): "Clean up messy spreadsheet data — trim whitespace, fix inconsistent casing, convert numbers-stored-as-text, standardize dates, remove duplicates, and flag mixed-type columns."
https://github.com/anthropics/financial-services

## From Anthropic's skills repo (anthropics/skills; licence per skill, see its LICENSE.txt)
Where to get it: the README says "These example skills are all already available to paid plans in Claude.ai." Check Customize, Skills first. Claude Code: /plugin marketplace add anthropics/skills, then /plugin install document-skills@anthropic-agent-skills
9. xlsx: "Use this skill any time a spreadsheet file is the primary input or output."
The README: "provided for demonstration and educational purposes only".
https://github.com/anthropics/skills

## Community (not Anthropic's): open its files before you add it
10. bank-reconciliation (Receiptor-AI/bookkeeping-skills, by Receiptor AI, a company with its own product; MIT; last change 2026-11-18 when checked): "Match book entries against bank or credit card statements to find discrepancies, missing transactions, and duplicates." The repo says: "The goal is controlled bookkeeping support, not autonomous tax filing or unsupervised accounting-system mutation." Its baseline is US rules; it should ask before applying tax-specific rules.
Before adding it: open SKILL.md and every other file in the folder, especially any scripts, on GitHub.
https://github.com/Receiptor-AI/bookkeeping-skills

## What a professional body says
ICAEW, Generative AI Guide, ethics: "Generative AI tools do not make up for a lack of professional knowledge and skill; they are not fully qualified accountants." https://www.icaew.com/technical/technology/artificial-intelligence/generative-ai-guide/ethics
