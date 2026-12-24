# Full code: AI Podcast Editing for Clients: One Full Episode, Raw Audio to Show Notes | Make Money with AI



### podcast-episode-brief-template.md
```
# Podcast episode edit: the brief template (2026-12-23)

From "AI Podcast Editing for Clients: One Full Episode, Raw Audio to Show Notes | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 10).
Fill this in with the host before you start, and get their yes in writing. Nothing here is legal advice.

## The brief
- Show and episode:
- Voices (host, guests): one audio file for each voice, plus one with all the voices together:
- What to cut (ums, coughs, long pauses, false starts, a section the host names):
- What must never change: what anyone meant. No added words, no voice cloning, no new words in anyone's voice.
- Target loudness (for example -16 LUFS, the podcast example on Auphonic's features page; ask where the episode will be published):
- Show notes wanted (summary length, chapter times, links mentioned):
- Where the episode will be published (podcast apps, YouTube, the show's site):
- Is AI allowed on this job? For what (transcript, noise clean-up, a show-notes draft)?
- The host confirms every guest agreed to be on the show and to have their audio cleaned up with AI: yes / no (keep the answer with the files)
- The untouched raw audio comes back with the edit: yes
- Rounds of changes (sets of changes included):
- Deadline:

## Made-up practice brief (not a real client, show or person)
- Show and episode: The Kettle Hour, a made-up baking podcast; the episode "Bread for Beginners".
- Voices: one host and one guest, each on their own audio file, plus one file with both together. Use your own voice, or a friend's with their OK, reading a made-up script, never anyone else's audio.
- What to cut: ums, coughs and long pauses, and one false start. Nothing that changes what anyone meant.
- The guest's file has a kettle humming under it: clean it up without changing the voice.
- Target loudness: -16 LUFS.
- Show notes: a three-sentence summary and chapter times taken from the finished episode.
- Where published: podcast apps and YouTube.
- AI: allowed for the transcript, the noise clean-up and a show-notes draft. Every cut is made and checked by hand.
- The guest's agreement: confirmed by the host in writing.
- Rounds of changes: one.
- Deadline: three days.
```

### job-prompts.md
```
# Podcast episode job prompts (2026-12-23)

From "AI Podcast Editing for Clients: One Full Episode, Raw Audio to Show Notes | Make Money with AI". For ChatGPT or Claude. The AI suggests; you decide. Use made-up audio, your own voice or a client's audio they've cleared, never write words for a guest to say, and never cut so a guest seems to mean something else.

## 1. Names and numbers to check by ear
"Here is a podcast transcript with times: [paste]. List every name, place, number, date and quote in it, with its time, so I can check each one against the audio. Don't correct anything yourself."

## 2. A cut list that keeps the meaning
"Here is the raw transcript with times: [paste]. List the ums, coughs, long pauses and false starts with their times. For each, say whether cutting it could change what the speaker meant, and mark those to keep."

## 3. Show notes from the finished episode
"Here is the transcript of the finished, edited episode, with times: [paste]. Draft show notes: a three-sentence summary and chapter times with short titles. Use only what is in the transcript. Mark any name, number or claim I should check against the audio."

## 4. Chapter times for YouTube
"Here are my chapter times: [paste]. Check them against YouTube's rules: the first starts at 00:00, there are at least three in ascending order, and each chapter is at least 10 seconds long. List any that break a rule."

## 5. The delivery note
"Write a short delivery note listing each file I'm sending (the finished episode, the untouched raw audio, a list of every cut with its time, the checked show notes), and one plain line on the tools: Buzz made the transcripts, Ultimate Vocal Remover cleaned the guest's audio, a chat assistant drafted the show notes, which I checked against the audio, and I made every cut."

## 6. What copyright can and may not cover, for the host
"Write a friendly three-sentence message telling a podcast host that show notes drafted purely by AI, or with too little human control, may not be covered by copyright, that my own edits and choices are what copyright can cover, and that this is not legal advice."
```

### delivery-checklist.md
```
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
```
