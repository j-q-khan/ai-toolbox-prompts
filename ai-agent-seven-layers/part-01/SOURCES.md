# Sources: How to Build an AI Agent for Beginners: Layer 1 | Yarchi's 7 Layers Between the Model and the Result

Part 1 of the AI Agent for Beginners: The 7 Layers series.

- Anthropic, Models overview: https://platform.claude.com/docs/en/about-claude/models/overview
- Anthropic, Model IDs and versioning: https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions
- Claude Code CLI reference: https://code.claude.com/docs/en/cli-reference
- Claude pricing: https://claude.com/pricing
- Yarchi's article, via a repost that links the original (the original on X could not be opened, facts 1.2): https://www.hubwiz.com/blog/production-ai-agent-7-layers/
- Claude Code model configuration: https://code.claude.com/docs/en/model-config
- Microsoft, AI Agents for Beginners: https://github.com/microsoft/ai-agents-for-beginners
- Test run, 2026-12-24 (our own, in a scratch folder outside the repo, dummy data): `out/summary.md`, `data/sales.csv` (80 rows, 4 regions), `SOP.md`, `run.sh` (`--model claude-opus-5-6`), `evals/evals.csv` (5 tasks), `evals/results-claude-opus-5-6.csv` (5 PASS, costs summing to $0.264), `evals/results-claude-haiku-5-5.csv` (5 PASS, $0.015); the trust dialog finding ("Ignoring 5 permissions.allow entries ... this workspace has not been trusted."). Published with this part: https://github.com/j-q-khan/ai-toolbox-prompts/tree/main/ai-agent-seven-layers/part-01
