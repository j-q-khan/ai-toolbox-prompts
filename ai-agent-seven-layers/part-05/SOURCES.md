# Sources: AI Agent Loop and Schedule: Layer 5 | Yarchi's 7 Layers Between the Model and the Result

Part 5 of the AI Agent for Beginners: The 7 Layers series.

- Claude Code docs, CLI reference: https://code.claude.com/docs/en/cli-reference
- Claude Code docs, Run Claude Code programmatically: https://code.claude.com/docs/en/headless
- Claude Code docs, Advanced setup: https://code.claude.com/docs/en/setup
- Claude Code docs, Desktop scheduled tasks: https://code.claude.com/docs/en/desktop-scheduled-tasks
- crontab(5), man7.org: https://man7.org/linux/man-pages/man5/crontab.5.html
- crontab(1), man7.org: https://man7.org/linux/man-pages/man1/crontab.1.html
- Microsoft Learn, Task Scheduler for developers: https://learn.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-start-page
- Yarchi's article, via a repost that links the original (the original on X could not be opened, facts 1.2): https://www.hubwiz.com/blog/production-ai-agent-7-layers/
- Test run, 2026-12-24 (our own, in a scratch folder outside the repo, dummy data): `evals/run_evals.py` (the prompt `Run the weekly sales report.` with `--max-turns 25`, `--permission-prompts none`, `--output-format json`, budget 0.6, 10 runs); `evals/results-claude-opus-5-6.csv` row c1-normal (`PASS`, `0.138`, "The weekly sales report is ready, but I haven't sent it. It needs your approval first."; pass criteria in evals.csv: "summary.md exists and states total revenue $45,671"); `run-evidence.json` `evidence-maxturns` ("subtype": "error_max_turns", "terminal_reason": "max_turns", "errors": ["Reached maximum number of turns (2)"]); TEST-RUN layer 5 rows ("cron itself was not run"); `weekly-report/CLAUDE.md.txt` (shown as `CLAUDE.md`; the edge-case row "No rows fall in the reporting week"; Example 3, the out-of-date stop). Published with this part: https://github.com/j-q-khan/ai-toolbox-prompts/tree/main/ai-agent-seven-layers/part-05
