# Full code: AI News December 2026: Mistral 5 Nano and Flash, Open Models You Can Download

The is-it-for-me checklist for Mistral 5 Nano and Flash, written from Mistral's launch post, the Hugging Face model cards and the licence file (checked 2026-12-21). Nothing here was run for this video.

### mistral-5-is-it-for-me.md
```
# Mistral 5 Nano and Flash: is it for me? (facts checked 2026-12-21, Mistral's and Hugging Face's pages only)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What they are
- [ ] Mistral 5 Nano and Flash, announced December 17, 2026, as PREVIEW releases ("more improvement coming soon", Mistral).
- [ ] Nano: 95B parameters, about 7B active. Flash: 422B, about 24B active. 1 million-token context.
- [ ] Official Hugging Face repos: mistralai/NemoChonk-Nano-95B-A7B-Preview and mistralai/NemoChonk-Flash-422B-A24B-Preview.

## I want to run one on my own hardware
- [ ] Nano's model card lists "1x H100 or 1x H200 (FP8)". The files total about 63 GB.
- [ ] Flash's model card lists "8xH100, 4xH200, 2xB200 or 2xB300".
- [ ] A normal laptop is far below either line. Smaller versions on Hugging Face are made by other people, not Mistral: check who made one, its size and its licence before you download.

## I want to call it through an API
- [ ] Mistral's prices per million tokens (input / cached input / output), were, when checked 2026-12-21: Nano $0.105 / $0.0125 / $0.30; Flash $0.21 / $0.025 / $0.60. Check https://mistral.ai/news/mistral-5/ and docs.mistral.ai before you spend.
- [ ] Test with made-up data first, and compare quality, speed and cost on your own job before switching anything that matters.

## The licence (Mistral 5 Ecosystem Open-Weight License)
- [ ] Allowed, free of charge: use, copy, modify, publish, distribute, sell, run, deploy and further train it, keeping Mistral's notice.
- [ ] Need Mistral's commercial licence first: your company group earns over 1 billion US dollars in any 12 months, OR you run a "Model as a Service" business (others get access to the model and control its inputs, parameters or training data).
- [ ] Not a service, by the licence's words: the model embedded in specific features of your own end-user product.
- [ ] Always allowed: temporary internal testing, evaluation or benchmarking not shared with others.
- [ ] Not legal advice: check the licence text for your case: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md

## Benchmarks
- [ ] Mistral's own coding test: Flash 77%, Mistral Large 4 60% (200 merged pull requests). Mistral's figures, not independent ones.

Sources: mistral.ai/news/mistral-5/ ; huggingface.co/collections/mistralai/mistral-5 ; huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview ; huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
```
