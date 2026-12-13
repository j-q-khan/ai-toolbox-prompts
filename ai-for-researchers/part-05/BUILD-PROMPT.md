# Claude build prompt: AI for Chemistry: Top 10 Open-Source AI Tools for Researchers (AI for Researchers, Part 5, facts checked 2026-12-13)

Paste this into Claude Code in a new, empty test folder. It writes a short setup guide for trying RDKit, pinned to one release, in a Python virtual environment inside that folder, and a small script that works out three simple facts about three public molecules, so you can check each one against PubChem by hand. It installs nothing and runs nothing; you run it yourself when you're ready.

Goal: make a safe test folder for RDKit (a free, open-source toolkit for handling molecules in Python) so I can try it on public molecules only, before I use it on my own work.
Inputs: none from me. Use only RDKit's own docs (https://www.rdkit.org/docs/GettingStartedInPython.html), its releases page on GitHub (https://github.com/rdkit/rdkit/releases) and its PyPI page (https://pypi.org/project/rdkit/), and no unpublished data of mine.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If SETUP.txt, try_rdkit.py or requirements.txt already exists, stop and tell me.
2. Write requirements.txt with exactly one line, rdkit==2026.9.3, the PyPI release matching GitHub's latest, Release_2026_09_3 (checked 2026-12-13). Never a pre-release, never an unpinned version.
3. Write SETUP.txt: what RDKit is; how to make a virtual environment called .venv in this folder and install from requirements.txt, on Windows and on a Mac, with the exact commands; how to run try_rdkit.py; how to delete the whole folder afterwards; and how to check the releases page before changing the pinned version.
4. Write try_rdkit.py with a comment at every step. It reads three public molecules from SMILES text written in the script (ethanol CCO, aspirin CC(=O)OC1=CC=CC=C1C(=O)O, caffeine CN1C=NC2=C1C(=O)N(C(=O)N2C)C), and for each prints its name, its molecular formula, its molecular weight to two decimals and its number of rings. If a SMILES fails to parse, it prints that and goes on.
5. At the end, print: "Check each formula and weight against the compound's PubChem page by hand before you trust this setup."
6. Don't run pip, Python or anything else, and don't install anything. I'll do it myself.
Safety: public molecules only; nothing sent anywhere; one pinned release; no unpublished data; don't overwrite any file.
Output: requirements.txt, SETUP.txt and try_rdkit.py in this folder, and a three-line note saying what you made and how to run it.
