# Claude build prompt: AI for Economics: Top 10 Open-Source AI Tools for Researchers (AI for Researchers, Part 7, facts checked 2026-12-13)

Paste this into Claude Code in a new, empty test folder. It writes a short setup guide for trying PyFixest, pinned to one release, in a Python virtual environment inside that folder, and a small script that makes an invented panel of firms with a known effect built in, so you can check that the regression finds it. It installs nothing and runs nothing; you run it yourself when you're ready.

Goal: make a safe test folder for PyFixest (a free, open-source Python package for fixed-effects regressions) so I can try it on invented data only, before I use it on my own work.
Inputs: none from me. Use only PyFixest's own docs (https://pyfixest.org/getting-started.html), its releases page on GitHub (https://github.com/py-econometrics/pyfixest/releases) and its PyPI page (https://pypi.org/project/pyfixest/), and no data of mine.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If SETUP.txt, try_pyfixest.py or requirements.txt already exists, stop and tell me.
2. Write requirements.txt with exactly one line, pyfixest==0.70.1, the PyPI release matching GitHub's latest, v0.70.1 (checked 2026-12-13). Never a pre-release, never an unpinned version.
3. Write SETUP.txt: what PyFixest is; that it needs Python 3.11 or newer; how to make a virtual environment called .venv in this folder and install from requirements.txt, on Windows and on a Mac, with the exact commands; how to run try_pyfixest.py; how to delete the whole folder afterwards; and how to check the releases page before changing the pinned version.
4. Write try_pyfixest.py with a comment at every step. With a fixed random seed, it invents a panel of 50 firms over 6 years: a firm effect, a year effect, a treated flag that switches on for half the firms from year 4, and an outcome equal to 2.0 times treated plus the firm and year effects plus small random noise. It fits a regression of the outcome on treated with firm and year fixed effects and standard errors clustered by firm, the way PyFixest's own docs show, and prints the summary table.
5. At the end, print: "The invented data has an effect of 2.0 built in. Check the treated coefficient is close to 2.0 before you trust this setup."
6. Don't run pip, Python or anything else, and don't install anything. I'll do it myself.
Safety: invented data only; nothing sent anywhere; one pinned release; no data of mine; don't overwrite any file.
Output: requirements.txt, SETUP.txt and try_pyfixest.py in this folder, and a three-line note saying what you made and how to run it.
