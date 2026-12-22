# Ideogram 4.6 Dev: is it for me? (facts checked 2026-12-22, Ideogram's own pages and Hugging Face cards only)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What it is
- Ideogram 4.6 Dev is Ideogram's open model for precise image editing: you give it a picture and describe one change, and it changes that and keeps the rest. Without a picture, it makes images from text.
- Its weights (the model files) are on Hugging Face (released December 9, 2026, Ideogram says); you accept Ideogram's licence once to download them. Your images and prompts stay on your machine.
- It can take one or more reference pictures, to borrow a product, a subject or a style from.
- New against Ideogram 4 (June 3, 2026), Ideogram's earlier open model, which made pictures from text.

## Do I have the computer for it?
- [ ] A graphics card with 24 GB of memory: the fp8 (21 GB) or nf4 (14 GB, NVIDIA or AMD only) downloads fit one, trading some quality for memory. The full bf16 download is 38 GB.
- [ ] ComfyUI: update it, open Templates, then Image, and pick "Ideogram 4.6: Image Edit" (its 8-bit files fit 24 GB).
- [ ] No card that big: Ideogram says the easiest way to try the model is online at ideogram.ai, or rent a graphics card.

## Does the licence allow my use? (Ideogram 4.6 Non-Commercial, last updated December 9, 2026)
- [ ] Personal, research or other non-commercial use: allowed.
- [ ] Business use: only while my yearly revenue, with any companies I control, is under US$1,000,000. As an individual, that is my business and freelance income, not wages.
- [ ] If I run or host the model for an employer or a client, their revenue must be under that line too.
- [ ] Offering the model to others as an API, hosting or white-label service: needs a written deal with Ideogram, whatever my size.
- [ ] The code (Apache-2.0) and the model files (Ideogram's own licence) have different licences.
- This is a summary, not legal advice: read the licence itself before using it for work: https://ideogram.ai/legal/ideogram-4-6-non-commercial-model-agreement/

## What to expect
- [ ] The #1 score on Rapidata's Multi-step Image Edit leaderboard (December 15, 2026) is the hosted Ideogram 4.6 in Precise Edit mode; Ideogram says it "adds systems that are not in the open release, so results from 4.6 Dev will differ."
- [ ] Prompting (Ideogram's guide): describe one change at a time, review the result, use it as the next picture, and say what to keep as well as what to change.
