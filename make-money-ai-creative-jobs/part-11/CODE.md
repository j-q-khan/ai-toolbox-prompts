# Full code: AI Voice Over: How to Become a Voice-Over Artist with AI | Make Money with AI



### voice-rules-checklist.md
```
# Become a voice-over artist with AI: the voice rules checklist (2026-12-23)

From "AI Voice Over: How to Become a Voice-Over Artist with AI | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 11).
Nothing here is a promise of income or of clients, and nothing here is legal advice. Prices are as checked on 2026-12-23 and change; check the pricing pages.

## 1. See what clients ask for
- Search a freelance site for "voice-over" and look at ten posts. Note the tone, length, format and deadline each asks for.
- flconsole counted 975 new Voice-Over jobs on Upwork in the 30 days to November 25, 2026, about 33 a day; 25% came from US clients. Skills listed beside it: Voice Acting, Male, Voice Talent, Voice Recording. Clients tag the voice they want.
- The work: voice the script in the tone and timing asked for, and deliver clean audio files in the client's format.

## 2. The voice rules (the strictest on the channel)
- [ ] Never clone or imitate a real person's voice: not a famous one, not a friend's, not "sounds like".
- [ ] Never use anyone's voice without their written consent. Keep the signed yes with the files.
- [ ] Your own recorded voice is the main path. Use a synthetic voice (one made by AI) only for drafts, or where the client asks for one.
- [ ] Label a synthetic voice as made by AI wherever the client's platform or the law requires it. Check the platform's own page on the day.
  - TikTok ads (Last updated: November 2026): content with "audio that are completely AI-generated" needs the AIGC label or "a clear disclaimer, caption, watermark, or sticker of your own"; undisclosed AI content means "your ad will be rejected or restricted".
  - YouTube: creators must disclose "AI-generated or altered content that seems realistic", including content that "Makes a real person appear to say or do something they didn't do". In YouTube Studio: Attributes, "AI use", Yes.
  - If the client's country has a law on synthetic voices, check that law; this checklist names none.
- [ ] Who owns it (U.S. Copyright Office, Part 2, January 29, 2025): the part made purely by AI, or with too little human control, may not be covered by copyright. Your own performance and choices are what copyright can cover. Tell the client which parts use a synthetic voice. Never tell a client they own, or can protect, the AI-made part.
- [ ] A tool's licence is not a voice's licence. Check each voice model's own licence before any paid client work.
- [ ] If a client or a platform bans AI for a job, don't use it there.
- [ ] Keep every untouched voice take until the client signs off, with a note of any line that used a synthetic voice.

## 3. The tool rules
- [ ] Ardour (GNU GPL v2): runs on Linux, macOS and Windows. "You can get the source code without charge", but for the ready-to-run version "we ask that you pay something", and "you choose to pay as little as US$1 for a download" (checked 2026-12-23). A subscription is optional. Building from source yourself is "a challenging and complex process".
  - Capture: plug in a microphone, add a track, start a take. If you fluff a line, voice the whole line again and cut the slip later. The Recorder's "Discard Last Take" deletes the last take from disk: only use it on a take you're sure you don't need.
  - Export: Session → Export → Export to Audio File(s). Pick the client's format (for example Wav (Tagged) or BWAV 24bit). Tick "Analyze Exported Audio" to see Integrated Loudness, Peak and True Peak, and check them against the client's numbers.
- [ ] Audacity (version 4.0.2 when checked): "will always remain free for everyone". Pick your microphone in the Audio Setup toolbar. Its tutorials cover Re-recording a section and Loudness Normalization too.
- [ ] ChatGPT Plus was $20 a month. Paste the script; ask for pause marks, stressed words and hard names, without changing any words; check every mark yourself.
- [ ] Piper (GPL-3.0 engine, from the Open Home Foundation): offline text-to-speech. "The Piper project makes no license grant of its own over voice models." Use only voices on its COMMERCIAL_USE.md page; the ones marked CC0 or public domain there ask nothing of you. Open the MODEL_CARD beside the voice and read its Training line: many voices were retrained in late 2026, and "A copy downloaded before the retrain is the old version and does not qualify". Never use en_US-lessac or anything fine-tuned from lessac or ryan for client work. CC BY voices need a credit to the dataset, and every voice fine-tuned from hifi_tts_92 needs a credit to the Hi-Fi TTS dataset too, whatever its own card says; ship the MODEL_CARD with any voice you hand over.
- [ ] ElevenLabs: free users "may only use the Services for non-commercial purposes". Starter was $6 a month with a "Commercial License" (checked 2026-12-23). For client work use a paid plan and ready-made voices only. Never use its voice cloning for anyone's voice.
- [ ] Never upload a client's script or audio to a tool whose terms you haven't checked.

## 4. Pick your route
| You are on | Capture your voice | Finish and export | Synthetic draft, only if asked |
|---|---|---|---|
| No budget, any computer | Audacity | Audacity (Loudness Normalization, export) | Piper, a listed voice |
| Ardour (pay what you choose, from US$1 when checked) | Ardour | Session → Export, Analyze Exported Audio | Piper, a listed voice |
| A client wants a natural synthetic voice | your own voice for the guide take | Ardour or Audacity | ElevenLabs paid plan, ready-made voices only |

## 5. Learn first
- Audacity's tutorials: "Recording your voice with a microphone", then "Noise reduction & removal". https://support.audacityteam.org/
- Ardour's manual: Export Dialog. https://manual.ardour.org/exporting/export-dialog/

## 6. The honest part
- Most new freelancers wait weeks for a first job. AI makes the work faster, not automatic.
- America's jobs statistics office (BLS) has no page for voice-over artists, and no measured pay figure was found. What clients offer in posts is in Part 12.

## My practice jobs (made-up clients)
1. 
2. 
3. 
Next: Creative Jobs Part 12, one full voice-over job, script to finished audio.
```

