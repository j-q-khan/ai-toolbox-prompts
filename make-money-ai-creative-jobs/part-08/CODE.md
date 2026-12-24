# Full code: AI Photo Editing for Clients: Retouch Product Photos, One Full Job | Make Money with AI



### product-photo-brief-template.md
```
# Product photo retouching job: the brief template (2026-12-23)

From "AI Photo Editing for Clients: Retouch Product Photos, One Full Job | Make Money with AI" (How to Make Money with AI, Creative Jobs, Part 8).
Fill this in with the client before you start, and get their yes in writing. Nothing here is legal advice.

## The brief
- Shop name:
- Products, and how many photos of each:
- What to fix (dust and marks, straightening, light, true colour, background):
- What must never change: the product's shape, size, colour, pattern, finish, material, label and what comes with it.
- Background (for example plain white):
- Size in pixels and file type (for example 2000 x 2000 pixels, JPEG):
- Where the photos will be listed (own shop, Google, eBay, another marketplace), so you can check that place's image rules:
- Is AI allowed on this job? For what (for example background removal)?
- The untouched originals come back with the edits, named to match: yes
- Rounds of changes (sets of changes included):
- Deadline:

## Made-up practice brief (not a real client, business or person)
- Shop name: Fernhill Candle Co., a made-up small candle shop.
- Products: three candle jars, four photos of each: twelve photos.
- What to fix: dust and marks, straight horizons, true colours, a plain white background.
- What must never change: the jars' shape, size, wax colour, label and wick.
- Size and file type: 2000 x 2000 pixels, JPEG, plus the untouched originals.
- Where listed: the shop's own website and Google's shopping listings.
- AI: allowed for background removal only. Every other fix is made by hand.
- Rounds of changes: one.
- Deadline: four days.
```

### job-prompts.md
```
# Product photo job prompts (2026-12-23)

From "AI Photo Editing for Clients: Retouch Product Photos, One Full Job | Make Money with AI". For ChatGPT or Claude. The AI suggests; you decide. Use made-up photos or the client's own product photos only, never a real person's face, and never change what a product really looks like.

## 1. A retouch list from the brief
"Here is a client's brief for product photos: [paste]. Write a retouch list, every small fix in the order I'll make it (straightening, crop, light, dust, background). Rule: nothing about the product may change, not its shape, size, colour, pattern, finish, material or label. Mark anything in the brief that would break that rule, and leave it out."

## 2. Check the brief against the listing rules
"These photos will be listed on [place]. Here are that place's image rules, pasted from its own help page: [paste]. List anything in my brief or retouch list that would break them."

## 3. Check one finished photo against its original
"Here is the original described: [description]. Here is my finished photo described: [description]. List every difference. Flag anything that changes the product's colour, label, shape or edges, or any text, border or watermark I added."

## 4. The delivery note
"Write a short delivery note listing each file I'm sending, what I changed by hand, which parts a tool or model did (for example chaiNNer's background model cut out the jars), and that every original is included unchanged."

## 5. What copyright can and may not cover, for the client
"Write a friendly three-sentence message telling a client that copyright can cover my own edits and choices, that any part made purely by AI, or with too little human control, may not be covered by copyright, and that this is not legal advice."
```

### delivery-checklist.md
```
# Product photo retouching job: the delivery checklist (2026-12-23)

From "AI Photo Editing for Clients: Retouch Product Photos, One Full Job | Make Money with AI".
Nothing here is a promise of income or of clients, and nothing here is legal advice. Pages as checked on 2026-12-23; check them again.

## Making it
- [ ] The brief is agreed in writing (see product-photo-brief-template.md), including whether AI is allowed and where the photos will be listed.
- [ ] A retouch list from ChatGPT or Claude, with the rule on top: nothing about the product may change.
- [ ] darktable (GPL-3.0, https://github.com/darktable-org/darktable): open the shoot; double-click the first photo in the lighttable to reach the darkroom; straighten with rotate and perspective; crop with the aspect set to square; lift the light with exposure; heal each speck of dust with the retouch tool.
- [ ] Batch: back in the lighttable, history stack, selective copy, leaving retouch out; select the other photos; paste. (Plain copy takes the complete history stack, dust fixes included.) Then heal each photo's own dust by hand.
- [ ] Export into a new folder: file format JPEG, set size in pixels, 2000 x 2000. For pictures going online, darktable's manual suggests a quality of 90 (the default is 95).
- [ ] chaiNNer (GPL-3.0, still an early test version, so work on copies; https://github.com/chaiNNer-org/chaiNNer): Load Images (the exported folder) → Remove Background (needs the ONNX framework from its Dependency Manager; runs a u2net or isnet model from rembg, fed in by a Load Model node) → Create Color (a white image the same size) → Blend Images (the cut-out jar over the white) → Save Image (a new folder).
- [ ] Every model's licence checked before client work; skip any not for commercial use.
- [ ] Backup: RawTherapee (GPL-3.0), another raw editor, if darktable doesn't suit you. https://github.com/RawTherapee/RawTherapee

## Checks before sending
- [ ] Each finished photo beside its untouched original, at full size: the colour, every letter on the label, the edges (thin parts like a wick, see-through parts like glass). Anything changed or missing: redo it by hand.
- [ ] Google Merchant Center requirements (https://support.google.com/merchants/answer/6324350): no promotional text or overlays, no watermarks, no border; nothing shown that isn't sold together with the main product.
- [ ] Google Merchant Center best practices (same page): the photo "accurately reflects the exact color, pattern, finish, and material"; the product takes up 75% to 90% of the image; images of 1500 x 1500 pixels or more.
- [ ] If any part of an image was made with generative AI: Google's requirements say such images must carry metadata marking them as AI-generated; never remove it.
- [ ] eBay picture policy (https://www.ebay.com/help/policies/listing-policies/picture-policy?id=4370): no "Photos that don't accurately represent the item", no added borders, no added text, artwork or marketing material.
- [ ] Other marketplaces: read that place's own image rules on the day; don't rely on what you've heard.

## What clients offer (for your own pricing, not a promise)
- flconsole counted 1,220 new Photo Editing jobs on Upwork in the 30 days to November 25, 2026. Fixed-price offers: middle $50, middle half $15 to $150. Hourly offers: middle $22, middle half $14 to $26. These are what clients offer in posts, not what freelancers earn, and there is no figure for beginners. https://flconsole.com/upwork-jobs/photo-editing

## Where to look
- Example searches on a freelance site: "product photo editing", "white background product photos", "photo retouching". Check what each post wants before you reply.
- Winning clients in general: the Get Clients chapter of How to Make Money with AI.

## Saying you used AI
- [ ] One plain line in the delivery note, for example: "chaiNNer's background model cut out the jars. I made every other fix."
- [ ] If the client or the platform bans AI for this job, don't use it there.
- [ ] Copyright: the U.S. Copyright Office (Part 2, January 29, 2025) says the part made purely by AI, or with too little human control, may not be covered by copyright; your own edits and choices are what copyright can cover. If a tool fills in part of a photo, tell the client. Never tell a client they own, or can protect, the AI-made part.

## The honest part
- Most new freelancers wait weeks for a first job. AI makes the work faster, not automatic: every cut-out still needs your eyes.
- Practise on made-up shops first.
```
