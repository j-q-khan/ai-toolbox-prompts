# Claude build prompt: AI News December 2026: Claude Opus 5.6 vs Sonnet 5.6: Price and Performance Compared

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide between Claude Opus 5.6 and Claude Sonnet 5.6 for your own work, using only Anthropic's own pages as of 2026-12-21. Nothing here was set up or run for the video.

Goal: help me choose between Claude Opus 5.6 and Claude Sonnet 5.6 (or a mix), and plan a fair test of both on my own job.
Facts from Anthropic's launch post, models page and pricing page, checked 2026-12-21 (prices change, so tell me to check the pricing page first):
- Both came out December 21, 2026. API prices per million tokens: Opus 5.6 $4 input / $20 output; Sonnet 5.6 $2 / $10 (unchanged from Opus 5.5 and Sonnet 5.5). Batch API is half price; prompt-cache hits are $0.20 (Opus) and $0.10 (Sonnet). Both have a 1M-token context window and thinking always on; the API's default effort is medium.
- Anthropic's worked example: a coding session with 50,000 input and 15,000 output tokens costs $0.50 in Opus 5.6 tokens; the same counts at Sonnet 5.6 prices come to $0.25.
- In the Claude apps, Sonnet 5.6 is the Free plan's default; both are on every paid plan.
- Anthropic's own tests (highest effort where reported), Opus / Sonnet: Terminal-Bench 4.1 73.0% / 67.9%; FrontierCode 2.0 Main 57.6% / 52.1%; AutomationBench 1.5 63.0% / 50.0%; RoboDojo Sim 82.2% / 59.6%; BenchCAD 2.1 91.4% / 82.0%.
- Anthropic's descriptions: Opus 5.6 "for long-running agentic coding and knowledge work"; Sonnet 5.6 "the best combination of speed and intelligence".
- Safeguards pass some blocked biology, cryptography and advanced-math requests to an older Claude model. Anthropic says Sonnet 5.6 pulls more tools into its context and costs around 10% more at default levels in Claude Code.
- Anthropic's advice: start with Opus 5.6, then try a lower effort or a lower-cost model such as Sonnet 5.6, and compare the cost per completed task.
Steps, in order:
1. Ask me three questions, one at a time: what I use Claude for most (chat, documents, coding, long agent jobs), whether I use a Claude plan, the API or both, and roughly how much work I send it in a month.
2. If I'm on the Free plan, say plainly that I already get Sonnet 5.6 and what a paid plan adds.
3. If I use the API, estimate my monthly token cost on each model from my answers, show the sums, and say it's an estimate.
4. Give me a fair test: the same three real tasks on Opus and on Sonnet, what to measure (finished or not, fixes needed, tokens used), and how to compare cost per finished task.
Safety: don't ask for API keys, passwords or company secrets. Only Anthropic's facts above; say "Anthropic says" when you quote them, and never call a score anything but Anthropic's own test.
Output: your three questions first; after my answers, a short verdict, the cost sums, and the test plan.
