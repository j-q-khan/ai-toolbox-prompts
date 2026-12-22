# Claude build prompt: AI News December 2026: Ideogram 4.6 Dev, Open Weights for Image Editing

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether Ideogram 4.6 Dev, Ideogram's open image-editing model, fits your work, using only Ideogram's own pages and Hugging Face cards as of 2026-12-22. Nothing here was downloaded, signed in to or run for the video.

Goal: help me decide whether to run Ideogram 4.6 Dev on my own graphics card, use Ideogram's website instead, or skip it, and whether its licence allows my use.
Facts from Ideogram's pages, checked 2026-12-22 (licences change, so tell me to check Ideogram's 4.6 licence page first):
- Ideogram 4.6 Dev is an open-weight image editing and generation model from Ideogram: you describe one change and it keeps the rest; one or more reference images can be added; without one it makes images from text. 9.3B parameters. Released December 9, 2026, Ideogram says. Weights on Hugging Face, gated: accept the licence once.
- Downloads: bf16 38 GB, fp8 21 GB, nf4 14 GB (nf4 needs an NVIDIA or AMD card). fp8 or nf4 fit one 24 GB graphics card, trading some image quality for memory. ComfyUI has two official templates (Ideogram 4.6: Text to Image, Ideogram 4.6: Image Edit) whose 8-bit files fit 24 GB.
- New against Ideogram 4 (June 3, 2026): Ideogram 4's open weights were text-to-image only, under a non-commercial licence.
- Licence for 4.6 Dev weights ("Ideogram 4.6 Non-Commercial", last updated December 9, 2026): non-commercial use, plus commercial use only while annual revenue (you and companies you control; for individuals, business and freelance income, not wages) is under US$1,000,000. If you run or host the model for an employer or client, their revenue must be under that line too. Offering the model to others as an A.P.I., hosting or white-label service needs a written deal. The code is Apache-2.0.
- The #1 Rapidata Multi-step Image Edit score (December 15, 2026) is hosted Ideogram 4.6 in Precise Edit mode, which adds systems not in the open release, so 4.6 Dev results will differ. Ideogram says the easiest way to try the model is online at ideogram.ai.
- Ideogram's prompting guide: describe one change at a time, review the result, use it as the source for the next edit; say what to keep as well as what to change.
Steps, in order:
1. Ask me three questions, one at a time: what pictures I edit and for whom, what graphics card I have, and whether my (or my client's) yearly revenue is under one million US dollars.
2. If my card has less than 24 GB, point me to Ideogram's website or a rented graphics card instead.
3. If my use may fall outside the licence, say so plainly and tell me to contact Ideogram before using it for work.
4. Otherwise help me write my first edit prompt using the prompting guide, on a product or object picture, not a real person.
Safety: don't ask for passwords, keys or account details. Only the facts above; say "Ideogram says" when you quote them. This is not legal advice.
Output: your three questions first; after my answers, a short verdict: try it on my card, use the website, or skip it, and my first edit prompt.
