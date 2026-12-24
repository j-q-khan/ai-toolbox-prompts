# Full code: AI Presentation Design: How to Become a Presentation Designer with AI | Make Money with AI



### deck-checklist.md
```
# Become a presentation designer with AI: the deck checklist (2026-12-23)

From "AI Presentation Design: How to Become a Presentation Designer with AI | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 13).
Nothing here is a promise of income or of clients, and nothing here is legal advice. Prices are as checked on 2026-12-23 and change; check the pricing pages.

## 1. See what clients ask for
- Search a freelance site for "presentation design" and open ten posts. For each, note the kind of deck (pitch, sales, report), how many slides, which app (PowerPoint, Google Slides, Keynote), the brand files they give and the deadline.
- Upwork's In-Demand Skills 2026 report (as reported by Staffing Industry Analysts, February 6, 2026) put "Presentation design" third among the most in-demand design and creative skills, ranked by freelancer earnings and completed jobs in 2025. That is a ranking, not a count of job posts. No public tracker counts presentation design posts (checked 2026-12-23).
- The work: turn a client's notes into slides people can follow, in the client's brand (their colours, fonts and logo), with each number checked.

## 2. The rules
- [ ] Check each figure against the client's own notes. AI drafts can write numbers that look right and appear nowhere in what the client sent.
- [ ] Ask the client before any of their files go to an outside company (an online AI model, a cloud deck maker).
- [ ] Who owns it (U.S. Copyright Office, Part 2, January 29, 2025): the part made purely by AI, or with too little human control, may not be covered by copyright. Your own layout, edits and choices are what copyright can cover. Tell the client which slides came from AI. Never tell a client they own, or can protect, the AI-made part.
- [ ] Use the client's own brand files and pictures they have the rights to. Never copy another company's deck or logo.
- [ ] If a client or a platform bans AI for a job, don't use it there.
- [ ] Keep the client's original notes and a list of where each figure came from until they sign off.

## 3. The tool rules
- [ ] Claude Slides (Anthropic): on all Claude plans, Free included (checked 2026-12-23). It builds a deck from your notes, a report or the chat. Edit any slide, then Share, then Export (or the three dots, Artifact options, then Export): PowerPoint, PDF, or Google Slides as editable files. Claude Pro was $20 a month if billed monthly. Before paid work, check Anthropic's consumer terms for your country: the version for the EEA and Switzerland (Effective Oct 8, 2025) says "Non-commercial use only. You agree that you will not use our Services for any commercial or business purposes". The version for other countries had no such line when checked (2026-12-23). Not legal advice.
- [ ] Presenton (Apache-2.0, from Presenton Inc.): a desktop app for Windows, Mac and Linux, still beta (0.9.13-beta when checked). Its makers call it "completely free and open-source".
  - Client's own look: Templates, Build Template, Upload PPTX File.
  - Export: Export (in the editor header), then Export as PPTX or Export as PDF.
  - It does not write slides itself. It sends your text to the provider you pick: Presenton Cloud, ChatGPT (sign-in), a local model, or an API provider with an API key (a private code tied to your account with that company). With a cloud provider, "the relevant prompts, source content, or requests may be sent to that provider under its terms". For client files, use a local model (Ollama or LM Studio) or a company the client approves in writing.
  - If you self-host it in Docker: set DISABLE_ANONYMOUS_TRACKING=true and PRESENTON_COMMUNITY_ENABLED=false.
- [ ] Slidev (MIT): the deck is a plain text (Markdown) file. Needs Node.js 22.22.0 or later. Exports PDF; its plain PPTX export is pictures of slides ("the text will not be selectable"); slidev export --format pptx-editable rebuilds most text and boxes as PowerPoint shapes, and anything PowerPoint has no equivalent for stays a picture. Fonts are named, not embedded.
- [ ] Marp CLI (MIT, the backup): one Markdown file becomes a PDF, HTML or PPTX deck. Needs Chrome, Edge or Firefox to export. Its PPTX is pre-rendered images unless you use the experimental --pptx-editable option, which also needs LibreOffice Impress.
- [ ] Gamma: on the Free plan, a "Made by Gamma" badge appears on PDF and PPTX exports (checked 2026-12-23). Check any tool's free plan for a badge before sending a client a file.
- [ ] Never upload a client's files to a tool whose terms you haven't checked.

## 4. Pick your route
| You are on | First draft | Client's own design | Deliver as |
|---|---|---|---|
| Any computer, no budget | Claude Slides (Free plan) | rebuild it by hand | PowerPoint, PDF or Google Slides |
| Windows, Mac or Linux, files must stay on your computer | Presenton with a local model | Templates, Build Template | Export as PPTX or PDF |
| Decks that change each week | Slidev (or Marp) text file | a theme | PDF, or Slidev's editable PPTX option |

## 5. Learn first
- Microsoft's "PowerPoint for Windows training": "Quick start", then "Slides & layouts", then "Text & slides". https://support.microsoft.com/en-us/office/powerpoint-video-training-40e8c930-cb0b-40d8-82c4-bd53d3398787

## 6. Before you send a deck
- [ ] Open the exported file in the app your client uses and click through each slide: fonts can swap and text can wrap differently (Presenton's and Slidev's own docs say so).
- [ ] Check slide order, text overflow, image crops, chart labels and each number once more.

## 7. The honest part
- Most new freelancers wait weeks for a first job. AI makes the work faster, not automatic.
- America's jobs statistics office (BLS) has no page for presentation designers, and no measured pay figure was found.

## My practice jobs (made-up clients)
1. 
2. 
3. 
Next: Creative Jobs Part 14, one full pitch deck, brief to finished deck.
```

