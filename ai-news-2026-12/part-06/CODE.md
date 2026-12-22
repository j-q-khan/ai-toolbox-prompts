# Full code: AI News December 2026: Amazon Ergo, the Open Coding Model on Bedrock

The is-it-for-me checklist for Amazon Ergo, written from Amazon's launch post, the AWS Ergo page, the Bedrock model card, the Hugging Face model card and the licence file (checked 2026-12-21). Nothing here was run for this video.

### amazon-ergo-is-it-for-me.md
```
# Amazon Ergo: is it for me? (facts checked 2026-12-21, Amazon's and Hugging Face's pages only)

## What it is
- [ ] Amazon Ergo ("Ergo-1.0" in Amazon's docs), launched December 1, 2026: Amazon's open-weights model for coding and agent work.
- [ ] 1.1T parameters, 55B active per token. 1M-token context, up to 128K output tokens. Text only.
- [ ] Built for developers and AI engineers. Chat app only? Not for you.

## I'd use it on Amazon Bedrock
- [ ] Prices per million tokens (input / output / cache read), were, when checked 2026-12-21: Global cross-Region $1.00 / $3.00 / $0.03; US-only $1.10 / $3.30 / $0.033. Check https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html before you spend.
- [ ] Cross-Region inference only (no in-Region option). Not offered from Hong Kong, Bahrain or UAE.
- [ ] Coding tools Amazon names: Codex, Kiro, OpenCode, Claude Code (Claude Code on Bedrock needs a LiteLLM proxy).
- [ ] Test with made-up data first.

## I'd run the weights myself
- [ ] Hugging Face: Amazon-FMR/Ergo (MXFP4, 626 GB), Amazon-FMR/Ergo-mxfp8 (1.17 TB), Amazon-FMR/Ergo-bf16 (2.22 TB).
- [ ] No hardware list, only download sizes. Amazon names SGLang and vLLM; check their docs before you rent anything.

## The licence (Amazon Ergo Open-Weights License)
- [ ] Free of charge: use, fine-tune, modify, share and sell, keeping the licence with copies.
- [ ] Follow the Acceptable Use Policy. Not intended for under-18s.
- [ ] Written agreement with Amazon first ONLY if you sell others model access (Model as a Service) AND your group earns over US$20 million in any 12 months. Internal use and your own product's features are fine.
- [ ] No attempts to reconstruct the training data.
- [ ] Not legal advice: check the licence text for your case: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md

## Limits Amazon states
- [ ] Text only: no images, screenshots or diagrams.
- [ ] Always reasons at a fixed effort, so simple jobs use more output tokens.
- [ ] First try trails the strongest closed models: let the agent test its own changes, and review before you merge.

## Benchmarks
- [ ] Amazon's own test (AI SWE): Ergo 65.4, GPT-5.5 55.3, Opus 4.8 40.8, Opus 5.5 85.3. Kimi K3.1 Pro beats Ergo on DeepSWE and Terminal-Bench 4.0 in Amazon's table.

Sources: aboutamazon.com/amazon-ergo ; docs.aws.amazon.com/bedrock (Ergo-1.0 model card) ; huggingface.co/Amazon-FMR/Ergo
```
