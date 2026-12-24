# Full code: AI Podcast Editing: How to Become a Podcast Editor with AI | Make Money with AI



### podcast-honesty-checklist.md
```
# Become a podcast editor with AI: the honesty checklist (2026-12-23)

From "AI Podcast Editing: How to Become a Podcast Editor with AI | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 9).
Nothing here is a promise of income or of clients, and nothing here is legal advice. Prices are as checked on 2026-12-23 and change; check the pricing pages.

## 1. See what clients ask for
- Search a freelance site for "audio editing" and "podcast editing" and look at ten posts. Note what comes up again and again.
- No tracker counts podcast editing on its own. flconsole counted 879 new Audio Editing jobs on Upwork in the 30 days to November 25, 2026, about 29 a day; the skills listed beside it are video skills (Video Editing, Premiere Pro, Video Production), since many shows are filmed too.
- The usual work: cut mistakes and long pauses, make every voice clean and equally loud, write show notes (summary and chapter times).

## 2. The honesty rules
- [ ] The host confirms in writing that every guest agreed to be on the show and to AI clean-up of their audio. Keep that answer with the files.
- [ ] Cut ums, coughs and dead air. Never cut in a way that changes what someone meant.
- [ ] Never use a feature that makes anyone's voice say words they didn't say, not even to fix one word. No voice cloning.
- [ ] YouTube (if the episode goes there): "voice or audio repair" needs no label; content that "Makes a real person appear to say or do something they didn't do" must be disclosed.
- [ ] Who owns it (U.S. Copyright Office, Part 2, January 29, 2025): the part made purely by AI, or with too little human control, may not be covered by copyright. Your own edits and choices are what copyright can cover. Tell the host which show notes, chapter titles or summaries came from AI. Never tell a client they own, or can protect, the AI-made part.
- [ ] If a client or a platform bans AI for a job, don't use it there.
- [ ] Keep the untouched raw audio beside every edit, with a list of each cut and its time.

## 3. The tool rules
- [ ] Descript: you edit the transcript and the audio follows. Remove filler words: the AI Tools panel in the right sidebar, choose Remove filler words, preview each one (English only; uses AI credits). Keep "Avoid harsh cuts" on. Hobbyist was $24 a month per person, or $16 a month paid yearly. Its terms license the service for "your own personal or internal business use" (Last Updated February 25, 2025): unclear for client work, so ask Descript before delivering client episodes made with it. Skip its AI voice features for anyone's voice.
- [ ] Auphonic: evens out speakers ("Ensures all speakers sound equally loud") and sets a loudness target (its page gives -16 LUFS for podcasts as an example). "Auphonic is free for 2 hours of processed audio per month", but "Productions of free users come with a jingle": practice only. Paid prices did not show on its page when checked.
- [ ] Audacity (version 4.0.2 when checked): "will always remain free for everyone"; open source. Cuts by ear on the waveform.
- [ ] ChatGPT Plus was $20 a month (U.S.). Paste the transcript, ask for show notes, then check every name, number and time by ear.
- [ ] Never upload a client's audio to a tool whose terms you haven't checked.

## 4. Pick your route
| You are on | For cuts | For clean, even sound | For show notes |
|---|---|---|---|
| Descript Hobbyist (was $24 a month, or $16 paid yearly; licence unclear for client work) | edit the transcript; Remove filler words | Studio Sound | Descript's own tools, or ChatGPT |
| Auphonic (free 2 hours a month, with a jingle) | its filler and silence cutting | Intelligent Leveler, loudness target | its automatic shownotes, checked by ear |
| No budget, any computer | Audacity | Audacity's Noise reduction | Buzz transcript, then ChatGPT or Claude |
| Windows with Audacity 3.7 | Audacity | OpenVINO add-ons (noise suppression) | OpenVINO Whisper transcription |

## 5. Two open-source apps
- Buzz (MIT): transcribes offline on your own computer and exports TXT, SRT or VTT. File menu → Import Media File → pick the file → set language and model → Run → when it says Completed, open it and export. Pick a local Whisper model, not the OpenAI Whisper API, so the audio stays on your machine. Windows app is unsigned (you'll see a warning); new Mac versions need Apple silicon. https://github.com/chidiwilliams/buzz
- Ultimate Vocal Remover 6 (MIT code): pulls a voice away from music, echo or noise. Each Download Center model has its own licence: check it before client work. Start it with --offline for client files. Download only from its GitHub releases page or its official sites. Windows 10/11 64-bit or Mac; Linux not yet. https://github.com/Anjok07/ultimatevocalremovergui
- Backup for Windows: OpenVINO AI plugins for Audacity (GPL-3.0): noise suppression and transcription inside Audacity. The newest release (v3.7.1-R4.2) is built for Audacity 3.7, and Audacity's current download is 4.0.2, so check the release notes match your Audacity before installing. https://github.com/intel/openvino-plugins-ai-audacity

## 6. Learn first
- Audacity's tutorials: "Editing audio", then "Noise reduction & removal". https://support.audacityteam.org/

## 7. The honest part
- Most new freelancers wait weeks for a first job. AI makes the work faster, not automatic.
- BLS has no figure for podcast editors. Employed sound engineering technicians (all levels) had a median of $73,130 a year in May 2025. That leaves out the self-employed, and it is not a freelance or beginner rate. BLS expects broadcast, sound and video technician jobs to grow 1% from 2025 to 2035.

## My practice jobs (made-up shows)
1. 
2. 
3. 
Next: Creative Jobs Part 10, one full episode, raw audio to show notes.
```

