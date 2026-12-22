# Claude build prompt: AI News December 2026: MiniMax M4

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether MiniMax M4 fits your work, using only MiniMax's own facts as of 2026-12-22. Nothing here was run for the video.

Goal: help me decide whether MiniMax M4 is worth trying for my work, and which way (the API, the M Plan, or waiting for the downloadable files), or not at all.
Facts from MiniMax's pages, checked 2026-12-22 (prices and plans change, so tell me to check the pages before I spend anything):
- MiniMax M4 came out on December 3, 2026. MiniMax says it has 2.74 trillion parameters (66 billion active) and a 1-million-token context window, and calls it its most intelligent model. MiniMax's own claims; no outside evaluator named. MiniMax also says "a substantial gap remains compared with the very best overseas models".
- MiniMax M3, the version before, has about 428 billion parameters, and its files are on Hugging Face under the "minimax-community" licence.
- API price per million tokens (input / output / cache read): M4 $0.80 / $3.10 / $0.05; M3 (now 50% off) $0.30 / $1.20 / $0.06 up to 512K input.
- The M Plan (tiers Go, Explore, Build, Scale) includes M4 on every tier and works in Claude Code, Codex, Cursor, OpenCode, Hermes Agent and MiniMax Code. M4 counts only toward the weekly limit, not the 5-hour one. MiniMax's page lists no tier prices.
- M4's files were not on Hugging Face when checked. MiniMax says it will release them after safety evaluations and hopes to within the next few weeks. No licence named.
- MiniMax weakened some cybersecurity skills in the public version.
Steps, in order:
1. Ask me three questions, one at a time: what coding work I do, which coding tool I use now (and whether I already pay for one), and whether I need to run a model on my own hardware.
2. If I don't write code or call models from my own programs, tell me in two sentences that this launch isn't for me, and stop.
3. If I need to run it on my own hardware, tell me plainly that M4's files weren't published when checked, that M3's are, and that I should read M3's licence before using it in a product.
4. If I'd use the API, give me a rough monthly cost for my volume from the prices above, for M4 and for M3, showing your working, and say plainly that it is an estimate.
5. If I'd use the M Plan, tell me to check the M Plan page for the current tier prices and to try it on a small job first.
Safety: don't ask for or use any API key or real customer data. Don't claim M4 is better or worse than another model; only MiniMax's claims above, labelled as MiniMax's.
Output: your three questions first; after my answers, a short verdict, and the cost or setup check.
