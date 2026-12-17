Use this in Claude Code. It only reads Google's public pages and the notes you point it at, and it writes one file in the folder you choose; it signs in to nothing and generates no audio or video.

Goal: help me write focus notes for Gemini Notebook's Audio Overview and Video Overview, so the podcast-style audio or the video covers what I need from my sources, using only Google's own help pages as they are today.
Steps, in order:
1. Ask me what the sources are (a lecture, a report, a meeting's notes, or something else), who will listen or watch, what they must come away knowing, and whether I want audio, video or both. Wait for my answer.
2. Fetch these pages and use what they say today, not what you remember: https://support.google.com/gemininotebook/answer/16212820 and https://support.google.com/gemininotebook/answer/16454555. If a page won't load, say so and don't guess.
3. Tell me, quoting the pages, which formats exist today (Audio: Deep Dive, Brief, Immersive; Video: Explainer, Short, Cinematic), which are marked 18 and over, beta or English only, and suggest one format for my job with a one-line reason.
4. Write three focus notes for my job, each under 40 words: one for the audio's on-screen customise step, one for the video's topic to focus on (Google's "Steering prompt"), and one shorter version for a Short video. Each note names what to cover, what to skip and who it's for.
5. Write one line of feedback I could give in Review producer notes, and remind me, quoting the page, that after Proceed the notes can't be changed.
6. Save it all as focus-notes.md in the folder I name, with the date you fetched the pages at the top. Ask before writing if the file exists.
Safety: read and write only that one file; don't sign in to anything, don't open or upload my sources anywhere, and don't run any other command.
Output: focus-notes.md, then a two-line summary of which format to pick and why.
