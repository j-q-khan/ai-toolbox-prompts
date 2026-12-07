# Claude build prompt: Seedance 2.5 Free vs Paid: What One AI Video Really Costs

Part 2 of the Seedance series. This has Claude Code (Anthropic's coding tool) build you a small Seedance cost calculator: one HTML page you open in your browser, where you type a clip's length in seconds and its resolution and see what it costs on Dreamina credits, Runway, fal and BytePlus, from rates you paste in, each with its "checked on" date. It makes no web calls and needs no account or key. Written 2026-12-07 from Dreamina's, Runway's, fal's and BytePlus's own pricing pages; nothing here was run or generated for the video. Prices change: check each page and paste today's rates before you trust a number. Copy everything between the two lines into Claude Code, in an empty folder.

---

Build me a Seedance video cost calculator as a single file named seedance-cost.html, with plain HTML, CSS and JavaScript in that one file, no libraries, no build step and no network requests. I'll open it by double-clicking it.

What it does:
1. Inputs: clip length in seconds (a whole number from 1 to 30, default 5) and resolution (480p, 720p, 1080p or 4K, default 480p).
2. A rates table I can edit on the page, saved in the browser's localStorage so it survives a reload, with a "Reset to the checked rates" button. Each row has: venue, what the rate is, the rate for each resolution (blank means not listed), the date it was checked, and the source URL as a link. Start with these rows, all checked on 2026-12-07:
   - Dreamina (credits per second, Seedance 2.5): 720p 37; 480p, 1080p and 4K blank. Source https://dreamina.capcut.com/seedance/seedance-price
   - Dreamina plan (dollars per credit): Basic, USD 15 for 1,575 credits (US monthly reference price, reviewed 2026-11-17). Source https://dreamina.capcut.com/pricing/dreamina-price
   - Runway API (credits per second, 1 credit = $0.01, minimum 80 credits per generation): 480p 20, 720p 30, 1080p 68, 4K 110. Source https://dev.runwayml.com/learn/seedance-2-5-api
   - fal (dollars per second, roughly): 480p 0.2205, 720p 0.4730, 1080p 1.164, 4K 1.840. Source https://fal.ai/models/bytedance/seedance-2.5/text-to-video
   - BytePlus ModelArk (the page's own 5-second estimates, 16:9, no video input): 480p 0.514, 720p 1.156, 1080p 2.843, 4K 4.568; scale them by seconds divided by 5. Mark this row "Not available in the United States (BytePlus's words)". Source https://docs.byteplus.com/docs/en/modelark/model-pricing.md
3. Output: one result line per venue for the chosen length and resolution, in dollars to two decimals, and for Dreamina also the credits. Rules:
   - Dreamina: credits = seconds times credits per second; dollars = credits times the plan's dollars per credit. If the resolution has no rate, say "Not listed on Dreamina's page".
   - Runway: credits = the larger of seconds times credits per second, and 80; dollars = credits times 0.01.
   - fal: dollars = seconds times dollars per second.
   - BytePlus: dollars = the 5-second estimate times seconds divided by 5, labelled "scaled from BytePlus's 5-second estimate (our arithmetic)".
   - Mark every result that the page didn't state outright as "our arithmetic", and show each row's checked date beside its result.
4. Under the results, a line: "Free on Dreamina: US free accounts get 120 credits a day (Dreamina's page, dated 2026-10-22)", and how many seconds of the chosen model 120 credits buys at the Dreamina rate, labelled "our arithmetic".
5. A footer: "Prices change. These are the rates pasted in, not live prices. Check each source page before you pay. Unlimited plans, promotions and taxes aren't included."

Keep it readable on a phone, with large text. Don't invent rates for blank cells, and don't add venues I didn't list. When it's built, tell me how to open it, then show me the 5-second 480p results so I can check them against the pages: Runway $1.00, fal about $1.10, BytePlus $0.51, and Dreamina "Not listed" at 480p (at 720p, 185 credits, about $1.76).

---
