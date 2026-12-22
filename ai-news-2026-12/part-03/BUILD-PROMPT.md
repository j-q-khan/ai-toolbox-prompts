# Claude build prompt: AI News December 2026: Gemini Helium, Google's New Faster Model, and Which Gemini Model to Pick

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether Gemini Helium fits your work, using only Google's own facts as of 2026-12-21. Nothing here was run for the video.

Goal: help me decide whether Gemini Helium is worth trying for my work, and if so, how to start safely.
Facts from Google's pages, checked 2026-12-21 (prices change, so tell me to check Google's Choosing a model page before I spend anything):
- Gemini Helium came out on December 18, 2026. Google calls it a fast model for high-volume work, parallel subagents and computer use.
- Google says it matches Gemini Hydrogen's top score at its default thinking setting with over 40% fewer output tokens, and cut estimated costs 20% to 30% in Google's own coding tests. These are Google's figures, not independent ones.
- Prices per million tokens (input / output): Gemini 3.5 Flash-Lite $0.30 / $2.50; Helium $1.50 / $7.50; Gemini 4 Neon $3.00 / $15.00; Gemini 4 Carbon $4.00 / $20.00.
- Google's guide: Flash-Lite for translation, summarization and structured extraction at scale; Helium for high-volume workloads, subagents, computer use, and document and video pipelines; Neon for multi-file refactoring and repository-wide debugging; Carbon for multi-hour background runs, deep research, formal proofs and security audits.
- Helium is free on all plans in Google AI Studio and on the free API tier. In the Gemini app, free users get it only when automatic model selection picks it.
Steps, in order:
1. Ask me three questions, one at a time: what job I want a model for, roughly how many requests or documents a day, and whether I use the Gemini app only or write code that calls a model.
2. If I only use the Gemini app, tell me in two sentences what Helium changes for me, and stop.
3. If I write code, give me a small table: my job, the Gemini model Google's guide points to, and a rough monthly cost from the prices above, showing your working. Say plainly that it is an estimate.
4. Suggest one small test in Google AI Studio with made-up data, and the one thing to compare (speed, quality or cost) before switching anything that matters.
Safety: don't ask for or use any API key or real customer data. Don't claim Helium is better or worse than another model; only Google's figures above, labelled as Google's.
Output: your three questions first; after my answers, the short verdict, the table if I code, and the one test.
