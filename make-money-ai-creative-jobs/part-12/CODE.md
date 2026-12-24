# Full code: AI Voice Over for Clients: One Full Job, Script to Finished Audio | Make Money with AI



### voice-over-brief-template.md
```
# Voice-over job brief (fill one in for each job) (2026-12-23)

From "AI Voice Over for Clients: One Full Job, Script to Finished Audio | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 12). Not legal advice.

## The brief
- Client:
- What the audio is for (ad, explainer, phone message, other):
- Where it will be used, and on which platforms:
- The script (paste it, or attach the client's file):
- Length:
- Tone:
- Whose voice: my own voice / a synthetic voice (only if the client asks for one; which voice, and its licence)
- Files to deliver (format of each):
- Loudness number and true-peak number:
- Names or words to check how to say:
- Deadline:
- Rounds of changes included:
- Is AI allowed, and for what (for example, script notes only):
- The untouched take is kept until the client signs off: yes

## Made-up practice brief (not a real client, business or person)
- Client: "Fernhill Bikes", a made-up bike shop.
- What the audio is for: a 30-second spring ad.
- Where it will be used: the shop's website and its TikTok ads.
- Script: "Spring is here, and so are the open roads. At Fernhill Bikes, we'll tune up your old ride or help you pick a new one, with a safety check on every bike we sell. Fernhill Bikes. Ride into spring."
- Length: 30 seconds.
- Tone: warm and friendly, not shouty.
- Whose voice: my own voice. No synthetic voice.
- Files: one WAV file (Wav (Tagged) in Ardour) and one MP3 review copy.
- Loudness: -16 LUFS integrated, true peak no higher than -1 dBTP (made-up numbers for practice; always use the client's own).
- Names to check: "Fernhill".
- Deadline: three days. Two rounds of changes.
- AI allowed: script notes only.
```

### job-prompts.md
```
# Voice-over job prompts (2026-12-23)

From "AI Voice Over for Clients: One Full Job, Script to Finished Audio | Make Money with AI". For ChatGPT or Claude. The AI suggests; you decide. Use the client's own script or a made-up one, never change the client's words without asking, and never ask for anything that imitates a real person's voice or way of speaking.

## 1. Mark up the script
"Here is a voice-over script: [paste]. Mark where to pause with /, put the words to stress in CAPS, and list any names or unusual words I should check how to say. Don't change any words."

## 2. Questions to ask the client first
"I'm voicing a [30-second ad] for a client. Write a short, friendly list of questions to ask before I start: which file formats, the loudness and true-peak numbers, where it will be used and on which platforms, whether they want my own voice or have asked for a synthetic one, the deadline, and how many rounds of changes."

## 3. A sentence list to tick while I listen
"Turn this script into a numbered list, one sentence per line, exactly as written, so I can tick each sentence while I listen to my finished file: [paste]. Don't change any words."

## 4. The delivery note
"Write a short delivery note for [client] listing each file I'm sending, its format, the loudness and true peak from my export report, that it is my own voice captured and edited in [Ardour], that a chat assistant only marked pauses in the script, and that no synthetic voice was used [or: which line used one, which voice and its licence]."

## 5. A reply for round two
"The client asked for these changes: [paste]. Write a short, friendly reply confirming each change, asking about anything unclear, and saying when the new version will arrive. Don't promise anything outside the brief."

## 6. If the client asks for a synthetic voice
"Write a friendly message telling a client that a synthetic voice must be labelled as made by AI wherever their platform requires it (for example TikTok ads), that the part made purely by AI may not be covered by copyright while my own performance and choices are what copyright can cover, and that this is not legal advice."
```

