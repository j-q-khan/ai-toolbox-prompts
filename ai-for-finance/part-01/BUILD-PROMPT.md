# Claude build prompt: AI for Finance, Part 1 (facts checked 2026-12-08)

Paste this into Claude Code in a new, empty folder. It makes an invented sales CSV file and a monthly report workbook from it: a summary, a simple three-month forecast, a chart, and a check column where a formula re-adds every total. It writes two files in that folder and changes nothing else.

Goal: make a monthly report workbook, bramble-report.xlsx, from an invented sales file, with a check column that re-adds every total with a formula.
Inputs: none. You make the data yourself, and it must be invented: a made-up bakery chain called Bramble Bakery with three shops (Northgate, Riverside, Station Road) and six months of sales, January to June, as whole numbers between 3000 and 9000.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If bramble-sales.csv or bramble-report.xlsx already exists, stop and tell me.
2. Write bramble-sales.csv with the columns Month, Shop, Sales, one line per shop per month (18 lines).
3. Using Python and openpyxl (ask me before installing anything), make bramble-report.xlsx with four sheets: Data (the CSV as it is), Summary, Forecast and Checks.
4. Summary: one row per shop, one column per month, a Total column and a Total row, every total written as a SUM formula, not a typed number.
5. Forecast: July, August and September for each shop, using the average monthly change over the six months, written as formulas that point at the Summary sheet, with one line at the top saying the method in plain words and "Draft for review by a qualified accountant."
6. Add a bar chart of the six months by shop on the Summary sheet.
7. Checks: for each shop and for the grand total, three columns: the Summary total, a fresh SUM over the Data sheet's lines for that shop, and a Match column that shows OK when the two are equal and CHECK when they aren't.
8. Open nothing on the internet, send nothing anywhere, and use no real company, person or account.
Safety: invented data only; don't install anything without asking; don't overwrite any file.
Output: bramble-sales.csv and bramble-report.xlsx in this folder, and a three-line note saying what you made and that every Match cell showed OK.
