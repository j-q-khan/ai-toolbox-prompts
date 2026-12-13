# Claude build prompt: AI for Math: Top 10 Open-Source AI Tools for Researchers (AI for Researchers, Part 4, facts checked 2026-12-13)

Paste this into Claude Code in a new, empty test folder. It writes a short setup guide for trying SymPy, pinned to one release from the project's own releases page, in a Python virtual environment inside that folder, and a small script that checks three invented algebra claims, one of them wrong on purpose. It installs nothing and runs nothing; you run it yourself when you're ready.

Goal: make a safe test folder for SymPy (a free, open-source computer algebra system in Python) so I can try it on invented problems only, before I use it on my own work.
Inputs: none from me. Use only SymPy's own docs (https://docs.sympy.org/) and its releases page on GitHub (https://github.com/sympy/sympy/releases), and no unpublished results of mine.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If SETUP.txt, try_sympy.py or requirements.txt already exists, stop and tell me.
2. Write requirements.txt with exactly one line, sympy==1.14.0, the release GitHub marks as latest (2025-04-27). Never a pre-release, never an unpinned version.
3. Write SETUP.txt: what SymPy is; how to make a virtual environment called .venv in this folder and install from requirements.txt, on Windows and on a Mac, with the exact commands; how to run try_sympy.py; how to delete the whole folder afterwards; and how to check the releases page before changing the pinned version.
4. Write try_sympy.py with a comment at every step. It checks three invented claims with SymPy's simplify and prints TRUE or FALSE for each: (a + b) squared equals a squared plus 2ab plus b squared; (a - b) times (a + b) equals a squared minus b squared; and (a + b) squared equals a squared plus b squared, which is wrong on purpose and must print FALSE.
5. At the end, print: "A computer algebra check only covers the claim as you typed it. Make sure it's the claim you meant."
6. Don't run pip, Python or anything else, and don't install anything. I'll do it myself.
Safety: invented problems only; nothing sent anywhere; one pinned release; no unpublished work; don't overwrite any file.
Output: requirements.txt, SETUP.txt and try_sympy.py in this folder, and a three-line note saying what you made and how to run it.