### delivery-checklist.md
```
# Voice-over job: the delivery checklist (2026-12-23)

From "AI Voice Over for Clients: One Full Job, Script to Finished Audio | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 12).
Nothing here is a promise of income or of clients, and nothing here is legal advice. Menu names are from Ardour's manual, checked 2026-12-23; if a menu differs in your version, check the manual.

## Before you start
- [ ] The brief is filled in (voice-over-brief-template.md), including the loudness and true-peak numbers.
- [ ] Your own voice is the main path. A synthetic voice (one made by AI) only if the client asks for one.
- [ ] Never clone or imitate a real person's voice. Never use anyone's voice without their written consent; keep the signed yes with the files.
- [ ] If the client or the platform bans AI for this job, don't use it there.

## 1. The script
- [ ] Ask ChatGPT or Claude to mark pauses, stressed words and hard names without changing any words (job-prompts.md, prompt 1). Check each mark yourself.
- [ ] A word looks wrong? Ask the client. Never change the client's words yourself.

## 2. The take: Ardour (GNU GPL v2; https://ardour.org/)
- [ ] Ardour's source code is "without charge"; for the ready-to-run version "we ask that you pay something", "as little as US$1 for a download" (checked 2026-12-23).
- [ ] Quiet room. Plug in your microphone, add a track, start one take of the whole script. Fluff a line? Pause, say the whole line again, keep going.
- [ ] Keep the untouched take until the client signs off: save a copy of the session before you cut.

## 3. The cuts
- [ ] Edit Mode selector (left of the Editing toolbar): Ripple, so deleting a range moves later audio up. Use the Selected or All ripple mode, not Interview, which removes the range without shifting later audio.
- [ ] Range Mode: drag across the slip, play it, press Delete. Play each cut back.
- [ ] Never cut off the breath before a word; leave a little air. Each region has a short fade that de-clicks its start and end; lengthen it by dragging its grip if a cut clicks.

## 4. The export
- [ ] Session → Export → Export to Audio File(s)…. Pick Wav (Tagged) for the main file; enable MP3 (standard) too for the review copy (more than one format can be enabled; each is exported in turn).
- [ ] Click Edit beside each format. Under Pre-Process, turn on normalizing to Loudness, and set the brief's loudness (LUFS) and true peak (dBTP): Ardour brings the level to the loudness "without exceeding the chosen true-peak value". The Trim silence at start/end boxes remove what Ardour considers silent.
- [ ] Use export normalization or the Loudness Analyzer & Normalizer, not both: the manual says to disable normalization when exporting if you use the Analyzer.
- [ ] Tick Analyze Exported Audio. In the Export Report, check Integrated Loudness and True Peak against the brief.
- [ ] Add a revision number to the file name (the export window can), so round two never writes over round one. Ardour warns before overwriting a file.
- [ ] Play the whole file with the script beside you, ticking each sentence (job-prompts.md, prompt 3). No report catches a missing word.

## 5. Only if the client asks for a synthetic voice: Piper (GPL-3.0 engine, https://github.com/OHF-Voice/piper1-gpl)
- [ ] "The Piper project makes no license grant of its own over voice models." Use only a voice on its COMMERCIAL_USE.md page; the ones marked CC0 or public domain there ask nothing of you.
- [ ] Open the MODEL_CARD beside the voice and check its Training line: many voices were retrained in late 2026, and "A copy downloaded before the retrain is the old version and does not qualify". Never use en_US-lessac or anything fine-tuned from lessac or ryan.
- [ ] A CC BY voice needs a credit to its dataset; any voice fine-tuned from hifi_tts_92 needs a credit to the Hi-Fi TTS dataset too. Ship the MODEL_CARD with any voice file you hand over.
- [ ] Label it where the client's platform requires it:
  - TikTok ads (Last updated: November 2026): content with "audio that are completely AI-generated" needs the AIGC label or "a clear disclaimer, caption, watermark, or sticker of your own"; undisclosed AI content means "your ad will be rejected or restricted".
  - YouTube: creators must disclose "AI-generated or altered content that seems realistic"; in YouTube Studio, Attributes, "AI use", Yes.
  - If the client's country has a law on synthetic voices, check that law; this checklist names none.
- [ ] Tell the client which part is synthetic. U.S. Copyright Office, Part 2 (January 29, 2025): the part made purely by AI, or with too little human control, may not be covered by copyright; your own performance and choices are what copyright can cover. Never tell a client they own, or can protect, the AI-made part.

## What clients offer (for your own pricing, not a promise)
- flconsole, which counts public Upwork posts, 30 days to November 25, 2026: voice-over jobs paid once per job had a median budget of $50 (middle half $18–$200); hourly jobs offered a median $20 an hour (middle half $18–$32). These are offers in posts, not earnings, with no split by experience. America's jobs statistics office (BLS) has no page for voice-over artists.

## Where to look
- Search a freelance site for "voice-over", "voice acting" or "voice talent" (flconsole's related tags).

## What you send
- [ ] The WAV file, the review copy, and the export report's loudness and true peak.
- [ ] A one-line note on how you used AI, for example: "My own voice, edited in Ardour. A chat assistant marked the pauses. No synthetic voice."
- [ ] Keep the untouched take and the brief until the client signs off.

## The honest part
- Most new freelancers wait weeks for a first job. AI makes the work faster, not automatic. Practise on made-up scripts first.
```