### prompt-pack.md
```
# Voice-over prompt pack (2026-12-23)

From "AI Voice Over: How to Become a Voice-Over Artist with AI | Make Money with AI". For ChatGPT or Claude. The AI suggests; you decide. Use made-up scripts or a client's own script only, never ask for anything that imitates a real person's voice or style of speaking, and never change the client's words without asking.

## 1. Mark up a script
"Here is a voice-over script: [paste]. Mark where to pause with /, put the words to stress in CAPS, and list any names or unusual words I should check how to say. Don't change any words."

## 2. Time a script
"This script must run [30] seconds at a calm, steady pace: [paste]. Tell me whether it is likely to fit, which lines to slow down on, and where a breath fits. Don't rewrite it; if it's too long, tell me which lines the client might cut."

## 3. Questions to ask the client first
"I'm voicing a [30-second ad] for a client. Write a short, friendly list of questions to ask before I start: tone, pace, file format, sample rate, loudness or peak limits, deadline, where it will be used, how many revision rounds, and whether any AI voice is allowed."

## 4. A consent note
"Write a short note asking a person to confirm in writing that I may use their voice takes for [job], what it will be used for, and that I will not clone, imitate or change their voice."

## 5. The delivery note
"Write a short delivery note listing each file I'm sending, its format, which tool I used to capture and finish it, whether any line used a synthetic voice (and which voice and licence), and that the untouched takes are kept until sign-off."

## 6. Who owns a synthetic voice part
"Write a friendly three-sentence message telling a client that the part made purely by AI may not be covered by copyright, that my own performance and choices are what copyright can cover, and that this is not legal advice."
```

### practice-script.md
```
# Made-up practice script (2026-12-23)

Made-up practice script. Not a real client, business or person.

- Client: "Fernhill Bikes", a made-up bike shop.
- Job: a 30-second spring ad, voiced in your own voice.
- Tone: warm and friendly, not shouty.
- Format: one WAV file, plus one MP3 for review.
- Deadline: three days. Two revision rounds.
- Deliver: the final file, a note of the format and loudness from your export report, and a note saying no synthetic voice was used (or which line used one, with its licence).

Script:
"Spring is here, and so are the open roads. At Fernhill Bikes, we'll tune up your old ride or help you pick a new one, with a safety check on every bike we sell. Fernhill Bikes. Ride into spring."
```