### prompt-pack.md
```
# Podcast editing prompt pack (2026-12-23)

From "AI Podcast Editing: How to Become a Podcast Editor with AI | Make Money with AI". For ChatGPT or Claude. The AI suggests; you decide. Use made-up audio or your own voice only, never write words for a guest to say, and never cut so a guest seems to mean something else.

## 1. Show notes from a transcript
"Here is a podcast episode transcript: [paste]. Draft show notes: a three-sentence summary, chapter times with short titles, and any links or books mentioned. Use only what is in the transcript. Mark anything you're unsure of."

## 2. Names and numbers to check by ear
"List every name, place, number and date in this transcript, with its time, so I can check each one against the audio: [paste]."

## 3. A cut list that keeps the meaning
"Here are the cuts I plan, with times and the words around each: [list]. For each cut, say whether it could change what the speaker meant. Mark any that could, and suggest keeping them."

## 4. A guest agreement note for the host
"Write a short, friendly note a podcast host can send a guest, asking them to confirm they agree to be on the episode and to have their audio cleaned up with AI tools (filler words and noise removed), and saying no words will be added to what they said."

## 5. The delivery note
"Write a short delivery note listing each file I'm sending, what I changed (cuts, noise, loudness), which tool I used for each change, which show notes were drafted with AI, and that the untouched raw audio is kept."

## 6. Who owns what, for the host
"Write a friendly three-sentence message telling a podcast host that show notes drafted purely by AI may not be covered by copyright, that my own edits and choices are what copyright can cover, and that this is not legal advice."
```

### practice-brief.md
```
# Made-up practice brief (2026-12-23)

Made-up practice brief. Not a real client, show or person.

- Show: "The Kettle Hour", a made-up baking podcast with one host and one guest.
- Episode: "Episode 12: Bread for Beginners". Use your own voice, or a friend's with their OK, reading a made-up script, never anyone else's audio.
- Cuts: ums, coughs, long pauses and one false start; nothing that changes what anyone meant.
- Sound: both voices clean and equally loud; a standard podcast loudness.
- Show notes: a three-sentence summary and chapter times.
- Deadline: three days.
- Deliver: the edited episode, the untouched raw audio, the show notes, a list of every cut with its time, and a note saying which tools you used and which show notes were drafted with AI.
```
