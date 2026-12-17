# Full code: Gemini Notebook Video and Podcast (NotebookLM): Turn Your Notes into a Video or Audio Show



### audio-video-overview-prompts.md
```
# Gemini Notebook: focus notes for Audio and Video Overviews (checked 2026-12-17)

- Save it: copy this text from the link in the description.
- Windows: paste into Notepad, Save as, set the box called Save as type to All files, name it audio-video-overview-prompts.md
- Mac: paste into TextEdit, choose Format, Make Plain Text, then save it as audio-video-overview-prompts.md
- Every step comes from Google's own help pages, read on 2026-12-17:
  - Generate Audio Overviews: https://support.google.com/gemininotebook/answer/16212820
  - Generate Video Overviews: https://support.google.com/gemininotebook/answer/16454555
  - Plans and the watermark: https://support.google.com/gemininotebook/answer/16213268
- Features and limits change. If a line here doesn't match the page, the page wins.
- Gemini Notebook is the new name of NotebookLM.

## Where the boxes are
- Audio: Studio panel, Audio Overview, then "Follow the on-screen instructions to customize your Audio Overview", then Generate now.
  Formats: Deep Dive (two hosts), Brief (one speaker, "in under two minutes"), Immersive (beta, rolling out, 18 and over).
- Video: Studio panel, Video Overview, then the optional "Steering prompt": "Select a suggested topic for the overview to focus on, or provide a custom topic."
  Formats: Explainer, Short ("~60 second videos"), Cinematic (18 and over, English only).
  Visual styles are "only for 18+ users, excluding Cinematic and Short Video Overviews".
- A Video Overview can take "sometimes, more than 30 minutes". You can leave and come back.

## Focus notes by job (paste one, then change the words in brackets)

### A lecture
- Audio (Deep Dive): Explain [topic] for a student who missed the lecture. Start with the key terms, then how they connect, then two exam-style questions. Skip the admin at the start.
- Audio (Brief): The three ideas from [lecture] I must remember, with one example each.
- Video (Explainer): Focus on [the hardest idea in the lecture], step by step, with one worked example. Skip the history.
- Video (Short): The one idea from [lecture] that everything else builds on.

### A report
- Audio (Deep Dive): Walk through [report] for a manager with no time to open it: the findings, what they mean for [team], and the risks it names.
- Audio (Brief): The headline finding, the two numbers that back it up, and the one recommendation.
- Video (Explainer): Focus on the recommendations and the evidence for each. Skip the method section.
- Video (Short): The headline finding in plain words.

### A meeting's notes
- Audio (Deep Dive): Go through these notes for someone who wasn't there: the decisions, who owns each action, and the questions still open.
- Audio (Brief): Decisions and actions only, in the order they were agreed.
- Video (Explainer): Focus on [the main decision], why it was made, and what happens next.
- Video (Short): What changed after this meeting, in a few sentences.

## Review producer notes (video only)
1. Before you generate, turn on Review producer notes, then select Generate now. ("If you select Generate later, you'll schedule a generation of the video overview without producer notes.")
2. When the notes are ready, select Review next to them in the Studio panel.
3. "To refine your producer notes, add all of your feedback at once."
4. Select Proceed. "Once you select Proceed ... You will not be able to further refine your producer notes."
Example feedback: Cut the introduction to one sentence, use the example from [source], and end on the three key terms.

## Who gets what (Google's pages, 2026-12-17)
- 18 and over: Immersive Audio Overviews, Cinematic Video Overviews, visual styles.
- Interactive mode (ask the hosts a question while it plays): "currently available only in English and for Deep Dive Audio Overviews only."
- Audio languages: "80+". Cinematic: English only.
- Phone app: "may have limitations to this feature".
- Visible watermark on generated videos: Pro and Ultra can switch it off with the "Visible watermarking" toggle; no AI plan and Plus can't. "A visible watermark will be applied automatically if you reside in India, South Korea, or Vietnam."

## Free tools for after you download (open source, not Google's)
- Audacity, audio editor, GPL, from Muse Group and contributors: https://github.com/audacity/audacity
- Shotcut, video editor, GPL-3.0, from Meltytech: https://github.com/mltframework/shotcut
- Open Notebook, podcast-style audio from your notes on your own computer, MIT, a community project; needs Docker and an AI provider's key or a local model: https://github.com/lfnovo/open-notebook
```
