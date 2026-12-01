# Full code: AI Agent for Excel: From a Spreadsheet to a Data Analysis Report

The sample sales file, the report brief and the checklist from this video, written from Microsoft's and Anthropic's own pages (checked 2026-11-30). They're files to keep, not code to run.

### 1. pips-bakery-sales.csv
```
Date,Product,Channel,Units,Unit price
2026-11-02,Sourdough loaf,Shop,12,6.50
2026-11-02,Cinnamon bun,Shop,20,3.25
2026-11-03,Coffee,Shop,35,2.80
2026-11-03,Sourdough loaf,Online,8,6.50
2026-11-04,Birthday cake,Online,2,32.00
2026-11-04,Cinnamon bun,Shop,18,3.25
2026-11-04,Cinnamon bun,Shop,18,3.25
2026-11-05,Coffee,Shop,40,2.80
2026-11-06,Sour dough loaf,Shop,10,6.50
2026-11-09,Sourdough loaf,Shop,14,6.50
2026-11-09,Coffee,Shop,38,2.80
2026-11-10,Birthday cake,Online,3,32.00
2026-11-11,Cinnamon bun,Shop,22,3.25
2026-11-12,Coffee,Shop,,2.80
2026-11-13,Sourdough loaf,Online,9,6.50
2026-11-16,Coffee,Shop,41,2.80
2026-11-17,Cinnamon bun,Shop,25,3.25 USD
2026-11-18,Birthday cake,Online,1,32.00
2026-11-19,Sourdough loaf,Shop,15,6.50
2026-11-20,Coffee,Shop,44,2.80
2026-11-23,Sourdough loaf,Shop,13,6.50
2026-11-24,Birthday cake,Online,2,32.00
2026-11-25,Cinnamon bun,Shop,24,3.25
2026-11-26,Coffee,Shop,39,2.80
```

### 2. excel-report-brief.txt
```
You're helping Pip's Bakery, a made-up bakery. Use the Sales sheet.
1. Tidy it into a table, with a Total column: Units times Unit price.
Fix prices typed as text, and different spellings of one product.
Move exact repeats to a sheet called Changes. Don't delete them.
Leave blanks empty. List every fix and every blank on Changes.
2. Build a PivotTable: total sales by product and by week.
3. Add two charts linked to it: sales by product, sales by week.
4. Add a sheet called Report: 5 short findings in plain words,
each naming the cells it came from.
Show your plan first. Change nothing else.

# Pip's Bakery is made up: swap in your own business once the test works.
# Practise on a copy saved in OneDrive, so Version history can take you back.
# In Copilot, switch the mode button from Allow editing to Plan before you paste this.
# Paste only the first ten lines into Copilot, not these notes.
# The planted mistakes in pips-bakery-sales.csv: a repeated sale on 4 Nov, 3.25 USD on 17 Nov, Sour dough loaf on 6 Nov, blank Units on 12 Nov.
# After the tidy-up, the Total column should add up to 1,800.35 (22 sales; the blank line has no total).
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
```

