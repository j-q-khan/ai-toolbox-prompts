# Full code: GLM 5.2 vs Claude Fable 5: Is the Cheap Open Model Close Enough?

This video's file, written from the pages in Sources (checked 2026-12-30), not run. To save it yourself: on Windows, open Notepad, paste it, choose File, Save As, set "Save as type" to "All files" and name it glm-5-2-vs-fable-5-cost.md (or copy it, open PowerShell and run: Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\glm-5-2-vs-fable-5-cost.md"); on a Mac, open TextEdit, choose Format, Make Plain Text, paste it and save it as glm-5-2-vs-fable-5-cost.md in Documents (or copy it, open Terminal and run: pbpaste | tee ~/Documents/glm-5-2-vs-fable-5-cost.md).

### 1. glm-5-2-vs-fable-5-cost.md
```
# GLM 5.2 vs Claude Fable 5: is it near enough, and what does it cost? (checked 2026-12-30)

Prices change. Check each maker's page before you rely on them. Prices are per 1 million tokens (a token is a small chunk of text, often part of a word). "In" is what you send; "out" is what the model writes.

## Prices per 1M tokens (list prices, pay per token)

| Model | In | Cached in | Out | Whose price |
|---|---|---|---|---|
| GLM 5.2 | $1.40 | $0.26 | $4.40 | Z.ai |
| GLM 5.3 and GLM 5.4 (newer, same price) | $1.40 | $0.26 | $4.40 | Z.ai |
| Claude Fable 5 | $10 | $1 (cache hits) | $50 | Anthropic |
| Claude Fable 5, batch | $5 | | $25 | Anthropic (50% off, requests sent in bulk and collected later) |
| Claude Fable 5.2 (newer) | $8 | $0.20 (cache hits) | $40 | Anthropic |

Claude Fable 5 is "Legacy" at Anthropic: "Although Claude Fable 5 is still available, you should consider migrating to Claude Fable 5.2." It is still "Active", retiring "Not sooner than June 9, 2027". GLM 5.2 is MIT-licensed and pay per token (it is not on the GLM Coding Plan, which lists GLM 5.4, 5.3 and 5.3 Flash). Z.ai's pricing page shows no batch rate.

## One example: a long day of coding, 2M tokens in + 500K tokens out

- GLM 5.2: 2 x $1.40 + 0.5 x $4.40 = $2.80 + $2.20 = $5.00
- Claude Fable 5: 2 x $10 + 0.5 x $50 = $20 + $25 = $45.00 (9 times GLM 5.2)
- Claude Fable 5, batch: 2 x $5 + 0.5 x $25 = $10 + $12.50 = $22.50
- Claude Fable 5.2: 2 x $8 + 0.5 x $40 = $16 + $20 = $36.00

Per token, GLM 5.2's input is about a seventh of Fable 5's price and its output about an eleventh, so any job lands between those two.

With caching (our arithmetic, not a maker's figure): if 1.8M of the 2M input were cache hits, GLM 5.2 would be 0.2 x $1.40 + 1.8 x $0.26 + $2.20 = $2.95, and Fable 5 0.2 x $10 + 1.8 x $1 + $25 = $28.80. This leaves out Anthropic's cache-write charges.

A guide, not a quote: a model that writes more tokens on the same job costs more.

## Z.ai's own table (GLM-5.3 model card; Fable's column is labelled "Fable 5 (w/ fallback)" by Z.ai)

| Test | What it checks (our plain words) | GLM 5.2 | Fable 5 (w/ fallback) |
|---|---|---|---|
| Agents' Last Exam (ALE-CLI) | long jobs a model works through alone, up to 8 hours | 23.8 | 23.8 |
| CyberGym | a security test | 77.2 | 83.8 |
| Terminal Bench 2.1 | jobs done by typing commands | 81.0 | 88.0 |
| HLE w/ Tools | hard questions, with tools | 54.7 | 63.9 |
| SWE-Marathon (v1.1) | a code-writing test | 19.4 | 33.1 |
| Toolathlon Verified | tasks using tools | 59.9 | 74.7 |
| AutomationBench (v1.0.6) | business jobs across apps (inbox, calendar) | 26.2 | 46.2 |
| FrontierSWE | a code-writing test; run by Proximal | 67.5 | 88.2 |
| DeepSWE (v1.1) | a code-writing test | 46.2 | 69.7 |
| ProgramBench (Almost Solved) | a code-writing test | 9.5 | 33.0 |
| Terminal Bench 3.0 | the newer version, 10-hour time limit | 4.6 | 33.7 |
| ExploitBench | a security test (exploiting flaws) | 24.4 | 78.0 |

Our count: 16 tests in the table, 15 with a score for both (NL2Repo has no Fable score). Fable 5 is ahead on 14 and level on 1 (Agents' Last Exam); GLM 5.2 is ahead on none. The rows not shown above: ExploitGym, PostTrainBench and GDPval-AA v2, all with Fable 5 ahead. "Code-writing test" is our grouping, not Z.ai's. On the same card, GLM 5.3 (same price as GLM 5.2) scores 88.2 to Fable 5's 88.0 on Terminal Bench 2.1, and Z.ai's overview calls GLM 5.3 "Claude Fable 5-level coding and agent capabilities". Two GLM 5.2 scores differ between Z.ai's own cards (FrontierSWE is 74.4 on the GLM 5.2 card): these numbers are all from the GLM 5.3 card. These are Z.ai's numbers; we tested nothing.

## Which jobs is GLM 5.2 near enough for?

- Near enough: jobs where a miss costs little because you check the result anyway, such as routine fixes and scripts. This is our judgement from the prices and the cost of a miss: the table has no test of routine jobs. GLM 5.2 trails on 14 of the 15 tests, by a little on only a few (a tie, then about 7 to 9 points) and by 14 to 24 points on the four code-writing tests.
- Fable 5 earns its price: hard jobs that must work first time. That's where the table's gaps are biggest (ExploitBench, Terminal Bench 3.0, ProgramBench, DeepSWE, FrontierSWE, AutomationBench).
- Anthropic's newer Fable 5.2 costs a fifth less than Fable 5 ($36.00 for the example day); Z.ai's card has no Fable 5.2 scores.
- If GLM 5.2 falls short, Z.ai's newer models cost the same per token.

## Sources

- GLM 5.3 model card (the table): https://huggingface.co/zai-org/GLM-5.3
- GLM 5.2 model card (MIT licence): https://huggingface.co/zai-org/GLM-5.2
- Z.ai pricing: https://docs.z.ai/guides/overview/pricing
- Z.ai models overview: https://docs.z.ai/guides/overview/overview
- GLM Coding Plan: https://docs.z.ai/devpack/overview
- Anthropic pricing: https://platform.claude.com/docs/en/about-claude/pricing
- Claude Fable 5: https://platform.claude.com/docs/en/models/fable-5/overview
- Anthropic model deprecations: https://platform.claude.com/docs/en/about-claude/model-deprecations
```
