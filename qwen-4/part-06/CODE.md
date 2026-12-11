# Full code: Qwen vs Claude: Qwen 4 Max, Opus 5.5, Gemma 4 and Kimi

This video's files, written from promptfoo's and OpenRouter's docs (checked 2026-12-11), not run. Use a fresh OpenRouter key with a small amount of credits, keep it in `.env`, and never commit it.

### 1. promptfooconfig.yaml
```
# Qwen vs Claude vs Gemma on your own prompts, through one OpenRouter key.
# Written from promptfoo's and OpenRouter's docs, checked 2026-12-11. Not run for the video.
# The key comes from the OPENROUTER_API_KEY environment variable (or a .env file in this folder).
# Every run bills your OpenRouter key per token: keep the tests few and max_tokens low.
description: Qwen vs Claude vs Gemma, same prompts

prompts:
  - '{{question}}'

providers:
  - id: openrouter:qwen/qwen4-max
    label: Qwen4-Max
    config:
      apiKeyEnvar: OPENROUTER_API_KEY
      max_tokens: 1000
  - id: openrouter:qwen/qwen4-35b-a3b
    label: Qwen4-35B-A3B (open)
    config:
      apiKeyEnvar: OPENROUTER_API_KEY
      max_tokens: 1000
  - id: openrouter:anthropic/claude-opus-5.5
    label: Claude Opus 5.5
    config:
      apiKeyEnvar: OPENROUTER_API_KEY
      max_tokens: 1000
  - id: openrouter:google/gemma-4-31b-it
    label: Gemma 4 31B
    config:
      apiKeyEnvar: OPENROUTER_API_KEY
      max_tokens: 1000
  # To add Kimi, remove the # from the five lines below.
  # - id: openrouter:moonshotai/kimi-k3.1-pro
  #   label: Kimi K3.1 Pro
  #   config:
  #     apiKeyEnvar: OPENROUTER_API_KEY
  #     max_tokens: 1000

tests:
  - vars:
      question: In two short sentences, explain what an API key is to someone who has never used one.
    assert:
      - type: icontains
        value: key
  - vars:
      question: Write a Python function called largest that returns the biggest number in a list without using max().
    assert:
      - type: contains
        value: def largest
```

### 2. .env.example
```
# Copy this file to .env in the same folder, then replace the placeholder with your own OpenRouter key.
# Never commit .env. promptfoo loads .env from the folder you run it in.
OPENROUTER_API_KEY=YOUR_OPENROUTER_KEY
```

### 3. qwen-vs-claude-price-sheet.md
```
# Qwen vs Claude, Gemma and Kimi: price sheet (checked 2026-12-11)

Prices change. Check each maker's page before you rely on them. Per million tokens: "send" is what you send in, "writes" is what the model writes back.

| Model | Send | Writes | Whose price | Can you download it? | Licence |
|---|---|---|---|---|---|
| Qwen4-Max | $1.50 | $4.50 | Qwen Cloud (Singapore, International) | No | Closed |
| Qwen4-35B-A3B (the open Qwen 4) | $0.06 | $0.36 | Qwen Cloud (Singapore, International) | Yes | Apache 2.0 |
| Claude Opus 5.5 | $4 | $20 | Anthropic | No | Closed |
| Claude Sonnet 5.5 | $2 | $10 | Anthropic | No | Closed |
| Claude Haiku 5.5 (prompts up to 100,000 tokens) | $0.10 | $0.50 | Anthropic | No | Closed |
| Kimi K3.1 Pro | $2 | $10 | Qwen Cloud (Kimi's own table didn't load) | Yes | Kimi K3.1-Pro License |
| Gemma 4 31B | $0.20 | $0.40 | OpenRouter's price (Google's own not checked) | Yes | Apache 2.0 |

Kimi K3.1-Pro License, section 2, in short: a Model as a Service business whose revenue is over 20 million US dollars in any 12 months in a row needs a separate agreement with Moonshot AI first. Read the full licence before any business use.

Claude Pro (the chat plan) was $20 a month billed monthly, or $17 a month billed yearly ($200 up front).

## One leaderboard, when we checked on 2026-12-11

Artificial Analysis Intelligence Index (their index, not ours; the page shows no index date):
- Claude Opus 5.5 (Max, Default Fallback): 59
- Claude Sonnet 5.5 (Max): 55
- Kimi K3.1 Pro: 47 (the page: "the highest-ranked open weights model")
- Qwen4 Max: 43
- Claude Haiku 5.5 (Max): 37
- Qwen4 35B A3B (Xhigh): 25

## Sources
- Qwen Cloud prices: https://docs.qwencloud.com/developer-guides/getting-started/model-prices
- Anthropic prices: https://platform.claude.com/docs/en/about-claude/pricing
- Claude plans: https://claude.com/pricing
- Gemma 4: https://gemma.ai/models/gemma-4/
- Kimi K3.1 Pro licence: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Artificial Analysis: https://artificialanalysis.ai/leaderboards/models
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
```
