Paste this into Claude Code, started inside your weekly-report folder. It builds Layer 5 of "AI Agent for Beginners: The 7 Layers" (Yarchi's 7 layers), on made-up sample data. Written from our test run of 24 December 2026 and Claude Code's CLI docs.
Goal: a script called run.sh in this folder that runs the weekly report agent once in print mode, with a turn cap, a spend cap and no permission prompts, and saves the result to out/last-run.json.
Steps, in order. Ask me before creating or changing any file:
1. Check, look-only, that CLAUDE.md, MEMORY.md, data/sales.csv, .claude/settings.json and the out/ folder are in this folder, and that the deny list in settings.json has both "Bash" and "PowerShell". If any is missing, stop and tell me to finish Layers 1 to 4 first.
2. If run.sh already exists, show it to me and change nothing. Otherwise create run.sh with exactly the lines below, and nothing else.
3. Show me run.sh, then tell me how to start it by hand: in Terminal on a Mac, or Git Bash on Windows, inside this folder, type: sh run.sh. Tell me that the result goes to out/last-run.json, and that on this sample data the agent may stop and say the export is out of date, which is correct.
4. Tell me the cron line for Mondays at 7 in the morning, with this folder's full path in place of /path/to/weekly-report: 0 7 * * 1 sh /path/to/weekly-report/run.sh. Tell me I add it myself on a Mac or Linux by typing EDITOR=nano crontab -e in Terminal, pasting the line, saving with Ctrl+O and Enter and exiting with Ctrl+X, or with Task Scheduler on Windows. Do not add it yourself.
run.sh (from our test run; the evals ran this prompt):
#!/bin/sh
# One scheduled run of the weekly report agent.
# Nobody is watching, so it can't ask.
cd "$(dirname "$0")"
claude -p "Run the weekly sales report." \
  --model claude-opus-5-6 \
  --max-turns 25 \
  --max-budget-usd 1 \
  --permission-prompts none \
  --output-format json > out/last-run.json
Safety: work only inside this folder; create no file but run.sh; never change CLAUDE.md, MEMORY.md, SOP.md, data/sales.csv or .claude/settings.json; put no passwords, keys or real names in any file; use no real company data; install nothing, connect no MCP server, run no program (not run.sh, not crontab), send nothing and open no website. If a step fails, stop and tell me.
Output: run.sh in this folder, the line to start it by hand, and the cron line for Mondays.
