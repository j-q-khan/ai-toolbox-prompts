Use this in Claude Code. It only reads Google's public help pages and writes one text file; it signs in to nothing, uploads nothing and runs nothing else.

Goal: make me a literature review prompt list and a citation checklist for Gemini Notebook (formerly NotebookLM), fitted to my own research topic, using only Google's help pages as they are today. Sign in to nothing and upload nothing.
Steps, in order:
1. Ask me my research topic, what the review is for (a thesis chapter, a class paper, a report for work), how many papers I have, and whether I'm 18 or over (Deep Research is 18+ on Google's page). Wait for my answer.
2. Fetch these pages and use what they say today, not what you remember: https://support.google.com/gemininotebook/answer/16215270 (sources, limits, Fast Research, Deep Research), https://support.google.com/gemininotebook/answer/16179559 (chat and citations), https://support.google.com/gemininotebook/answer/16206563 (the Studio panel and Data Tables) and https://support.google.com/gemininotebook/answer/18784282 (turning off the Web app in chat). If a page won't load, say so and don't guess.
3. Write 6 to 10 chat prompts for my topic: one that compares methods and sample sizes across papers, one that finds where papers disagree, one that lists gaps the papers name themselves, one that asks for each claim's exact quote, and a Data Table description (one row per paper, my chosen columns). Every prompt asks the notebook to cite its sources.
4. Add the citation checklist: open each citation, check the quote says what the answer claims, check the paper's own numbers, and mark anything with no citation as unchecked.
5. Add the steps in the pages' own words: Add sources, the per-source limit, "Paywalled webpages aren't supported", Fast Research or Deep Research (with the 18+ line), Configure Chat and the Web app, Save to note, Export to Sheets. Quote each page and give the date you fetched it.
6. Save it all as research-prompts-<my topic>.md in the current folder and show me the file.
Safety: read Google's pages and write that one file only; don't open, upload or summarise any paper of mine, don't sign in anywhere, and don't invent a feature or a limit the pages don't state.
Output: the file, then a two-line summary of what's in it.
