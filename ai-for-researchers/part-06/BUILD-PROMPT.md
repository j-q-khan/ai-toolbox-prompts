# Claude build prompt: AI Drug Discovery: Top 10 Open-Source AI Tools for Researchers (AI for Researchers, Part 6, facts checked 2026-12-13)

Paste this into Claude Code in a new, empty test folder. It writes a short setup guide for trying PoseBusters, pinned to one release, in a Python virtual environment inside that folder, and a plain checklist for your first run on the project's own public example files. It installs nothing and runs nothing; you run it yourself when you're ready.

Goal: make a safe test folder for PoseBusters (a free, open-source tool that runs plausibility checks on generated molecule poses) so I can try it on public example files only, before I use it on my own work.
Inputs: none from me. Use only PoseBusters' own pages (https://github.com/maabuu/posebusters, https://posebusters.readthedocs.io and https://pypi.org/project/posebusters/), and no unpublished data of mine.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If SETUP.txt, requirements.txt or FIRST-RUN.md already exists, stop and tell me.
2. Read the PyPI page and the GitHub releases page, and write requirements.txt with exactly one pinned line for the release that matches the latest GitHub release, v0.6.5 (checked 2026-12-13). Never a pre-release, never an unpinned version. If the two pages disagree, stop and tell me instead of guessing.
3. Write SETUP.txt: what PoseBusters is; how to make a virtual environment called .venv in this folder and install from requirements.txt, on Windows and on a Mac, with the exact commands; how to run its command-line check on a file; how to delete the whole folder afterwards; and how to check the releases page before changing the pinned version.
4. Write FIRST-RUN.md: a numbered checklist for a first run on the project's own public example files, with a line for each of these, in my words to tick off: which public example file I used and where it came from; what the tool reported; which checks passed and which failed; and what I would look at by hand before believing any of it.
5. At the end of FIRST-RUN.md, write: "This is research software. Check every result yourself, use public data only, and keep unpublished data out until your institution approves the tool."
6. Don't run pip, Python or anything else, and don't install anything. I'll do it myself.
Safety: public example files only; nothing sent anywhere; one pinned release; no unpublished or patient data; don't overwrite any file.
Output: requirements.txt, SETUP.txt and FIRST-RUN.md in this folder, and a three-line note saying what you made and how to run it.
