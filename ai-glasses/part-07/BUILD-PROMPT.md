# Build prompt: AI Glasses Part 7, which glasses translate your languages, with or without internet

Use this in Claude Code. It only reads the makers' public pages and writes one file in the folder you choose; it signs in to nothing, buys nothing and installs nothing.

Goal: find out which A.I. glasses translate a conversation in the languages I need, and which of them work with no internet, using only the makers' own pages as they are today.
Steps, in order:
1. Ask me which languages I need (mine and the other person's), whether I'll have internet where I'm going, and which glasses I own or am thinking of buying. Wait for my answer.
2. Fetch these pages and use what they say today, not what you remember: https://www.meta.com/ai-glasses/real-time-translation/ , https://global.rokid.com/pages/faq , https://www.evenrealities.com/translation-glasses , https://www.samsung.com/us/intelligent-eyewear/ , https://blog.google/products-and-platforms/platforms/android/android-xr-io-2026 . If a page won't load or shows only a cookie notice, say so and don't guess.
3. For each pair on those pages, make a table: the languages it names, which languages work offline and what must be downloaded first, how the translation reaches me (speakers, the lens, or the phone), what the other person sees, and what the page says about the internet or the cloud. Quote the page for each cell, and write "not stated" where the page is silent.
4. Tell me which pairs cover my languages, and which of those work with no internet, one line each with the reason, and never say a pair translates better from use: only what the pages say.
5. Save it as glasses-translation.md in the folder I name, with the date you fetched the pages at the top. Ask before writing if the file exists.
Safety: read and write only that one file; don't sign in to anything, don't buy anything, don't install anything, and don't run any other command.
Output: glasses-translation.md, then a two-line summary.
