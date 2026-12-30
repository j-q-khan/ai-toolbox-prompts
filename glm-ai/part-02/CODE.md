# Full code: GLM 5.2 vs Claude Opus 4.8: Cost and Coding Quality Compared

This video's file, written from the pages in Sources (checked 2026-12-30), not run. To save it yourself: on Windows, open Notepad, paste it, choose File, Save As, set "Save as type" to "All files" and name it glm-5-2-vs-opus-4-8-cost.md (or copy it, open PowerShell and run: Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\glm-5-2-vs-opus-4-8-cost.md"); on a Mac, open TextEdit, choose Format, Make Plain Text, paste it and save it as glm-5-2-vs-opus-4-8-cost.md in Documents (or copy it, open Terminal and run: pbpaste | tee ~/Documents/glm-5-2-vs-opus-4-8-cost.md).

### 1. glm-5-2-vs-opus-4-8-cost.md
```
# GLM 5.2 vs Claude Opus 4.8: cost and coding (checked 2026-12-30)

Prices change. Check each maker's page before you rely on them. Prices are per 1 million tokens (a token is a small piece of text, often part of a word). "In" is what you send; "out" is what the model writes.

## Prices per 1M tokens (list prices, pay per token)

| Model | In | Cached in | Out | Whose price |
|---|---|---|---|---|
| GLM 5.2 | $1.40 | $0.26 | $4.40 | Z.ai |
| Claude Opus 4.8 | $5 | $0.50 (cache hits) | $25 | Anthropic |
| Claude Opus 4.8, batch | $2.50 | | $12.50 | Anthropic (50% off, requests sent in bulk and collected later) |
| Claude Opus 5.6 (newer) | $4 | $0.20 (cache hits) | $20 | Anthropic |

GLM 5.2 is not on the GLM Coding Plan (the plan lists GLM 5.4, 5.3 and 5.3 Flash), so it is pay per token. Z.ai's pricing page shows no batch rate. Claude Opus 4.8 is still "Active", retiring "Not sooner than May 28, 2027"; Anthropic's models page says "start with Claude Opus 5.6 for most workloads".

## One example job: 1M tokens in + 200K tokens out

- GLM 5.2: 1 x $1.40 + 0.2 x $4.40 = $1.40 + $0.88 = $2.28
- Claude Opus 4.8: 1 x $5 + 0.2 x $25 = $5 + $5 = $10.00 (about 4.4 times GLM 5.2)
- Claude Opus 4.8, batch: 1 x $2.50 + 0.2 x $12.50 = $2.50 + $2.50 = $5.00
- Claude Opus 5.6: 1 x $4 + 0.2 x $20 = $4 + $4 = $8.00

With caching (our arithmetic, not a maker's figure): if 900K of the 1M input were cache hits, GLM 5.2 would be 0.1 x $1.40 + 0.9 x $0.26 + $0.88 = $1.25, and Opus 4.8 0.1 x $5 + 0.9 x $0.50 + $5 = $5.95. This leaves out Anthropic's cache-write charges.

A guide, not a quote: a model that writes more tokens on the same job costs more.

## Z.ai's own benchmark table (GLM-5.2 model card; Opus 4.8's scores as Z.ai reports them)

| Test | What it checks (our plain words) | GLM 5.2 | Opus 4.8 |
|---|---|---|---|
| FrontierSWE (Dominance) | coding jobs of up to 20 hours; run by Proximal | 74.4 | 75.1 |
| SWE-bench Pro | fix a reported problem in an existing codebase | 62.1 | 69.2 |
| SWE-Marathon | coding jobs of up to 10 hours; run by Abundant AI | 13.0 | 26.0 |
| NL2Repo | coding | 48.9 | 69.7 |
| Terminal Bench 2.1 (Terminus-2) | coding in a terminal | 81.0 | 85 |
| AIME 2026 | a maths contest | 99.2 | 95.7 |
| HMMT Feb. 2026 | a maths contest | 92.5 | 96.7 |

Our count of the whole table: in the Coding section, Opus 4.8 is ahead on 8 of 9 scores (Terminal Bench 2.1 counts twice, once per harness; GLM 5.2 is ahead on its Best Reported Harness score, 82.7 vs 78.9, where each model used a different harness). On maths contests the table splits: GLM 5.2 ahead on AIME 2026 and IMOAnswerBench, Opus 4.8 ahead on both HMMT contests. Across all 19 tests, Opus 4.8 is ahead on 15, GLM 5.2 on 3, and 1 is a tie (two of the 15, the HLE rows, set Opus 4.8's full-set score against GLM 5.2's text-only score). These are Z.ai's numbers; we tested nothing.

## Who suits which

- GLM 5.2: you pay per token for lots of long jobs, want a model whose files anyone can download (MIT licence), and have time to check what it writes.
- Claude Opus: tricky fixes in existing code have to be right; that's where Z.ai's own table puts Opus 4.8 ahead (SWE-bench Pro 69.2 vs 62.1). Look at Opus 5.6 too: Anthropic's newer model, cheaper per token than Opus 4.8.

## Sources

- GLM 5.2 model card: https://huggingface.co/zai-org/GLM-5.2
- Z.ai pricing: https://docs.z.ai/guides/overview/pricing
- GLM Coding Plan: https://docs.z.ai/devpack/overview
- Anthropic pricing: https://platform.claude.com/docs/en/about-claude/pricing
- Anthropic models overview: https://platform.claude.com/docs/en/about-claude/models/overview
- Anthropic model deprecations: https://platform.claude.com/docs/en/about-claude/model-deprecations
```
