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
