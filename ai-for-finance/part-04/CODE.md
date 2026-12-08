# Full code: AI for Accountants: Top 10 AI Skills and Where to Get Them

The two lists for this video, written from each skill's own files and Anthropic's help pages (checked 2026-12-08). Written from the docs, not installed or run for this video.

### 1. top-10-finance-skills.md
```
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
```

### 2. add-a-skill-steps.md
```
# Adding a skill or a plugin: Claude app, Cowork, Claude Code (checked 2026-12-08)

To keep a copy: paste this into Notepad and save it as add-a-skill-steps.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Every step is from Anthropic's own pages, checked 2026-12-08. Menus can move; if yours differ, follow the help page.

## Claude app: turn skills on
Skills are on the Free, Pro, Max, Ultra, Team and Enterprise plans (help page).
1. Settings, then Capabilities: turn on Code execution and file creation (in the newer Settings layout: Create and edit files).
2. Team or Enterprise: an owner opens Organization settings, Plugins and skills, the Policy tab, and turns on code execution and file creation, and Skills.
https://support.claude.com/en/articles/12512180-using-skills-in-claude

## Claude app: see, switch and upload skills
1. Customize, then Skills (claude.ai/customize/skills). Each skill has an on and off switch.
2. To upload one: put the skill folder in a ZIP file, then Customize, Skills, the + button, + Create skill, Upload a skill, and choose the ZIP.
3. Anthropic: install skills only from trusted sources, and review a less-trusted skill, including its scripts, before enabling it.

## Claude app and Cowork: add a plugin
Plugins are on all plans (help page). A plugin is a bundle of skills (and sometimes commands or connectors).
1. Customize (left sidebar; open the Cowork tab first if you see one), then Plugins, then Discover. Pick the plugin and click Add.
2. To add a marketplace from GitHub: Customize, Plugins, Add, Add marketplace, Add from a repository, then type owner/repo, for example anthropics/knowledge-work-plugins.
3. The financial-services README gives a different path, Settings, Plugins, Add plugin; this list follows the help page.
4. Anthropic: "Only install plugins from sources you trust."
https://support.claude.com/en/articles/13837440-use-plugins-in-cowork

## Claude Code: add a marketplace, then install
Type these in your terminal (or the same lines with a slash, /plugin, inside a Claude Code session):
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install finance@knowledge-work-plugins
claude plugin marketplace add anthropics/financial-services
claude plugin install financial-analysis@claude-for-financial-services
Anthropic: "A plugin can run hooks and MCP servers, so read the pane before you install."
https://code.claude.com/docs/en/discover-plugins

## A community skill: before you add it
1. Open its GitHub folder and look at SKILL.md and every other file, especially scripts.
2. Check the licence and the last change date.
3. Try it on invented data first, never on a client's or your employer's books.
```
