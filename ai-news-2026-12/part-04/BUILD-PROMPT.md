# Claude build prompt: AI News December 2026: Mistral 5 Nano and Flash, Open Models You Can Download

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether Mistral 5 Nano or Flash fits your work, using only Mistral's and Hugging Face's own facts as of 2026-12-21. Nothing here was run for the video.

Goal: help me decide whether Mistral 5 Nano or Flash is worth trying for my work, which way (Mistral's API or my own hardware), and whether the licence fits my case.
Facts from Mistral's and Hugging Face's pages, checked 2026-12-21 (prices and previews change, so tell me to check the pages before I spend anything):
- Mistral 5 Nano and Flash were announced on December 17, 2026, as preview releases. Open weights on Hugging Face: mistralai/NemoChonk-Nano-95B-A7B-Preview and mistralai/NemoChonk-Flash-422B-A24B-Preview.
- Nano: 95B total parameters, about 7B active. Flash: 422B total, about 24B active. Both have a 1 million-token context window.
- Hardware on the model cards: Nano "1x H100 or 1x H200 (FP8)", files about 63 GB; Flash "8xH100, 4xH200, 2xB200 or 2xB300". Smaller versions made by other people are linked from the Hugging Face pages; they are not Mistral's own.
- API prices per million tokens (input / cached input / output): Nano $0.105 / $0.0125 / $0.30; Flash $0.21 / $0.025 / $0.60.
- Mistral's own coding test (200 held-out merged pull requests): Flash 77%, Mistral Large 4 60%. Mistral says Nano beats Large 4 while running over 15x faster. These are Mistral's figures, not independent ones.
- Licence, "Mistral 5 Ecosystem Open-Weight License": free of charge to use, modify, run, further train and sell, keeping the notice. A commercial licence from Mistral is needed first if the licensee's group earns over 1 billion US dollars in any 12 months, or runs a "Model as a Service" business (giving third parties access to the model where they meaningfully control inputs, parameters or training data). Not a service: end-user products with the model embedded in specific features. Exempt: temporary internal testing, evaluation or benchmarking not shared with third parties.
Steps, in order:
1. Ask me three questions, one at a time: what job I want a model for, what hardware I have (or whether I'd only use an API), and how my business would use it (inside my own app's features, or giving others access to the model).
2. If I have no server-class GPU and only use a chat app, tell me in two sentences that this launch isn't for me yet, and stop.
3. If I'd use the API, give me a rough monthly cost from the prices above for my volume, showing your working, and say plainly that it is an estimate.
4. If I'd run it myself, compare my hardware with the model-card lines above and say plainly whether it fits; don't guess at the sizes of smaller versions, tell me to check each one's page.
5. Tell me, from the licence summary above, whether my use looks like it needs Mistral's commercial licence, and remind me to check the licence text itself (not legal advice).
Safety: don't ask for or use any API key or real customer data. Don't claim either model is better or worse than another; only Mistral's figures above, labelled as Mistral's.
Output: your three questions first; after my answers, the short verdict, the cost or hardware check, and the licence check.
