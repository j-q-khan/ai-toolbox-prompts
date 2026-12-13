# Claude build prompt: AI for Climate Science (Part 22)

Paste this into Claude Code in a new, empty test folder. It writes a short setup guide for trying xclim, fixed to one release, in a test folder of its own, with a small invented daily temperature file and a plain checklist for the first run. It installs nothing and runs nothing; you start it yourself when you're ready.

Goal: make a safe test folder for xclim (a free, open-source Python library under the Apache 2.0 licence that turns climate data into climate indicators such as frost days) so I can try one indicator on invented data before I use it on anything of my own.
Inputs: none from me. Use only xclim's own pages (https://github.com/Ouranosinc/xclim, https://github.com/Ouranosinc/xclim/releases and the docs at https://xclim.readthedocs.io/en/stable/) and PyPI's page for the xclim package, and no data or results of mine.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If SETUP.md, make_invented_data.py, frost_days_test.py or FIRST-RUN.md already exists, stop and tell me.
2. Read the README, the releases page and the docs' installation and indicator pages. Fix xclim to the latest release, 1.0.1 (checked 2026-12-13), as the pinned version in every install line. Never an unpinned install, never a pre-release. If the pages disagree, stop and tell me instead of guessing.
3. Write SETUP.md: the commands to make a fresh Python environment inside this folder and install that one pinned version, each line with a comment above it saying what it does, plus how to delete the whole folder afterwards.
4. Write make_invented_data.py: it builds one year of invented daily minimum temperatures for one invented place, as an xarray dataset with the units and attributes xclim's docs say an input needs, saves it as a netCDF file in this folder, and says at the top, in a comment, that every value is invented and not from any real station or model.
5. Write frost_days_test.py: it opens that file, computes frost days with xclim's own frost days indicator exactly as the docs show, prints the result, and also counts the days below zero degrees Celsius by hand in plain Python, so the two numbers can be compared. Put a comment above every step saying what it does and what to check.
6. Write FIRST-RUN.md: a numbered checklist, in my words to tick off: which xclim release I used; that I ran both scripts myself; whether xclim's count matched the hand count, and if not, which threshold and units the docs say the indicator uses; and what I would check before using it on real work (my institution's rules for unpublished data, the data's own licence, and which indicator definition my field expects).
7. At the end of FIRST-RUN.md, write: "An indicator is only as good as its input and its definition. Check the units, the threshold and the data's licence, compare one number by hand, and use public or invented data until your institution approves the tool."
8. Don't run anything, don't install anything and don't download any data. I'll do it myself.
Safety: invented data only; nothing installed or run; one fixed release; no data of mine; don't overwrite any file.
Output: SETUP.md, make_invented_data.py, frost_days_test.py and FIRST-RUN.md in this folder, and a three-line note saying what you made and how to use it.
