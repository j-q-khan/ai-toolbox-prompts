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
