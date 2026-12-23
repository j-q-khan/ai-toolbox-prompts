# Full code: AI Video Editing for Clients: One Full Job, Raw Footage to Final Cut | Make Money with AI



### edit-brief-template.md
```
# Edit brief (2026-12-22)

From "AI Video Editing for Clients: One Full Job, Raw Footage to Final Cut | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 2).
Fill one in for every job before you cut anything. Send it to the client and get a yes.

- Client:
- What the video is for:
- Length:
- Shape: vertical / wide / both
- Style:
- Music: only from a library whose licence allows client work. Which one?
- What to cut:
- Files I'll hand over (the deliverables):
- Revision rounds included: 1 (one set of changes)
- Deadline:
- May the clips go into online tools (for example ChatGPT)? yes / no
- Does the client allow A.I. on this job? yes / no (if no, don't use it)
- Questions still open:

## Made-up example

Made-up example. Not a real client, product or person.

- Client: Hilltop Loaf, a made-up small bakery.
- What the video is for: an Instagram and YouTube post about the sourdough.
- Length: 30 seconds.
- Shape: vertical, 1080 x 1920.
- Style: warm and calm; open on the best-looking loaf.
- Music: from a library licensed for client work (client to pick from two options).
- What to cut: long pauses, stumbles, repeated sentences.
- Files I'll hand over: the 30-second vertical video, a copy for YouTube, a small copy for chat, the caption text.
- Revision rounds included: 1.
- Deadline: Friday.
- May the clips go into online tools? Yes.
- Does the client allow A.I. on this job? Yes, if the note says which tools did what.
- Questions still open: none.
```

### delivery-checklist.md
```
# Video editing job: the delivery checklist (2026-12-22)

From "AI Video Editing for Clients: One Full Job, Raw Footage to Final Cut | Make Money with AI".
Nothing here is a promise of income or of clients. Prices and pages as checked on 2026-12-22; check them again.

## Before you cut
- [ ] The brief is agreed in writing (see edit-brief-template.md).
- [ ] Copies of every clip are in a working folder. Never edit the client's only originals.
- [ ] The client said yes or no to online tools and to A.I. on this job.

## Rough cut
- [ ] Silences cut (for example with auto-editor, public domain; it can hand DaVinci Resolve a timeline with `--export resolve`: https://github.com/WyattBlue/auto-editor). Its `--margin` setting adds a little silence back so cuts feel less sudden.
- [ ] Stumbles and repeats found (for example GPT-6.3 Astra in ChatGPT Plus, still rolling out) and each one checked and cut by me.

## The edit
- [ ] B-roll (extra shots over the talk) placed; the video opens on its strongest shot.
- [ ] Captions added and every word spelled right.
- [ ] Music only from a library whose licence allows client work. Licence saved with the job.
- [ ] Exported as one video file (DaVinci Resolve: the Deliver page).

## Delivery copies
- [ ] Smaller copies made with HandBrake (GPL-2.0; download only from an official source: https://handbrake.fr/downloads.php).
  - A Creator preset (for example "Creator 1080p60") for uploading to sites like YouTube.
  - A Social preset (for example "Social 25 MB 30 Seconds 1080p60") for a file under 25 MB.
- [ ] Every file played to the end: picture, sound, captions, no cut-off word.

## The note you send with the files
- [ ] One plain line on which tools did what, for example: "auto-editor cut the silences. ChatGPT suggested stumbles and caption lines. I checked and made every cut."
- [ ] If it goes on YouTube: captions and audio repair need no label; generated music or realistic generated footage does (https://support.google.com/youtube/answer/14328491).
- [ ] Copyright: the U.S. Copyright Office (Part 2, January 29, 2025) says material made purely by AI, without enough human control, gets no copyright; your cuts, choices and arrangement are the part that can be protected. Not legal advice.

## The honest part
- flconsole counted client offers in new Upwork Video Editing posts (30 days to November 25, 2026): hourly middle $18, middle half $12–$22; fixed-price middle $60, middle half $24–$250. These are what clients offer, not what editors earn, and there is no split by experience, so there is no measured figure for beginners.
- Most new freelancers wait weeks for a first job. A.I. makes the work faster, not automatic.
```

### job-prompts.md
```
# Video editing job prompts (2026-12-22)

From "AI Video Editing for Clients: One Full Job, Raw Footage to Final Cut | Make Money with AI". For ChatGPT or Claude. The A.I. suggests; you decide and make every cut. Upload a client's clips only if the client said yes to online tools.

## 1. Client messages to a brief
"Turn these client messages into a one-page edit brief: purpose, length, shape (vertical or wide), style, music (licensed for client work only), what to cut, the files I'll hand over, one revision round, and the deadline. Don't invent details. List the questions I still need to ask, including whether the clips may go into online tools."

## 2. Stumbles and repeats (upload the tightened clip)
"Here's a tightened talk. List every stumble and repeated sentence, with its time and one line on why. Don't cut anything; give me a list I can check."

## 3. Caption lines
"Turn this transcript into caption lines of up to 42 characters each, keeping the speaker's words. Fix only obvious typos and mark any word you're unsure of with [?]."

## 4. Check my cut against the brief
"Here's my edit brief and a description of my finished cut. Go through it as a checklist: length, shape, captions spelled right, no cut-off words, music licensed for client work, every file plays to the end. List anything that fails."

## 5. The delivery note
"Write a short, friendly note to send with these files. Include one plain line saying which tools did what (I'll list them) and that I checked and made every cut. No sales talk."
```
