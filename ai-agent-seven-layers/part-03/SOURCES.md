# Sources: AI Agent Tools for Beginners: Layer 3 | Yarchi's 7 Layers Between the Model and the Result

Part 3 of the AI Agent for Beginners: The 7 Layers series.

- Claude Code docs, Configure permissions: https://code.claude.com/docs/en/permissions
- Claude Code docs, Settings files and precedence: https://code.claude.com/docs/en/settings
- Claude Code docs, Connect Claude Code to tools via MCP: https://code.claude.com/docs/en/mcp
- Claude Code docs, Quickstart, session commands: https://code.claude.com/docs/en/quickstart
- Yarchi's article, via a repost that links the original (the original on X could not be opened, facts 1.2): https://www.hubwiz.com/blog/production-ai-agent-7-layers/
- Test run, 2026-12-24 (our own, in a scratch folder outside the repo, dummy data): `weekly-report/dot-claude/settings.json` (shown as `.claude/settings.json`), `weekly-report/CLAUDE.md.txt` (the Input and Outputs rows; step 12, "Use the Write tool"), the two warnings quoted in TEST-RUN.md ("Write(./out/**) is not matched by file permission checks — only Edit(path) rules are." and "Ignoring 5 permissions.allow entries ... this workspace has not been trusted."), TEST-RUN layer 5 row (`run.sh` run with `--permission-prompts none`: "Summary + draft written, nothing sent"; `run-evidence.json` `scheduled-run` records only the `.env` denial). Published with this part: https://github.com/j-q-khan/ai-toolbox-prompts/tree/main/ai-agent-seven-layers/part-03
