Paste this into Claude Code. It sets up the folder for Layer 1 of "How to Build an AI Agent for Beginners" (Yarchi's 7 layers), on made-up sample data. Written from our test run of 24 December 2026 and Claude Code's CLI reference.
Goal: a folder called weekly-report holding SOP.md and data/sales.csv, ready for the agent we build over the seven layers.
Steps, in order. Ask me before creating or changing any file:
1. Ask me where I saved the two sample files from the GitHub folder (sales.csv and SOP.md). Use only those two files.
2. Show me where you'll make the weekly-report folder (inside the folder Claude Code was started in) and wait for my yes.
3. Make weekly-report, then weekly-report/data, copy sales.csv to weekly-report/data/sales.csv and SOP.md to weekly-report/SOP.md, without changing either file.
4. Check, look-only, that the first line of data/sales.csv is exactly date,region,product,units,revenue_usd and that it has 80 rows under that line, and tell me the first and last date it covers.
5. Tell me, as text only, how to start Claude Code on the locked model from inside the folder: cd weekly-report, then claude --model claude-opus-5-6.
Safety: work only inside the weekly-report folder you made; change nothing outside it; use no real company data; run no other program, install nothing, send nothing and open no website. If a step fails, stop and tell me.
Output: the weekly-report folder with SOP.md and data/sales.csv, and the two lines to start Claude Code on claude-opus-5-6.

