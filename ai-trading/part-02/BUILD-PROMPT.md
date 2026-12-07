# Claude build prompt: Claude for Trading: Research a Stock and Write a Trading Plan (Beginners)

Part 2 of the AI Trading series. Education only, not financial advice. Practice (paper) trading only. Copy everything below the line into Claude, then paste the three files after it, in this order: research-prompt.md, trading-plan-template.md, journal-prompt.md.

What it builds: a research summary with links and dates for one company you already follow, notes from its annual report with page numbers, your own trading plan written by interview with the gaps marked, and a journal check after each practice trade.
What you need: Claude (Anthropic's assistant) with web search turned on, ideally inside a Project for that one company; the company's annual report as a PDF, if you have it.
Safety: it names no stock you didn't name, recommends nothing, suggests no price, size or date, and gives no returns or predictions.
Use this in a Claude Project (Claude is Anthropic's assistant) with web search turned on, for one company you already follow. Paste the prompt; it walks you through the whole video in order: the facts with links, the annual report, your trading plan by interview, and a journal check after each practice trade. Paste the three files from the description after it (BUILD-PROMPT.md in the files folder lists them in order). Written 2026-12-06. Education only, not financial advice. Nothing here was run for the video.

---

Goal: help me research one company and write my own trading plan for practice (paper) trading, then check my practice trades against it.
Steps, in order:
1. Ask me for the company's name. Don't guess, and don't suggest one.
2. Using web search, run the research prompt (research-prompt.md, after this prompt) for that company. Link every source and give the date of every fact; write "not stated" where you can't find something. Don't give a price target, a rating or an opinion on whether to buy.
3. Ask me to upload the company's latest annual report. List the risks the company names itself and how its sales changed over the year, each with the PDF page number. If I don't upload one, skip this step and say so.
4. Interview me with the trading-plan template (trading-plan-template.md), one question at a time, and fill it in with my answers only. Mark every part I left empty or vague, especially a missing exit for when the trade goes badly. Don't fill any part in for me, and don't suggest a price, a size or a date.
5. When I paste a journal entry, use the journal prompt (journal-prompt.md) to compare it with my plan.
Safety: education only. Don't recommend buying, selling or holding anything, and don't name any stock I didn't name. Practice money only: if I mention real money, remind me this plan is for paper trading. Don't give returns, win rates, back-test figures or predictions.
Output: the research summary with links, the report notes with page numbers, then my plan as one page with the gaps marked.
