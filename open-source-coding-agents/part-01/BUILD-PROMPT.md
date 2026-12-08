# Claude build prompt: OpenCode Go vs Zen (Now Console): Which OpenCode Plan Costs Less?

Part 1 of the Open-Source Coding Agents series. This has Claude Code (Anthropic's coding tool) build you a small OpenCode plan calculator: one HTML page you open in your browser, where you paste in OpenCode's plan prices and limits with their "checked on" dates, type how many hours a week you code and which models, and see whether Go, Go Plus or pay as you go (OpenCode Console) looks like the better fit, clearly marked as an estimate. It makes no web calls and needs no account or key. Written 2026-12-08 from OpenCode's own pages; nothing here was run for the video. Prices and limits change: check each page and paste today's numbers before you trust a result. Copy everything between the two lines into Claude Code, in an empty folder.

---

Build me an OpenCode plan calculator as a single file named opencode-plans.html, with plain HTML, CSS and JavaScript in that one file, no libraries, no build step and no network requests. I'll open it by double-clicking it.

What it does:
1. A plans table I can edit on the page, saved in the browser's localStorage so it survives a reload, with a "Reset to the checked numbers" button. Start with these rows, all checked on 2026-12-08 at https://opencode.ai/docs/console/go/ : Go, 10 dollars a month; Go Plus, 40 dollars a month; Go Teams, 20 dollars per member a month with a 2-member minimum.
2. A models table I can edit the same way. Each row has: model name, Go monthly limit in dollars, Go Plus monthly limit in dollars, pay-as-you-go input price and output price in dollars per 1 million tokens (blank means not listed), the date checked and the source URL as a link. Start with these rows, checked on 2026-12-08 (limits from https://opencode.ai/console/go , prices from https://opencode.ai/console/models ):
   - Kimi K3: Go 15, Go Plus 60; pay as you go 3.00 in, 15.00 out.
   - DeepSeek V4 Pro: Go 15, Go Plus 60; pay as you go 1.74 in, 3.48 out.
   - GLM-5.3: Go 200, Go Plus 400; pay as you go 0.56 in, 1.76 out.
   - Claude Haiku 5.5: Go 15, Go Plus 60; pay as you go 0.10 in, 0.50 out.
   - Claude Sonnet 5.5: not on Go (leave the Go limits blank); pay as you go 2.00 in, 10.00 out.
   - Claude Opus 5.5: not on Go; pay as you go 4.00 in, 20.00 out.
3. Inputs: hours I code a week (default 10), the model I use most (a dropdown from the models table), and how many million input tokens and output tokens I use per hour of coding (defaults 1 and 0.1, with a note: "Your own usage history shows this. These defaults are guesses, not OpenCode's numbers.").
4. Output, for that model:
   - Pay as you go: a month of 4.33 weeks, so monthly dollars = hours a week times 4.33 times (input millions times input price plus output millions times output price). Add the processing fee of 4.6 percent plus 0.31 dollars, once, as if I bought exactly that much credit in one purchase. If the price is blank, say "Not listed on the pricing page".
   - Go and Go Plus: if the model has no Go limit, say "Not on Go's model list". Otherwise show the monthly limit and the share of it my monthly use would take, treating my pay-as-you-go dollars as the usage measure, and flag it when the share is over 100 percent ("You would run past the monthly limit; Extra Usage spends your credits after that"). Also show the 5-hour rule (20 percent of the monthly allowance) and the weekly rule (50 percent, resets Monday 00:00 UTC) as plain text.
   - A one-line suggestion: the cheapest option that covers my month, and the words "Estimate only: Go counts usage at Go's own token prices, which may differ from pay-as-you-go prices."
5. A footer: "Prices and limits change. These are the numbers pasted in, not live prices. Check https://opencode.ai/docs/console/go/ and https://opencode.ai/console/models before you pay. Both services are optional: OpenCode also works with your own provider keys."

Keep it readable on a phone, with large text. Don't invent prices or limits for blank cells, and don't add models I didn't list. When it's built, tell me how to open it, then show me the result for 10 hours a week on DeepSeek V4 Pro with the default token numbers, so I can check the sums by hand.

---