### prompt-pack.md
```
# Presentation design prompt pack (2026-12-23)

From "AI Presentation Design: How to Become a Presentation Designer with AI | Make Money with AI". For Claude or ChatGPT. The AI suggests; you decide. Use made-up notes, or a client's notes only when the client has agreed their files may go to that company. Never let the AI invent a number.

## 1. Notes into a deck outline
"Here are a client's notes: [paste]. Make an outline for a [3]-slide deck for [audience]. The goal: [what they should do after]. Keep every number exactly as written in the notes, and if a slide needs a number that isn't there, write [NUMBER NEEDED] instead of guessing."

## 2. Titles that tell the story
"Here is my deck outline: [paste]. Rewrite only the slide titles so that someone who reads the titles alone, in order, understands the whole story. Don't change any numbers."

## 3. List every figure and its source
"Here is my deck text: [paste], and the client's notes: [paste]. List every number, date and name in the deck, and next to each, quote the line in the notes it came from. Mark any you can't find in the notes."

## 4. Questions to ask the client first
"I'm designing a [sales deck] for a client. Write a short, friendly list of questions to ask before I start: who the audience is, the goal, the slide count, which app and file type, their brand files (logo, colours, fonts), the deadline, how many revision rounds, and whether their files may go to an outside AI company."

## 5. The delivery note
"Write a short delivery note listing each file I'm sending, its format, which tool made the first draft, which slides used AI, and that every figure was checked against the client's notes."

## 6. Who owns AI-made slides
"Write a friendly three-sentence message telling a client that the part made purely by AI may not be covered by copyright, that my own layout, edits and choices are what copyright can cover, and that this is not legal advice."
```

### practice-brief.md
```
# Made-up practice brief (2026-12-23)

Made-up practice brief. Not a real client, business or person.

- Client: "Juniper Lane Bakery", a made-up bakery that sells bread to cafés.
- Job: a three-slide sales deck for café owners.
- Goal: café owners order a trial box.
- Tone: warm and plain, no hype.
- File type: one PowerPoint (PPTX) file, plus one PDF for viewing.
- Deadline: three days. Two revision rounds.
- Deliver: the two files, and a note of which slides used AI and where each figure came from.

Notes from the client:
- We bake sourdough, rye and seeded loaves each morning.
- Order by 4 pm, delivered by 7 am the next day.
- Trial box: six loaves, once.
- Our colours: dark green and cream. Our font: any plain sans-serif.
```