### 3. excel-checklist.md
```
# Excel agent: checklist (facts checked 2026-11-30)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save. Save the sales file the same way, with a name ending in .csv.

## The words
- [ ] Agent: a helper, powered by AI, that works through the steps of a job on its own.
- [ ] Copilot in Excel: Microsoft's assistant built into Excel ("the mode that used to be called Agent Mode").
- [ ] Plan mode: Copilot shows a plan you review and confirm before it changes anything.
- [ ] PivotTable: Excel's tool for adding up a big table by category.
- [ ] Status bar: the strip along the bottom of the Excel window.
- [ ] Add-in: an extra app that runs inside Excel.

## 1. A practice sheet
- [ ] Save pips-bakery-sales.csv, open it in Excel, and save it as an Excel Workbook (.xlsx) in OneDrive.
- [ ] Why OneDrive: "Version history in Microsoft 365 only works for files stored in OneDrive or SharePoint in Microsoft 365."
- [ ] Calculation Options: "Copilot editing is only supported when Calculation Options are set to Automatic." Formulas tab, Calculation Options, Automatic.

## 2. A plan a business may use (Microsoft, as the pages showed it on 2026-11-30)
- [ ] Copilot in Excel needs one of: "A Microsoft 365 Personal or Family subscription with an AI credits plan." "A Microsoft 365 Premium subscription." "A commercial Microsoft Copilot subscription." "A Copilot Chat-eligible Microsoft 365 or Office 365 business or enterprise subscription."
- [ ] Microsoft's consumer supplement (Last updated January 2023), 2f: "The noncommercial use restriction in the Microsoft Services Agreement does not apply to Microsoft 365 subscription Services."
- [ ] "For most freelancers, solopreneurs, and side business owners … Microsoft 365 Premium is the recommended choice."
- [ ] Household plans: "AI benefits are for the subscription owner only." Staff with company accounts: a Copilot Chat-eligible business plan.
- [ ] Premium, regular price: $19.99 a month or $199.99 a year (first-month and first-year offers renew at the regular price). Check https://www.microsoft.com/en-us/microsoft-365/buy/compare-all-microsoft-365-products on the day.

## 3. The ask-before-acting setting
- [ ] Open Copilot: "Select the Copilot icon in the lower-right corner of Excel."
- [ ] The mode button starts on Allow editing ("By default, Copilot in Excel opens in edit mode."). Switch it to Plan.
- [ ] Plan: "Instead of immediate actions, Copilot generates a plan so you can review and confirm the approach before starting."
- [ ] Chat only: "can analyze your workbook data and provide insights without making changes to your workbook."
- [ ] Stop: "select the Stop button on the right side of the chat input field".
- [ ] Plan mode: Windows, Mac, the web and iPad. iPhone and Android: chat only.

## 4. The job
- [ ] Paste the first ten lines of excel-report-brief.txt.
- [ ] Check the plan: repeats moved to Changes, not deleted; blanks left alone; every fix listed on Changes; nothing you didn't ask for. Then confirm.
- [ ] Don't switch back to Allow editing to save a click.

## 5. Check the numbers
- [ ] "Review, edit, and verify anything Copilot creates before you rely on it." "Avoid using Copilot for decisions in sensitive areas such as finance, legal, or medical topics."
- [ ] Select the Total column, note the Sum on the status bar, and compare it with the PivotTable's grand total. The sample file should give 1,800.35.
- [ ] Open the Changes sheet even when the totals match: the repeated sale (4 Nov), 3.25 USD (17 Nov), Sour dough loaf (6 Nov), blank Units (12 Nov).
- [ ] Undo straight away, or click the file's name, then Version history, open an earlier version, then Restore. Personal account: "you can retrieve the last 25 versions."
- [ ] "Unsupported file state"? "Save the file in a modern format such as Excel Workbook (.xlsx)."
- [ ] Ask Copilot: "What changes has Copilot made to this workbook?" Or Review, then Show Changes.

## Or: Claude for Excel (Anthropic, as the pages showed it on 2026-11-30)
- [ ] "Claude for Excel is generally available to Pro, Max, Team, and Enterprise plans."
- [ ] Anthropic's consumer terms (individual plans; the copy checked is the European one, effective Oct 8, 2025): "You agree that you will not use our Services for any commercial or business purposes". So a business uses Claude Team: "For teams of 2 to 150", "Team plans require a minimum of two members.", "$25 per member per month, billed monthly" or "$20 per member per month, billed annually". Check https://claude.com/pricing on the day.
- [ ] Install: the Claude for Microsoft 365 listing on Microsoft AppSource, "Get it now", then in Excel Home, Add-ins (Mac: Tools, Add-ins), activate it and sign in.
- [ ] "Claude warns you before overwriting existing data". "When Claude proposes a risky operation, you are asked to confirm before it runs."
- [ ] "Only use Claude for Excel with trusted spreadsheets."

Sources: support.microsoft.com/en-us/excel/copilot/get-started-with-copilot-in-excel ; support.microsoft.com/en-us/excel/copilot/frequently-asked-questions-about-copilot-in-excel ; microsoft.com/en-us/useterms/microsoft-365-family-and-personal-english ; microsoft.com/en-us/microsoft-365/buy/compare-all-microsoft-365-products ; support.microsoft.com/en-us/accounts-billing/subscriptions/compare-microsoft-365-and-office-plans ; support.microsoft.com/en-us/office/collab-files/view-previous-versions-of-office-files ; support.microsoft.com/en-us/excel/view-summary-data-on-the-status-bar ; support.microsoft.com/en-us/excel/copilot/copilot-in-excel-change-history ; claude.com/docs/office-agents/excel ; anthropic.com/legal/consumer-terms ; claude.com/pricing ; support.claude.com/en/articles/9266767
```
