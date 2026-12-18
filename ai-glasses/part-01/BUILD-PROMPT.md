# Claude build prompt: which kind of AI glasses fits you

Use this in Claude Code. It only reads the makers' public pages and writes one file in the folder you choose; it signs in to nothing and buys nothing.

Goal: help me work out which kind of A.I. glasses fits what I want them for, using only the makers' own pages as they are today.
Steps, in order:
1. Ask me what I'd use glasses for (asking about what I see, photos and video, calls and messages, music, translation, directions, help with low vision), which phone I have, and whether I wear a prescription. Wait for my answer.
2. Fetch these pages and use what they say today, not what you remember: https://about.fb.com/news/2026/05/which-meta-ai-glasses-are-right-for-you/ , https://evenrealities.com/smart-glasses , https://www.samsung.com/us/intelligent-eyewear/ . If a page won't load or shows only a cookie notice, say so and don't guess.
3. For each pair on those pages, tell me, quoting the page: does it have a display, does it have a camera, which assistant it uses, and what phone it needs.
4. Tell me which kind (display or not, camera or not) fits my uses, with a one-line reason for each use, and say plainly where a page doesn't answer something.
5. Save it as glasses-fit.md in the folder I name, with the date you fetched the pages at the top. Ask before writing if the file exists.
Safety: read and write only that one file; don't sign in to anything, don't buy anything, and don't run any other command.
Output: glasses-fit.md, then a two-line summary.
