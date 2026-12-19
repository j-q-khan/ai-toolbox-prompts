# Build prompt: AI Glasses Part 5, which glasses work with your assistant

Use this in Claude Code. It only reads the makers' public pages and writes one file in the folder you choose; it signs in to nothing and buys nothing.

Goal: tell me which A.I. glasses officially work with the assistant I use (ChatGPT, Claude or Gemini), using only the makers' own pages as they are today.
Steps, in order:
1. Ask me which assistant I use, which phone I have, and whether I want a camera, a display, or neither. Wait for my answer.
2. Fetch these pages and use what they say today, not what you remember: https://global.rokid.com/ , https://lucyd.co/ , https://lucyd.co/pages/lucyd-app , https://www.evenrealities.com/ai-glasses , https://www.samsung.com/us/intelligent-eyewear/ , https://about.fb.com/news/2026/05/which-meta-ai-glasses-are-right-for-you/ . If a page won't load or shows only a cookie notice, say so and don't guess.
3. For each pair on those pages, quote the words that name an assistant, and say whether the assistant is built in or reaches the glasses through a phone app. Keep the maker's own support apart from anything made by other people.
4. If I use Claude, also fetch https://lucyd.co/blogs/blog/innovative-eyewear-inc-launches-the-first-claude-enabled-smart-eyewear and tell me its date and what it promised, and remind me to check the app itself.
5. Tell me which pairs fit my assistant, phone and camera or display choice, one line each, and say plainly where a page doesn't answer something.
6. Save it as glasses-assistant-fit.md in the folder I name, with the date you fetched the pages at the top. Ask before writing if the file exists.
Safety: read and write only that one file; don't sign in to anything, don't buy anything, don't install anything, and don't run any other command.
Output: glasses-assistant-fit.md, then a two-line summary.
