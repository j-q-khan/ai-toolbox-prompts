# Claude build prompt: AI News December 2026: Amazon Ergo, the Open Coding Model on Bedrock

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether Amazon Ergo fits your work, using only Amazon's and Hugging Face's own facts as of 2026-12-21. Nothing here was run for the video.

Goal: help me decide whether Amazon Ergo is worth trying for my coding work, which way (Amazon Bedrock or my own hardware), and whether the licence fits my case.
Facts from Amazon's and Hugging Face's pages, checked 2026-12-21 (prices and previews change, so tell me to check the pages before I spend anything):
- Amazon Ergo (docs: "Ergo-1.0") launched on December 1, 2026. An open-weights model for coding and agent work, from Amazon. Weights on Hugging Face: Amazon-FMR/Ergo (MXFP4, 626 GB), Amazon-FMR/Ergo-mxfp8 (1.17 TB), Amazon-FMR/Ergo-bf16 (2.22 TB). No hardware list on the model card; Amazon names SGLang and vLLM support.
- 1.1T total parameters, 55B active per token; 1M-token context; up to 128K output tokens; text only (no images); always reasons at a fixed effort, so simple jobs use more output tokens; first-attempt accuracy trails the strongest closed models (Amazon's words).
- Amazon Bedrock prices per million tokens (input / output / cache read): Global cross-Region $1.00 / $3.00 / $0.03; US-only $1.10 / $3.30 / $0.033. Cross-Region inference only; not offered from Hong Kong, Bahrain or UAE. Turbo mode is in limited preview with no price yet.
- Coding tools Amazon names: Codex, Kiro, OpenCode, Claude Code (Claude Code on Bedrock needs a LiteLLM proxy).
- Amazon's own held-out coding test (AI SWE): Ergo 65.4, GPT-5.5 55.3, Opus 4.8 40.8, Opus 5.5 85.3. In Amazon's own table, Kimi K3.1 Pro (open weights) scores higher on DeepSWE and Terminal-Bench 4.0. These are mostly Amazon's own runs, not independent ones.
- Licence, "Amazon Ergo Open-Weights License": free of charge to use, run, deploy, copy, fine-tune, modify, publish, distribute and sell, keeping the licence with copies and following Amazon's Acceptable Use Policy. A written agreement with Amazon is needed first only if you run a Model as a Service business (third parties get model access via API or hosted endpoint and control the inputs or training data) AND your group's gross revenue is over US$20 million in any 12 months. Outside that: internal use, and the model powering features of your own product. No reconstructing the training data. Not intended for under-18s.
Steps, in order:
1. Ask me three questions, one at a time: what coding job I want a model for, whether I already use AWS (or would only run it on my own hardware), and how my business would use it (inside my own product, or selling others access to models).
2. If I only want a chat app, tell me in two sentences that this launch isn't for me, and stop.
3. If I'd use Bedrock, give me a rough monthly cost from the prices above for my volume, showing your working, and say plainly that it is an estimate.
4. If I'd run it myself, tell me plainly that the card gives only download sizes, and list what I'd need to check (GPU memory, the serving software's own docs) without guessing numbers.
5. Tell me, from the licence summary above, whether my use looks like it needs a written agreement with Amazon, and remind me to check the licence text itself (not legal advice).
Safety: don't ask for or use any API key, AWS credentials or real customer data. Don't claim Ergo is better or worse than another model; only Amazon's figures above, labelled as Amazon's.
Output: your three questions first; after my answers, the short verdict, the cost or hardware check, and the licence check.
