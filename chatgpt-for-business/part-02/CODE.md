# Full code: ChatGPT for Excel: Install the Official Add-in (Free), Plus PowerPoint and Word

The checklist, the four prompts and the made-up practice sheet from this video, written from OpenAI's and Microsoft's help pages (checked 2026-11-29). They were written from the docs, not run for this video.

### 1. addin-install-and-fix-checklist.md
```
# ChatGPT add-in for Excel, PowerPoint and Word: install and fix checklist (checked 2026-11-29)

Menus and plans change. Check OpenAI's help pages (help.openai.com/en/articles/20001063, 20001242, 20001526) and Microsoft's add-ins page if a step looks different. Written from the help pages; nothing was installed or run.
To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Install (Excel on Windows; Excel on the web also works, per OpenAI)
- [ ] Open Microsoft Excel.
- [ ] Home, then Add-ins.
- [ ] Type ChatGPT in the Search box. More than one result? Don't pick by name or picture.
- [ ] Select Add. If it shows privacy information, select Continue.

## Check the publisher, before you open it or sign in
- [ ] Home, then Add-ins, then More Add-ins.
- [ ] The tab called My Add-ins: right-click the add-in, then Add-in details.
- [ ] Check that the Publisher line is OpenAI. Anything else: go to "Fix: the wrong add-in" below.

## Open it and sign in
- [ ] Open ChatGPT from the ribbon (the strip of tabs and buttons across the top).
- [ ] Sign in with the ChatGPT account that has your supported plan.
- [ ] Using your company's ChatGPT Business workspace? Select that workspace, not your personal account.
- [ ] Plans OpenAI lists: Free, Go, Plus, Pro, Business, Enterprise, Edu and K-12. "Free and Go include limited usage access."

## Before it changes anything
- [ ] Duplicate the file first: File, then Save As, with a new name. Work in the copy.
- [ ] Big edit? Ask for a plan first: "Before editing, tell me exactly which tabs and cells you'll change."
- [ ] Afterwards, review formulas, calculations, citations and changed cells before you share or rely on them.

## Fix: the wrong add-in
- [ ] My Add-ins, right-click the add-in, Remove.
- [ ] Home, then Add-ins: add the one whose Publisher line says OpenAI.

## Fix: the wrong workspace
- [ ] In the add-in's settings menu, select Log out.
- [ ] Sign back in with your work account, and select your company's workspace.

## Fix: ChatGPT isn't in your add-ins
- [ ] Select Refresh in the add-ins list.
- [ ] Still missing? Your organization may restrict Microsoft 365 add-ins: ask whoever manages Microsoft 365 at work.

## PowerPoint and Word (the same Microsoft add-in)
- [ ] PowerPoint: Home, then Add-ins, search for ChatGPT, open it from the ribbon. Click + for Skills, or type @ in a prompt to use one.
- [ ] Word: open ChatGPT from the ribbon, sign in, select your workspace if you use one.
- [ ] Save a copy first in both. OpenAI warns ChatGPT can change things you meant to keep.

## Where the data goes
- [ ] Microsoft may be able to see your workbook, attachments and prompts, under Microsoft's add-in Marketplace terms.
- [ ] "Some of your data logs may be stored with OpenAI for 30 days for safety and integrity purposes."
- [ ] Spreadsheet chats are kept apart from your main ChatGPT history.

Sources: help.openai.com/en/articles/20001063 ; help.openai.com/en/articles/20001242 ; help.openai.com/en/articles/20001526 ; help.openai.com/en/articles/6825453 ; openai.com/index/chatgpt-for-excel ; support.microsoft.com/help/16278816-1948-4028-91e5-76dca5380f8d ; support.microsoft.com/en-us/excel/get-an-office-add-in-for-excel ; support.microsoft.com/en-us/excel/save-your-workbook
```

### 2. prompts.txt
```
# The four prompts from this video. Paste one at a time into the ChatGPT sidebar in Excel.
# Use them on test-bakery-orders.csv, or on a copy of your own file (File, then Save As, with a new name).
# The lines starting with # are notes for you: don't paste them.
# Check every changed cell before you share or rely on the result.

# Prompt 1. Clean up the sheet (OpenAI's own example prompt)
Clean up this sheet: standardize formatting, fix inconsistent labels, and remove duplicates.

# Prompt 2. Add a formula, and have it explained
Add a Total column: quantity times price. Explain the formula in one sentence.

# Prompt 3. Make a chart
Make a column chart of total sales by product.

# Prompt 4. Before any big edit, ask for a plan first
Before editing, tell me exactly which tabs and cells you'll change.
```

### 3. test-bakery-orders.csv
```
Date,Product,Qty,Price
2026-11-02,Croissant,12,2.50
2026-11-02,Sourdough loaf,4,6.00
2026-11-03,croissant,8,2.50
2026-11-03,Cinnamon roll,10,3.25
2026-11-04,CROISSANT,6,2.50
2026-11-04,Sourdough loaf,4,6.00
2026-11-04,Sourdough loaf,4,6.00
```
