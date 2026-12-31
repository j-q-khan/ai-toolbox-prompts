# Full code: Kimi vs ChatGPT: K3.1 Pro vs GPT-6.3 Astra on Cost and Quality

This video's file, written from the pages in Sources (checked 2026-12-31), not run. To save it yourself: on Windows, open Notepad, paste it, choose File, Save As, set "Save as type" to "All files" and name it kimi-k3-1-pro-vs-gpt-6-3-astra-cost.md (or copy it, open PowerShell and run: Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\kimi-k3-1-pro-vs-gpt-6-3-astra-cost.md"); on a Mac, open TextEdit, choose Format, Make Plain Text, paste it and save it as kimi-k3-1-pro-vs-gpt-6-3-astra-cost.md in Documents (or copy it, open Terminal and run: pbpaste | tee ~/Documents/kimi-k3-1-pro-vs-gpt-6-3-astra-cost.md).

### 1. kimi-k3-1-pro-vs-gpt-6-3-astra-cost.md
```
# Kimi K3.1 Pro vs GPT-6.3 Astra: cost and quality (checked 2026-12-31)

Prices change. Check each maker's page before you rely on them. These are API prices (what apps and tools pay to call a model), not the price of a ChatGPT subscription. Prices are per 1 million tokens (a token is a small piece of text, often part of a word). "In" is what you send; "out" is what the model writes; "cached" is text the model has already seen in recent requests, sent again.

## Prices per 1M tokens (list prices, pay per token)

| Model | In | Cached in | Out | Whose price |
|---|---|---|---|---|
| Kimi K3.1 Pro | $2.00 | $0.20 | $10.00 | Moonshot AI; one rate across its 1,048,576-token window (cache writes: 5 min $2.00, 1 h $4.00) |
| GPT-6.3 Astra, up to 272K tokens in | $8 | $0.40 | $40 | OpenAI (cache writes: 30 min $10) |
| GPT-6.3 Astra, over 272K tokens in (whole request) | $16 | $0.80 | $60 | OpenAI: "Above 272,000 input tokens, long-context rates apply to the entire request." |
| GPT-6.2 Sol, up to 272K tokens in | $2 | $0.10 | $10 | OpenAI |
| GPT-6.2 Sol, over 272K tokens in (whole request) | $4 | | $15 | OpenAI: "input and cache rates double and output costs 1.5 times the short-context rate for the full request" |
| Claude Sonnet 5.6 | $2 | $0.10 (cache hits) | $10 | Anthropic (full 1M window at standard pricing) |
| Kimi K3.2 Flash (for comparison) | $0.30 | $0.006 | $1.20 | Moonshot AI (Artificial Analysis calls it "very verbose": 297k output tokens per task against 79.8k for K3.1 Pro) |

Batch (requests sent in bulk, answers later): OpenAI "Batch costs half the Standard rate"; Moonshot bills kimi-k3.1-pro batch "at 60% of the standard price". There are no free Kimi API models, and Moonshot asks for a $1 minimum top-up.

## Two example jobs (list prices, no cache; our arithmetic)

Long job, 1M tokens in + 200K tokens out in total, sent as requests of over 272K tokens in each, so OpenAI's long rates apply to every request (one GPT-6.3 Astra or GPT-6.2 Sol request takes at most 922,000 tokens in and 128,000 out, so this is several requests, for example 3 of about 333K in and 67K out):
- Kimi K3.1 Pro: 1 x $2 + 0.2 x $10 = $2 + $2 = $4.00
- GPT-6.3 Astra: 1 x $16 + 0.2 x $60 = $16 + $12 = $28.00 (7 times Kimi K3.1 Pro)
- GPT-6.2 Sol: 1 x $4 + 0.2 x $15 = $4 + $3 = $7.00
- Claude Sonnet 5.6: 1 x $2 + 0.2 x $10 = $4.00
- Kimi K3.2 Flash: 1 x $0.30 + 0.2 x $1.20 = $0.54 (only if it writes the same amount, which Artificial Analysis's figures suggest it won't)

Shorter job, 200K tokens in + 40K tokens out (under 272K):
- Kimi K3.1 Pro: 0.2 x $2 + 0.04 x $10 = $0.40 + $0.40 = $0.80
- GPT-6.3 Astra: 0.2 x $8 + 0.04 x $40 = $1.60 + $1.60 = $3.20 (4 times Kimi K3.1 Pro)
- GPT-6.2 Sol: 0.2 x $2 + 0.04 x $10 = $0.80

As batch (our arithmetic): the long job is $2.40 on Kimi K3.1 Pro (60% of $4.00) and $14.00 on GPT-6.3 Astra (OpenAI's batch long rate, $8 in and $30 out per 1M, on https://developers.openai.com/api/docs/pricing: 1 x $8 + 0.2 x $30). The same job split into requests under 272K tokens in would be $16.00 on GPT-6.3 Astra (1 x $8 + 0.2 x $40).

A guide, not a quote: a model that writes more tokens or takes more steps on the same job costs more.

## Artificial Analysis Intelligence Index v5.1.1 (one overall score), checked 2026-12-31

- GPT-6.3 Astra (Max): 61.5
- Claude Sonnet 5.6 (Max): 59.3
- GPT-6.2 Sol (Max): 53.8
- Kimi K3.1 Pro (Max): 43.2

## Moonshot AI's own table (Kimi K3.1 Pro model card): Kimi K3.1 Pro vs the older GPT-6 Astra

The card compares the older GPT-6 Astra (its column: "GPT-6 Astra (max, w/ fallback)"), not GPT-6.3 Astra. Our count of the rows with a score for both:

| Section of the card | Kimi K3.1 Pro ahead | GPT-6 Astra ahead | Tie |
|---|---|---|---|
| Agentic (jobs done with tools) | 18 | 4 | 1 |
| Coding | 3 | 5 | 0 |
| Reasoning, Knowledge and Multimodal (no tools) | 1 | 8 | 0 |
| Cyber Security | 0 | 2 | 0 |
| All 42 rows | 22 | 19 | 1 |

Examples:
- HLE-Full with tools (hard exam questions): Kimi K3.1 Pro 70.0, GPT-6 Astra 57.2
- HLE-Diamond without tools: Kimi K3.1 Pro 39.4, GPT-6 Astra 65.8
- Terminal-Bench 4.0 (jobs done by typing commands): Kimi K3.1 Pro 65.7, GPT-6 Astra 58.2
- ProgramBench (rebuild programs from scratch): Kimi K3.1 Pro 31.5, GPT-6 Astra 50.0
- Kimi Hallu Bench Hard with tools (Moonshot's in-house test of made-up answers, lower is better): Kimi K3.1 Pro 8.3, GPT-6 Astra 5.5; without tools 5.4 and 4.2

These are Moonshot AI's numbers; we tested nothing.

## Who suits which

- Kimi K3.1 Pro: jobs done with tools, long inputs you'll check anyway (one rate across its 1M window), or when you want model files anyone can download (Kimi K3.1-Pro License).
- GPT-6.3 Astra: coding, hard questions without tools, and work where a mistake costs more than the bill; it's also in the ChatGPT app ("rolling out today in ChatGPT, Codex, and the API", December 11, 2026).
- GPT-6.2 Sol: OpenAI at Kimi K3.1 Pro's list price on requests under 272K input tokens.
- Claude Sonnet 5.6: Kimi K3.1 Pro's list price with a higher Artificial Analysis score.

## Sources

- Kimi K3.1 Pro model card: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Moonshot AI pricing: https://platform.kimi.ai/docs/pricing/chat
- GPT-6.3 Astra: https://developers.openai.com/api/docs/models/gpt-6.3-astra
- GPT-6.2 Sol: https://developers.openai.com/api/docs/models/gpt-6.2-sol
- GPT-6.3 Astra in ChatGPT: https://learn.chatgpt.com/docs/whats-new/gpt-63-astra
- Anthropic pricing: https://platform.claude.com/docs/en/about-claude/pricing
- Artificial Analysis leaderboard: https://artificialanalysis.ai/leaderboards/models
- OpenAI pricing (batch and long-context rates): https://developers.openai.com/api/docs/pricing
```
