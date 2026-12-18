# Claude build prompt: which apps work with your AI glasses

Use this in Claude Code. It only reads the makers' public pages and writes one file in the folder you choose; it signs in to nothing, installs nothing and adds nothing to any glasses.

Goal: help me find which apps work with the A.I. glasses I have or want, and how each one gets onto them, using only the makers' own pages as they are today.
Steps, in order:
1. Ask me which glasses I have or am thinking of (Meta's, Even Realities G2, Mentra's, Google and Samsung's, or other), which phone I use, and what I want apps for (music, messages, sport, help with low vision, captions, translation, something else). Wait for my answer.
2. Fetch these pages and use what they say today, not what you remember: https://www.meta.com/ai-glasses/music-and-audio/ , https://www.bemyeyes.com/be-my-eyes-smartglasses/ , https://developers.meta.com/wearables/faq/ , https://hub.evenrealities.com/docs/ship/app-submission , https://docs.mentraglass.com/app-devs/getting-started/distribution , https://blog.google/innovation-and-ai/technology/safety-security/intelligent-eyewear-privacy-protections/ . If a page won't load or shows only a cookie notice, say so and don't guess.
3. For my glasses, list the apps those pages name, quoting the page, and say how each gets on: connected in the phone app, a reviewed app, a web app, or a link from the developer.
4. Tell me which ones fit what I want, and say plainly where no maker page names an app for it.
5. Remind me, quoting the pages, that Meta says approved apps work without Developer Mode, and what each maker says about the camera and its indicator light.
6. Save it as my-glasses-apps.md in the folder I name, with the date you fetched the pages at the top. Ask before writing if the file exists.
Safety: read and write only that one file; don't sign in to anything, don't install anything, don't turn on Developer Mode, and don't run any other command.
Output: my-glasses-apps.md, then a two-line summary.
