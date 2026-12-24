# Full code: AI Pitch Deck for Clients: One Full Job, Brief to Finished Deck | Make Money with AI



### pitch-deck-brief-template.md
```
# Pitch deck job brief (fill one in for each job) (2026-12-23)

From "AI Pitch Deck for Clients: One Full Job, Brief to Finished Deck | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 14). Not legal, investment or financial advice.

## The brief
- Client:
- Who the deck is for (investors, a big customer, a partner):
- What it should get them to do (for example, agree to a first meeting):
- Slide count and order:
- The client's design file (PowerPoint template), brand colours, fonts and logo:
- Which fonts the client's computers have:
- Files to deliver (PowerPoint, PDF, Google Slides):
- Deadline:
- Rounds of changes included:
- May the client's notes and numbers go to an outside AI company? Which one? (in writing):
- Is AI allowed, and for what (for example, the first draft only):
- The client's original notes are kept until they sign off: yes

## Made-up practice brief (not a real client, business or person)
- Client: "Copperleaf Compost", a made-up young company that picks up food scraps from homes and turns them into compost.
- Who the deck is for: investors.
- What it should get them to do: agree to a first meeting.
- Slides (six): the problem, the fix, how it works, the numbers so far, the team, the ask.
- Design: the client's own PowerPoint file, "copperleaf-design.pptx" (made up). Colours: moss green and copper. Fonts: one plain sans-serif the client's computers have.
- Files: one PowerPoint (PPTX) file they can edit, plus one PDF for viewing.
- Deadline: four days. Two rounds of changes.
- Outside AI companies: not allowed. "Our numbers stay private unless we agree in writing." So: a local model on your own computer.
- AI allowed: the first draft only. You check each number and the story.

Notes from the client (made up):
- Food scraps fill city bins, and many homes have no garden to compost in.
- We pick up a sealed bin from each home once a week and turn the scraps into compost for local gardens.
- How it works: sign up, put the bin out on pickup day, get a bag of compost back each season.
- So far: 120 homes signed up in our first neighbourhood.
- Team: two founders and one driver.
- The ask: [the amount the client gives you; never guess it].
```

### job-prompts.md
```
# Pitch deck job prompts (2026-12-23)

From "AI Pitch Deck for Clients: One Full Job, Brief to Finished Deck | Make Money with AI". For a local model in Presenton, or a chat assistant the client has approved in writing. The AI suggests; you decide. Use made-up notes, or a client's notes only where the client has agreed their files may go to that company. Never let the AI invent a number, a customer, a quote or a result.

## 1. Notes into a six-slide pitch deck
"Here are a young company's notes: [paste]. Make a six-slide pitch deck for [investors]. Goal: [they agree to a first meeting]. Slides: the problem, the fix, how it works, the numbers so far, the team, the ask. Keep each number exactly as in the notes. If a slide needs a number that isn't there, write [NUMBER NEEDED] instead of guessing. Don't add customers, quotes or results that aren't in the notes."

## 2. Titles that tell the story
"Here are my six slide titles: [paste]. Rewrite only the titles so that someone who looks at the titles alone, in order, follows the story from the problem to the ask. Don't change any numbers."

## 3. Each number beside the line it came from
"Here is my deck text: [paste], and the client's notes: [paste]. List each number, date and name in the deck, and next to each, quote the line in the notes it came from. Mark any you can't find in the notes as NOT FOUND."

## 4. Questions to ask the client first
"I'm designing a [six-slide pitch deck] for a client. Write a short, friendly list of questions to ask before I start: who the deck is for, what it should get them to do, the slide order, their design file, colours, fonts and logo, which fonts their computers have, the file types, the deadline, how many rounds of changes, and whether their notes and numbers may go to an outside AI company."

## 5. The delivery note
"Write a short delivery note listing each file I'm sending and its format, which tool made the first draft and where it ran, which slides used AI, that I rewrote the titles and built it in their design, and that each number was checked against their notes."

## 6. A reply for round two
"The client asked for these changes: [paste]. Write a short, friendly reply confirming each change, asking about anything unclear, and saying when the new version will arrive. Don't promise anything outside the brief, and don't add any number they didn't give."

## 7. Who owns AI-made slides
"Write a friendly three-sentence message telling a client that the part made purely by AI may not be covered by copyright, that my own layout, edits and choices are what copyright can cover, and that this is not legal advice."
```

### delivery-checklist.md
```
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
```
