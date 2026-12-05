# Claude build prompt: Free LLM API: What FreeLLMAPI Does, and the Free Tiers Behind It

Part 2 of the Claude Code Free series. Copy everything below the line into Claude Code.

---

Paste this into Claude Code in an empty test folder. It builds this video's free-tier table again from each company's own pages, with today's date, and writes one file only after you say yes. It installs nothing, signs up for nothing and never asks for a key. Written 2026-12-05. Nothing here was run for the video.

Goal: a dated table of five free LLM API offers (Google Gemini API, OpenRouter :free models, Groq, Cerebras, NVIDIA NIM), each in the company's own words, with the catch and the page it came from.
Steps, in order:
1. Tell me the full path of the current folder. If it holds anything that isn't mine to test with, stop and ask me before going on.
2. Fetch these pages, and nothing else: https://aistudio.google.com/docs/pricing ; https://openrouter.ai/docs/api/reference/limits ; https://openrouter.ai/docs/guides/routing/model-variants/free ; https://console.groq.com/docs/rate-limits ; https://console.groq.com/docs/billing-faqs ; https://inference-docs.cerebras.ai/support/rate-limits ; https://docs.api.nvidia.com/nim/docs/product
3. For each company, quote exactly: what the page calls free, the limits it states, what you need first (a card, credits, a program), and any line about what happens to what you send. If a page doesn't say something, write "not stated on this page". Never fill a gap from memory or another site.
4. Show me the table as markdown, with columns Company, What's free (their words), Limits (their words), The catch, Source URL, and today's date in the heading. Wait for my yes.
5. After my yes, write it to free-tier-table.md in this folder, and don't overwrite an existing file: if one exists, show me the differences and stop.
Safety: don't install anything, don't sign up or sign in anywhere, don't ask me for any key, don't run any other network command, and don't change any file outside this folder. Don't install or run FreeLLMAPI or any router.
Output: the file you wrote and the three lines whose numbers changed most since 2026-12-05, if any.
