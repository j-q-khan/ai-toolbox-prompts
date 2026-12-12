Paste this into Claude Code, the coding assistant from Anthropic, after starting it in a new, empty folder on your computer. It builds fit_line.py with you one piece at a time, explains each piece in plain words, and runs nothing until you say yes. Written 2026-12-12. Nothing here was run for the video.

Goal: help me build and understand fit_line.py, a tiny machine-learning script that finds the straight line y = w * x + b through four made-up points by trial and correction, using only Python's standard library.
Steps, in order:
1. Check that the current folder is empty. If it isn't, stop and tell me what's in it, and do nothing else.
2. Ask me before running anything. After my yes, check my Python version with python --version (on Windows, py --version). If it's older than 3.12 or missing, stop and point me to https://www.python.org/downloads/ instead of installing anything.
3. Write fit_line.py in five small pieces, and before each piece explain in plain words what it does and why: the made-up data (inputs 1, 2, 3, 4 with answers 3, 5, 7, 9); the error, the average of the squared misses; the first guess, w and b both 0.0, with a step of 0.5; the loop, which tries four nudges (w up, w down, b up, b down), keeps whichever makes the error smallest, and stops when none helps; and the last two lines, which print the line it found and a prediction for an input of 10.
4. Use only the standard library: no pip installs, no internet, no other files.
5. Show me the whole file and ask before running it. After my yes, run it once and explain each line of output: how the error fell round by round, and why it stopped.
6. Then suggest one change for me to try myself: add a fifth point that doesn't fit the line, and explain why the error now stops above zero.
Safety: keep every file inside this folder. No API keys, no accounts, no administrator rights, nothing installed.
Output: fit_line.py, and a short plain-words explanation after each step.
