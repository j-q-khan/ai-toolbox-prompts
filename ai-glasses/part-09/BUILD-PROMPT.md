# Claude build prompt: AI Glasses, Part 9

Use this in Claude Code. It only reads Meta's public pages and writes one file in the folder you choose; it signs in to nothing, changes no setting and installs nothing.

Goal: make a short privacy checklist for Meta's AI glasses from Meta's own pages as they are today: the capture light, where photos and videos are kept and who sees them, what happens to what I say to Meta AI, what I can delete, and what Meta asks of me around other people.
Steps, in order:
1. Ask me which Meta glasses I own or am thinking of buying, and my country. Wait for my answer.
2. Fetch these pages and use what they say today, not what you remember: https://www.meta.com/ai-glasses/privacy/ , https://about.fb.com/news/2026/07/metas-ai-glasses-your-questions-answered/ , https://www.meta.com/legal/ai-glasses/voice-controls-privacy-notice/ . If a page won't load or shows only a cookie notice, say so and don't guess. Note the date or effective date each page shows.
3. Write a checklist with these headings: The capture light; Your photos and videos; Your voice clips; What you can delete; Around other people. Under each, quote Meta's own words with the page, and write "not stated" where the pages are silent. If a page has changed since December 2026 (for example a new effective date or a new setting), say what changed.
4. Add a line that says this is Meta's guidance, not legal advice, and that the pages don't name laws unless they now do.
5. Never describe any way to hide, cover, change or switch off the capture light, and never anything that identifies people by face.
6. Save it as meta-glasses-privacy-checklist.md in the folder I name, with the date you fetched the pages at the top. Ask before writing if the file exists.
Safety: read and write only that one file; don't sign in to anything, don't change any setting, don't install anything, and don't run any other command.
Output: meta-glasses-privacy-checklist.md, then a two-line summary.

