# Full code: ChatGPT for Coding: Explain, Fix and Write Code in the Chat

The three prompts, the made-up buggy Python file, its fixed line, the made-up order sheet and a code-help checklist from this video, written from OpenAI's help pages (checked 2026-11-29). Nothing was run for this video; the Python file was only checked with py_compile.

### 1. code-help-prompts.txt
```
# The three code-help prompts from this video. Paste one at a time into the ChatGPT message box.
# Practise on order_total.py and florist-orders.csv (both made up) before using your own code.
# The lines starting with # are notes for you: don't paste them.
# Never paste passwords, keys or real customer details. Test every fix on made-up data first.

# Prompt 1. Explain code (paste the code first, then this)
Explain what this code does, line by line, in plain words for a beginner.

# Prompt 2. Fix an error (paste the code, then the error message under it, then this prompt)
# The error order_total.py stops with is the next line: paste it under the code.
Error on line 6: KeyError: 'tulip'
This Python code gives the error above. Explain what the error means, find the bug, and show me the fixed code.

# Prompt 3. Write and run a script on a file (upload the file first: on the web, the plus icon in the message box, then Add photos and files)
Write a short Python script that adds up how many of each flower were ordered in this file. Run it, and show me the code you ran and the result.
```

### 2. order_total.py
```
# Harbor Street Florist (made up): a practice file with one bug in it.
prices = {"roses": 4.50, "tulips": 3.00, "lilies": 5.25}
order = {"roses": 12, "tulip": 6, "lilies": 4}
total = 0
for flower in order:
    total = total + prices[flower] * order[flower]
print("Order total:", total)
```

### 3. the fix (line 3 of order_total.py)
```
# Before (line 3): "tulip" isn't in the price list, so line 6 stops with KeyError: 'tulip'
# After (line 3): the name matches the price list, and the file prints Order total: 93.0
order = {"roses": 12, "tulips": 6, "lilies": 4}
```

### 4. florist-orders.csv
```
Date,Flower,Qty
2026-11-02,roses,12
2026-11-02,tulips,6
2026-11-03,lilies,4
2026-11-03,roses,8
2026-11-04,tulips,10
2026-11-04,roses,5
```

### 5. code-help-checklist.md
```
# ChatGPT for coding: code-help checklist (checked 2026-11-29)

Limits change. Check OpenAI's help pages (help.openai.com/en/articles/8437071 and 8555545) if a number looks different. Written from the help pages; nothing was run.

## Explain code
- [ ] Paste the code into the ChatGPT message box.
- [ ] Prompt 1: "Explain what this code does, line by line, in plain words for a beginner."
- [ ] A line still unclear? Ask about that one line.

## Fix an error
- [ ] Paste the code, then the whole error message under it. For order_total.py it's: Error on line 6: KeyError: 'tulip'
- [ ] Prompt 2: "This Python code gives the error above. Explain what the error means, find the bug, and show me the fixed code."
- [ ] Check the fix by hand, or test it on made-up data, before it touches anything that matters.

## Write and run a script on a file
- [ ] Upload the file: on the web, select the plus icon (+) in the message box, then Add photos and files.
- [ ] Prompt 3: "Write a short Python script that adds up how many of each flower were ordered in this file. Run it, and show me the code you ran and the result."
- [ ] Review the generated code, outputs and assumptions before relying on the result.
- [ ] The Python it runs can't reach the internet: upload any data it needs.

## Upload limits (when checked, November 29, 2026)
- [ ] Documents and presentations: up to 512 MB per file.
- [ ] CSV files and spreadsheets: about 50 MB, depending on the size of each row.
- [ ] Up to 80 files every 3 hours. Free users: 3 file uploads per day.
- [ ] OpenAI may lower these limits during peak hours.

## Habits
- [ ] Start with an initial prompt, review the response, and refine the prompt.
- [ ] Never paste passwords, keys or real customer details.
- [ ] A whole code base, lots of files? Look at OpenAI's Codex instead of the chat.

Sources: help.openai.com/en/articles/8437071 ; help.openai.com/en/articles/8555545 ; help.openai.com/en/articles/10032626 ; openai.com/codex
```
