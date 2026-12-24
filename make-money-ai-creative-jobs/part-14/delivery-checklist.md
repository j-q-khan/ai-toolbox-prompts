# Pitch deck job: the delivery checklist (2026-12-23)

From "AI Pitch Deck for Clients: One Full Job, Brief to Finished Deck | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 14).
Nothing here is a promise of income or of clients, and nothing here is legal, investment or financial advice. Menu names are from Presenton's docs, checked 2026-12-23; if a menu differs in your version, check the docs.

## Before you start
- [ ] The brief is filled in (pitch-deck-brief-template.md), including whether the client's notes and numbers may go to an outside AI company.
- [ ] Ask before any client file goes to an outside company. Presenton doesn't write slides itself: it sends your text to the provider you pick (Presenton Cloud, ChatGPT sign-in, a local model, or an API provider with an API key). With a cloud provider, "the relevant prompts, source content, or requests may be sent to that provider under its terms". For private numbers, use a local model (Ollama or LM Studio) or a company the client approves in writing.
- [ ] Claude Slides sends the client's files to Anthropic. Before paid work, check Anthropic's consumer terms for your country: the version for the EEA and Switzerland (Effective Oct 8, 2025) says "Non-commercial use only. You agree that you will not use our Services for any commercial or business purposes".
- [ ] If the client or the platform bans AI for this job, don't use it there.

## 1. The client's design: Presenton (Apache-2.0, still beta, 0.9.13-beta when checked; https://github.com/presenton/presenton)
- [ ] Templates, then Build Template (or New Template), then Upload PPTX File. Pick the client's PowerPoint file and wait until its status changes to Ready, then Get Started.
- [ ] Review the detected fonts and upload any missing font files it lists (ask the client for them), so text keeps its spacing and wrapping. Preview the source slides, then Create Template, name it, then Create, and wait for its layouts to finish in the Custom library.
- [ ] If you self-host it in Docker: set DISABLE_ANONYMOUS_TRACKING=true and PRESENTON_COMMUNITY_ENABLED=false.

## 2. The first draft
- [ ] Start a new presentation and check the provider shown above the prompt is your local model (or the company the client approved). Set the slide count to six.
- [ ] Paste the client's notes into the prompt with one line on who the deck is for and what it should get them to do (job-prompts.md, prompt 1). Keep each number exactly as written; where a slide needs one that isn't in the notes, write [NUMBER NEEDED].
- [ ] Select Get Started, pick the client's template under Custom, and check the outline: do the slide titles alone, in order, tell the story from the problem to the ask? If not, rewrite them yourself (prompt 2). Then generate.

## 3. The number check
- [ ] List each number, date and name on the slides beside the line in the notes it came from (prompt 3). Presenton's own docs say to "Compare important names, dates, claims, and figures with the original files."
- [ ] Anything you can't trace goes back to the client as a question, never into the deck.
- [ ] Never add a customer, a quote, a result or a forecast the client didn't give you.

## 4. The brand check
- [ ] Logo, colours and fonts match the client's file. Each claim stays in the client's own words.

## 5. Export and open
- [ ] Export (in the editor header), then Export as PPTX. Export again, then Export as PDF.
- [ ] Open the PowerPoint file in the client's app and click through each slide: "Font substitution and text wrapping can differ from the browser preview". Don't treat a successful download as a check.
- [ ] Fonts: a font the client's computer doesn't have gets swapped for another, so ask which fonts they have, use their font files in the template, and send a PDF too.

## 6. If you use Slidev instead (MIT; https://github.com/slidevjs/slidev)
- [ ] The deck is a plain text (Markdown) file. Needs Node.js 22.22.0 or later.
- [ ] Its plain PPTX export is pictures of slides ("the text will not be selectable"). For a file the client can edit, use slidev export --format pptx-editable (command line only): it rebuilds most text and boxes as PowerPoint shapes, and anything PowerPoint has no equivalent for stays a picture.

## What to charge (no amount here)
- [ ] No public figure for pitch deck pay was found (checked 2026-12-23): no public tracker counts pitch deck job posts, and America's jobs statistics office (BLS) has no page for presentation designers. Price the whole deck, and write down how many rounds of changes are included.

## Where to look
- Search a freelance site for "pitch deck" or "investor presentation" (our example searches, not counted).

## What you send
- [ ] The PowerPoint file and the PDF.
- [ ] A one-line note on how you used AI, for example: "The first slides were drafted by AI, on my own computer. Then I rewrote the titles, built it in your design and checked each number."
- [ ] Who owns it (U.S. Copyright Office, Part 2, January 29, 2025): the part made purely by AI, or with too little human control, may not be covered by copyright; your own layout, edits and choices are what copyright can cover. Never tell a client they own, or can protect, the AI-made part.
- [ ] Keep the client's notes and your number list until they sign off.

## The honest part
- Most new freelancers wait weeks for a first job. AI makes the work faster, not automatic. Practise on made-up briefs first.
