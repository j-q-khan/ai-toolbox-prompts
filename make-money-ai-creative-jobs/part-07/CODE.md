# Full code: AI Photo Editing: How to Become a Photo Editor with AI | Make Money with AI



### photo-honesty-checklist.md
```
# Become a photo editor with AI: the honesty checklist (2026-12-22)

From "AI Photo Editing: How to Become a Photo Editor with AI | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 7).
Nothing here is a promise of income or of clients, and nothing here is legal advice. Prices are as checked on 2026-12-22 and change; check the pricing pages.

## 1. See what clients ask for
- Search a freelance site for "photo editing" and look at ten posts. Note what comes up again and again.
- flconsole counted 1,220 new Photo Editing jobs on Upwork in the 30 days to November 25, 2026, about 41 a day. Skills often hired with it (each its own total): Adobe Photoshop, Image Editing, Graphic Design, Photo Retouching.
- Upwork's In-Demand Skills 2026 (2025 vs 2024, freelancer earnings and completed jobs, via Staffing Industry Analysts): Image editing fifth among the most in-demand design and creative skills; AI image generation and editing up 95%.
- The three usual kinds of work: product photos, portraits and house photos.

## 2. The honesty rules
- [ ] Portraits: get the person's written permission before editing their photo. Never change how they look in a misleading way. No face swaps.
- [ ] Adobe's Generative AI User Guidelines (updated May 15, 2026) ban "Impersonating other people or entities" and "misleading, fraudulent, or deceptive content that could lead to real-world harm".
- [ ] Product photos: fix dust, colour, straightening and the background; never change the product itself, its size, colour or what comes in the box.
- [ ] House photos in California (AB 723, from January 1, 2026, as CRMLS explains it): a photo changed to add, remove or swap things must be labelled, for example "digitally enhanced", and the original must appear right before or after it. Brightness, colour correction, sharpening and lighting fixes are not affected. The agent posts the label; you tell the agent which photos you changed and how.
- [ ] "Improve the photograph, not the property" (a rule quoted in REALTOR News).
- [ ] Who owns it (U.S. Copyright Office, Part 2, January 29, 2025): the part made purely by AI, or with too little human control, may not be covered by copyright. Your own edits and choices are what copyright can cover. Tell every client which parts were filled in with AI. Never tell a client they own, or can protect, the AI-made part.
- [ ] If a client or a platform bans AI for a job, don't use it there.

## 3. The tool rules
- [ ] Adobe Photography plan: was $19.99/month (U.S.), "Annual, billed monthly", with Lightroom, Lightroom Classic and Photoshop. Lightroom's masking picks out the subject, the sky or the background.
- [ ] Photoshop Generative Fill: Adobe's own page answers "Yes" to commercial use, then says "the content generated in the Photoshop app may not be used for commercial purposes". Check your plan's terms before using it for a client.
- [ ] ChatGPT: "All ChatGPT plans include image creation." To change one detail on the web: Comment in the image toolbar, click the spot, describe the change, Add comment. Edits may spread beyond the spot, so compare with the original. Plus was $20/month (U.S.) and adds GPT-6.3 Astra.
- [ ] darktable and chaiNNer: the app's licence (GPL-3.0) is not the model's licence. Check each model's licence and skip any not for commercial use.
- [ ] chaiNNer is still an early test version: run every chain on copies first.
- [ ] Never upload a client's photos to a tool whose terms you haven't checked.

## 4. Pick your route
| You are on | For edits | For batches |
|---|---|---|
| Adobe Photography plan (was $19.99/month in the U.S.) | Lightroom masking; Photoshop | Lightroom presets across many photos |
| Free ChatGPT plan | ChatGPT image edits, one detail at a time | not for batches |
| ChatGPT Plus (was $20/month in the U.S.) | ChatGPT image edits with Astra | not for batches |
| Windows, Mac or Linux, no monthly plan | darktable (GPL-3.0) | darktable history stack copy and paste; chaiNNer chains (GPL-3.0) |

## 5. Two open-source apps
- darktable (GPL-3.0): edits raw photos and never changes the original file. Optional AI features (masks, denoise, upscale) are off by default; switch them on in preferences, where each model's card shows its licence. For a batch: edit one photo, then in the lighttable open the history stack panel, select copy, select the rest of the shoot, select paste. https://github.com/darktable-org/darktable
- chaiNNer (GPL-3.0, still an early test version): link nodes into a chain, for example Load Images (a folder) → remove background → upscale → Save Image. Install from the GitHub releases page; it downloads its own Python and the framework you pick in its Dependency Manager. https://github.com/chaiNNer-org/chaiNNer
- Backup: RawTherapee (GPL-3.0), another raw editor. https://github.com/RawTherapee/RawTherapee

## 6. Learn first
- GIMP's beginner tutorials: Basic Color Curves (adjusting colour tones), then Layer Masks. https://www.gimp.org/tutorials/

## 7. The honest part
- Most new freelancers wait weeks for a first job. AI makes the work faster, not automatic.
- BLS has no figure for photo editors. Employed photographers (all levels) had a median of $21.47 an hour in May 2025. That leaves out the 67% who are self-employed, and it is not a freelance or beginner rate. BLS expects photographer jobs to shrink 1% from 2025 to 2035.
- Keep every untouched original beside its edit, named to match.

## My practice jobs (made-up shops)
1. 
2. 
3. 
Next: Creative Jobs Part 8, retouching one shop's product photos, one full job.
```

### prompt-pack.md
```
# Photo editing prompt pack (2026-12-22)

From "AI Photo Editing: How to Become a Photo Editor with AI | Make Money with AI". For ChatGPT or Claude. The AI suggests; you decide. Use made-up or your own photos only, never edit a real person's face without their permission, and never change what a product or a home really looks like.

## 1. A shot list for a product shoot
"Here is a made-up product: [name, what it is, size, colours]. Write a shot list of six product photos for a web shop: angle, background, lighting and what each photo must show. Nothing that changes the product itself."

## 2. A retouch list for one photo
"Here is a description of a product photo: [description]. List what to fix, in order: dust and marks, colour, straightening, background. Mark anything that would change the product itself, and leave it out."

## 3. Check my edit against the original
"Here is the original described: [original]. Here is my edit described: [edit]. List every difference. Flag anything that changes the product's shape, size, colour or what comes in the box."

## 4. A note for a house-photo client
"Write a short note to a real-estate agent listing which of these photos I changed and how: [list]. Mark any photo where something was added, removed or swapped, so the agent can label it and show the original beside it."

## 5. The delivery note
"Write a short delivery note listing each file I'm sending, what I changed, which tool or model I used for each change, and that every original is kept unchanged."

## 6. Who owns what, for the client
"Write a friendly three-sentence message telling a client that any part filled in purely by AI may not be covered by copyright, that my own edits and choices are what copyright can cover, and that this is not legal advice."
```

### practice-brief.md
```
# Made-up practice brief (2026-12-22)

Made-up practice brief. Not a real client, business or person.

- Business: "Fernhill Candle Co.", a made-up small candle shop.
- Job: retouch twelve product photos of three candle jars for a web shop.
- Fixes: dust and marks, straight horizons, true colours, a plain white background.
- Rules: never change the candles' shape, size, colour or label; no people in the photos.
- Sizes: 2000 x 2000 pixels, JPEG, plus the untouched originals.
- Deadline: four days.
- Deliver: the edited files, the originals named to match, and a note saying what you changed and which tool or model you used.
```
