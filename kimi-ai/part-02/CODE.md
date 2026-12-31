# Full code: Kimi vs Claude: K3.1 Pro vs Claude Opus 5.5 on Cost and Coding

This video's file, written from the pages in Sources (checked 2026-12-31), not run. To save it yourself: on Windows, open Notepad, paste it, choose File, Save As, set "Save as type" to "All files" and name it kimi-k3-1-pro-vs-claude-cost.md (or copy it, open PowerShell and run: Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\kimi-k3-1-pro-vs-claude-cost.md"); on a Mac, open TextEdit, choose Format, Make Plain Text, paste it and save it as kimi-k3-1-pro-vs-claude-cost.md in Documents (or copy it, open Terminal and run: pbpaste | tee ~/Documents/kimi-k3-1-pro-vs-claude-cost.md).

### 1. kimi-k3-1-pro-vs-claude-cost.md
```
# Kimi K3.1 Pro vs Claude Opus and Sonnet: cost and coding (checked 2026-12-31)

Prices change. Check each maker's page before you rely on them. Prices are per 1 million tokens (a token is a small piece of text, often part of a word). "In" is what you send; "out" is what the model writes; "cached" is text the model has already seen in recent requests, sent again.

## Prices per 1M tokens (list prices, pay per token)

| Model | In | Cached in | Out | Whose price |
|---|---|---|---|---|
| Kimi K3.1 Pro | $2.00 | $0.20 | $10.00 | Moonshot AI (cache writes: 5 min $2.00, 1 h $4.00) |
| Claude Opus 5.5 | $4 | $0.20 (cache hits) | $20 | Anthropic (cache writes: 5 min $5, 1 h $8) |
| Claude Opus 5.6 | $4 | $0.20 (cache hits) | $20 | Anthropic (cache writes: 5 min $5, 1 h $8) |
| Claude Sonnet 5.6 | $2 | $0.10 (cache hits) | $10 | Anthropic (cache writes: 5 min $2.50, 1 h $4) |

Moonshot AI turns caching on by itself ("automatically enables context caching billing for repeated request prefixes"). Moonshot bills kimi-k3.1-pro batch requests at 60% of the standard price; for Anthropic's own discounts, see its pricing page. There are no free Kimi API models, and Moonshot asks for a $1 minimum top-up. Anthropic's models page says "start with Claude Opus 5.6 for most workloads".

## One example job: 1M tokens in + 200K tokens out, no cache

- Kimi K3.1 Pro: 1 x $2 + 0.2 x $10 = $2 + $2 = $4.00
- Claude Opus 5.5 or 5.6: 1 x $4 + 0.2 x $20 = $4 + $4 = $8.00 (twice Kimi K3.1 Pro)
- Claude Sonnet 5.6: 1 x $2 + 0.2 x $10 = $2 + $2 = $4.00 (the same as Kimi K3.1 Pro)

With cached text (our arithmetic, not a maker's figure, cache writes left out):
- If 900K of the 1M input were cache hits: Kimi K3.1 Pro 0.1 x $2 + 0.9 x $0.20 + $2 = $2.38; Opus 0.1 x $4 + 0.9 x $0.20 + $4 = $4.58; Sonnet 5.6 0.1 x $2 + 0.9 x $0.10 + $2 = $2.29.
- A long coding session that resends 10M cached tokens and writes 200K: Kimi K3.1 Pro 10 x $0.20 + 0.2 x $10 = $4.00; Opus 10 x $0.20 + 0.2 x $20 = $6.00; Sonnet 5.6 10 x $0.10 + 0.2 x $10 = $3.00. The more you resend, the further Kimi's bill is from half of Opus's, and Sonnet 5.6, at $0.10 cached, comes to less than Kimi K3.1 Pro.

A guide, not a quote: a model that writes more tokens or takes more steps on the same job costs more.

## Moonshot AI's own coding table (Kimi K3.1 Pro model card; Opus 5.5's scores as Moonshot reports them)

| Test | What it checks (our plain words) | Kimi K3.1 Pro | Opus 5.5 |
|---|---|---|---|
| Terminal-Bench 4.0 | jobs done by typing commands | 65.7 | 66.4 |
| Terminal-Bench-Science 0.1 | science jobs done by typing commands (our reading of the name) | 38.1 | 63.3 |
| SWE-Marathon v1.1 | coding jobs that run for hours | 51.7 | 46.3 |
| BenchCAD without tools | CAD code from images (Vision2Code cases, per the card) | 72.8 | 73.0 |
| BenchCAD with tools | the same, with tools (Claude Code) | 92.7 | 96.2 |
| ProgramBench | rebuild programs from scratch; a task counts only at 95% or more | 31.5 | 65.0 |
| DeepSWE v1.1 | coding (see the card) | 75.5 | 74.2 |
| PostTrain Bench v1.2 | coding (see the card) | 36.5 | 43.8 |
| Kimi Code Bench 3.0 Long-horizon | Moonshot's in-house test | 61.2 | 58.5 |

Our count: Opus 5.5 is ahead on 6 of these 9 rows, Kimi K3.1 Pro on 3 (one of them Moonshot's in-house test). The table has no Claude Sonnet and no Opus 5.6. These are Moonshot AI's numbers; we tested nothing.

## Artificial Analysis Intelligence Index v5.1.1 (an overall score, not a coding score), checked 2026-12-31

- Claude Opus 5.6 (Max): 65.2
- Claude Sonnet 5.6 (Max): 59.3
- Kimi K3.1 Pro (Max): 43.2

## Who suits which

- Kimi K3.1 Pro: you want model files anyone can download (Kimi K3.1-Pro License, a modified MIT licence), or another model to try inside Claude Code.
- Claude Opus: rebuilding programs from scratch, where Moonshot AI's own table puts Opus 5.5 far ahead (ProgramBench 65.0 vs 31.5), and Opus 5.5 is ahead on 6 of the 9 coding rows.
- Claude Sonnet 5.6: you want Claude at the same list price as Kimi K3.1 Pro, with a higher Artificial Analysis score.

## Sources

- Kimi K3.1 Pro model card: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Moonshot AI pricing: https://platform.kimi.ai/docs/pricing/chat
- Anthropic pricing: https://platform.claude.com/docs/en/about-claude/pricing
- Anthropic models overview: https://platform.claude.com/docs/en/about-claude/models/overview
- Artificial Analysis leaderboard: https://artificialanalysis.ai/leaderboards/models
```
