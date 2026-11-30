Paste this into a new Claude Code session in an empty folder. It builds a printable code-help sheet for using ChatGPT to explain, fix and write code, plus a made-up buggy Python file and order sheet to practise on, with made-up details only, and reaches nothing on the internet. Written from OpenAI's help pages, checked 2026-11-29. Nothing here was run for the video.

Goal: build three files in this folder: a one-page printable code-help sheet, a small made-up Python file with one bug in it, and a small made-up order sheet, using only the facts below.
Steps, in order:
1. Make code-help-sheet.html, one page with no outside scripts, fonts or images. At the top, the line "Checked against OpenAI's help pages on November 29, 2026. Limits change: check help.openai.com if a number looks different."
2. Section "Explain code": paste the code into the ChatGPT message box, then the prompt "Explain what this code does, line by line, in plain words for a beginner." Ask again about any line that still doesn't make sense.
3. Section "Fix an error": paste the code, paste the whole error message under it (for order_total.py it is: Error on line 6: KeyError: 'tulip'), then the prompt "This Python code gives the error above. Explain what the error means, find the bug, and show me the fixed code." Check the fix by hand or on made-up data before using it.
4. Section "Write and run a script on a file": on the web, select the plus icon (+) in the message box, then Add photos and files, and upload the file; then the prompt "Write a short Python script that adds up how many of each flower were ordered in this file. Run it, and show me the code you ran and the result." Review the generated code, outputs and assumptions before relying on the result. The Python it runs can't reach the internet, so upload any data it needs.
5. Section "Upload limits (when checked, November 29, 2026)": documents and presentations up to 512 MB per file; CSV files and spreadsheets about 50 MB, depending on the size of each row; up to 80 files every 3 hours; Free users 3 file uploads per day; OpenAI may lower these limits during peak hours.
6. Section "Habits": start with an initial prompt, review the response, and refine the prompt; test every fix on made-up data first; never paste passwords or real customer details; for a whole code base, look at OpenAI's Codex instead of the chat.
7. Make order_total.py with exactly these seven lines, and nothing else:
   line 1: # Harbor Street Florist (made up): a practice file with one bug in it.
   line 2: prices = {"roses": 4.50, "tulips": 3.00, "lilies": 5.25}
   line 3: order = {"roses": 12, "tulip": 6, "lilies": 4}
   line 4: total = 0
   line 5: for flower in order:
   line 6: (four spaces) total = total + prices[flower] * order[flower]
   line 7: print("Order total:", total)
   Leave the bug in: "tulip" on line 3 doesn't match "tulips" in the price list, so line 6 stops with KeyError: 'tulip'.
8. Make florist-orders.csv with these columns: Date, Flower, Qty, and these six made-up orders: 2026-11-02 roses 12; 2026-11-02 tulips 6; 2026-11-03 lilies 4; 2026-11-03 roses 8; 2026-11-04 tulips 10; 2026-11-04 roses 5.
9. Add print styles so the sheet fits on one A4 or US Letter page, then open it in my browser.
Safety: made-up data only. Don't run order_total.py, install anything, sign in, fetch any page or ask for any real company, customer, code or account details.
Output: the three file names, and one line on how to print the sheet.
