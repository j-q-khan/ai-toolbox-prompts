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
