# Claude build prompt: AI Glasses, Part 8

Use this in Claude Code. It only reads the makers' public pages and writes one file in the folder you choose; it signs in to nothing, buys nothing and installs nothing.

Goal: find out which A.I. glasses and apps help with what I need, for blind and low-vision people or deaf and hard-of-hearing people, using only the makers' own pages as they are today.
Steps, in order:
1. Ask me who the glasses are for, what they want help with (things described, a sighted helper, text spoken aloud, or captions of speech), which phone they use (iPhone or Android), the country, and which glasses they own or are thinking of buying. Wait for my answer.
2. Fetch these pages and use what they say today, not what you remember: https://www.meta.com/ai-glasses/blind-visually-impaired/ , https://www.bemyeyes.com/be-my-eyes-smartglasses/ , https://about.fb.com/news/2026/05/meta-ai-wearables-changing-the-game-for-disabled-people/ , https://www.letsenvision.com/glasses , https://www.letsenvision.com/ , https://docs.xrai.glass/glasses/which-glasses , https://docs.xrai.glass/app/offline-mode , https://hearview.ai/ . If a page won't load or shows only a cookie notice, say so and don't guess.
3. For each app or pair on those pages, make a table: what it does in the maker's words, which glasses the page names, what it needs (phone, app, connection, subscription or price) where the page says so, the countries where the page names them, and the page. Quote the page for each cell, and write "not stated" where the page is silent.
4. Tell me which options fit my answers, one line each with the reason, using only what the pages say. Never say an option works better from use, and never make a medical claim.
5. Save it as glasses-accessibility.md in the folder I name, with the date you fetched the pages at the top. Ask before writing if the file exists.
Safety: read and write only that one file; don't sign in to anything, don't buy anything, don't install anything, and don't run any other command.
Output: glasses-accessibility.md, then a two-line summary.
