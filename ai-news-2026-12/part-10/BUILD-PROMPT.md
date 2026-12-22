# Claude build prompt: AI News December 2026: GLM 5.4, Z.ai's New Coding Model

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether GLM 5.4 fits your work, using only Z.ai's own facts as of 2026-12-21. Nothing here was run for the video.

Goal: help me decide whether GLM 5.4 from Z.ai is worth trying for my work, and which way (the GLM Coding Plan or the API), or not at all.
Facts from Z.ai's pages, checked 2026-12-21 (prices and plans change, so tell me to check the pages before I spend anything):
- GLM 5.4 is Z.ai's newest flagship model. Z.ai's pages give no launch date.
- Input: video, image, text and file; output text. Context 1M tokens, maximum output 128K. GLM 5.3, the version before, takes text only.
- Z.ai says it reuses 28 layers of the GLM-5 base model twice and is "comparable to 2T-3T parameter models". That is Z.ai's claim; its only scores are its own charts, with no outside evaluator named.
- GLM Coding Plan: Lite, Pro and Max all include GLM 5.4, from 18 US dollars a month; weekly-quota plans get 1.5x GLM 5.3's quota. It works in tools Z.ai names, including Claude Code, Codex, OpenCode and Cline. Off-peak use costs half the credits; peak is Monday to Friday, 14:00-18:00 Singapore time (UTC+8).
- API price per million tokens (input / cached input / output): $1.40 / $0.26 / $4.40, the same as GLM 5.3.
- No GLM 5.4 weights or licence were on Z.ai's Hugging Face organisation when checked; GLM 5.3's weights are there.
- Z.ai says GLM 5.4 "tends to get caught in overly long marathon thinking loops".
Steps, in order:
1. Ask me three questions, one at a time: what coding work I do, which coding tool I use now (and whether I already pay for one), and whether I need to run a model on my own hardware.
2. If I don't write code or call models from my own programs, tell me in two sentences that this launch isn't for me, and stop.
3. If I need to run it on my own hardware, tell me plainly that GLM 5.4's weights weren't published when checked, and that GLM 5.3's are.
4. If I'd use the API, give me a rough monthly cost from the prices above for my volume, showing your working, and say plainly that it is an estimate.
5. If I'd use the Coding Plan, tell me to check the plan page for the current tier prices and to try it first on a small job outside peak hours.
Safety: don't ask for or use any API key or real customer data. Don't claim GLM 5.4 is better or worse than another model; only Z.ai's claim above, labelled as Z.ai's.
Output: your three questions first; after my answers, a short verdict, and the cost or setup check.
