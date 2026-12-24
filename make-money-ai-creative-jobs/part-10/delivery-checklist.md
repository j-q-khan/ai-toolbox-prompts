# Podcast episode edit: the delivery checklist (2026-12-23)

From "AI Podcast Editing for Clients: One Full Episode, Raw Audio to Show Notes | Make Money with AI".
Nothing here is a promise of income or of clients, and nothing here is legal advice. Pages as checked on 2026-12-23; check them again.

## Before you start
- [ ] The brief is agreed in writing (see podcast-episode-brief-template.md), including whether AI is allowed and for what.
- [ ] The host confirms every guest agreed to be on the show and to have their audio cleaned up with AI. Keep that answer with the files.
- [ ] Copy the raw audio into a folder named raw and never edit those files.

## 1. The transcript: Buzz (MIT, https://github.com/chidiwilliams/buzz)
- [ ] File menu → Import Media File → pick the file with both voices → language English → a local Whisper model (not the OpenAI Whisper API, so the audio stays on your computer).
- [ ] Under Advanced, type the show's and the guests' names into the Initial prompt box ("To reduce misspellings", Buzz's docs).
- [ ] Run → when it says Completed, open it and export as SRT (a subtitle file with times).
- [ ] Check every name and number by ear.

## 2. The noisy voice: Ultimate Vocal Remover 6 (MIT code, https://github.com/Anjok07/ultimatevocalremovergui)
- [ ] Download only from its GitHub releases page or its official sites. Windows 10/11 64-bit or Mac.
- [ ] In the Download Center, pick a noise-removing (denoise or de-echo) model and check its licence allows paid work. Each model keeps its own licence.
- [ ] Then restart it with --offline for client files ("contacts nothing at all"; downloads don't work offline, so get the model first).
- [ ] Run the guest's own file, listen in the Finished Results window, save the clean voice to a new folder, never over the raw file.
- [ ] If the voice sounds watery or clipped, go back to the raw file and try another model. A voice that sounds wrong is worse than a little hum.

## 3. The cuts and the loudness: Audacity (version 4.0.2 when checked; "will always remain free for everyone")
- [ ] The menu paths below are from Audacity's support pages, which were written for version 3.7; if a menu differs in your version, check its manual.
- [ ] File → Import: the host's file and the clean guest voice, so each shows as a waveform.
- [ ] With the transcript's times beside you, drag across both waveforms over each um, cough or long pause, listen, then press Delete, so the voices stay in step.
- [ ] Never apply every suggested cut at once. Listen to each. Never cut in a way that changes what someone meant.
- [ ] A guest said a number wrong? Never make their voice say a new one (no voice cloning, no added words). The host asks the guest to say the line again, or the show notes carry a correction.
- [ ] Last step: select both voices → Effect → Volume and Compression → Loudness Normalization → type the brief's target (for example -16 LUFS) in "Normalize perceived loudness to". Check by ear that both voices sound equally loud.
- [ ] File → Export Audio, under a new name. Keep a list of every cut and its time.
- [ ] Not using Audacity? Descript licenses its service "for your own personal or internal business use" (terms last updated February 25, 2025): unclear for client work, so ask Descript first. Auphonic's Intelligent Leveler "Ensures all speakers sound equally loud" and can export its cut lists, but "Productions of free users come with a jingle", so a client episode needs a paid plan (no jingle); check https://auphonic.com/pricing on the day.

## 4. The show notes
- [ ] Run the finished episode through Buzz again. Chapter times from the raw transcript point too late once you've cut.
- [ ] Paste the new transcript into ChatGPT (Plus was $20 a month, U.S., when checked) or Claude, with job-prompts.md prompt 3.
- [ ] Check the draft against the audio: jump to every chapter time; listen for every name, number and quote.
- [ ] YouTube chapters (if it goes on YouTube): the first time is 00:00; at least three, in ascending order; each chapter at least 10 seconds long. https://support.google.com/youtube/answer/9884579
- [ ] YouTube disclosure: "voice or audio repair" needs no label; content that "Makes a real person appear to say or do something they didn't do" must be disclosed. https://support.google.com/youtube/answer/14328491

## What clients offer (for your own pricing, not a promise)
- flconsole counted 879 new Audio Editing jobs on Upwork in the 30 days to November 25, 2026 (no tracker counts podcast editing alone). Fixed-price offers: middle $80, middle half $25 to $200. Hourly offers: middle $18, middle half $15 to $22. These are what clients offer in posts, not what freelancers earn, and there is no figure for beginners. https://flconsole.com/upwork-jobs/audio-editing

## Where to look
- Example searches on a freelance site: "podcast editing", "audio editing", "show notes". Check what each post wants before you reply.
- Winning clients in general: the Get Clients chapter of How to Make Money with AI.

## What you send
- [ ] The finished episode, the untouched raw audio, a list of every cut with its time, and the checked show notes.
- [ ] One plain line on the tools, for example: "Buzz made the transcripts, a chat assistant drafted the notes, I made every cut."
- [ ] If the client or the platform bans AI for this job, don't use it there.
- [ ] Copyright: the U.S. Copyright Office (Part 2, January 29, 2025) says the part made purely by AI, or with too little human control, may not be covered by copyright; your own edits and choices are what copyright can cover. Tell the host which show notes were drafted with AI. Never tell a client they own, or can protect, the AI-made part.

## The honest part
- Most new freelancers wait weeks for a first job. AI makes the work faster, not automatic: every cut and every show-notes line still needs your ears.
- Practise on made-up shows first.
