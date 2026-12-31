# Full code: 10 Open-Source Repos for AI Influencers

One file from this video: a checklist of the ten repos, with both licences, the hardware and the catch. Written from each repo's own page, checked 2026-12-31; nothing was installed.

### repo-checklist.md
```
# 10 open-source repos for an AI influencer: licences, hardware and the catch
# From each repo's own page, checked 2026-12-31. Open the page again on the day.
# General information, not legal advice. "Code" is the program; "model" is the file it loads.
# Both need to allow commercial use before a brand uses them. Stars are GitHub's count on 2026-12-31.

## Her pictures
1. Invoke  https://github.com/invoke-ai/InvokeAI
   Job: make and touch up pictures in an app. For: your first try.
   Code: Apache-2.0. Model: depends on the one you install; Invoke's table lists each licence.
   Start with Z-Image (Apache 2.0, about 8 GB of graphics memory).
   Hardware: a Mac with an Apple chip (macOS 14 or later, 16 GB of memory or more recommended), or an Nvidia, AMD or Intel Arc card.
   Clicks: invoke.ai, Download Invoke; Install in the launcher; create the account; Models, Z-Image, Install Z-Image;
     in the Generate panel, choose Z-Image under Model, type in the Prompt box, press Invoke.
   Catch: some models in the same list are non-commercial or research only.
   Release: v7.0.2, 2026-12-30. Stars: 29,543.
2. ComfyUI  https://github.com/Comfy-Org/ComfyUI
   Job: save the steps for a picture or clip and run them again. For: the same kind of post every week.
   Code: GPL-3.0. Model: depends on the one you load.
   Catch: more to learn than Invoke. Add-ons from the community are other people's code.
   Release: v0.50.0, 2026-12-23. Stars: 154,120.

## The first picture prompt (swap in your own character and product)
An invented adult woman in her thirties, not based on any real person, short auburn hair, round glasses, green work jacket, standing in a bright kitchen, holding a steel travel mug at chest height. Realistic photo, natural light. No lettering.

## The same face
3. Qwen-Image  https://github.com/QwenLM/Qwen-Image
   Job: put her in a new scene or outfit, with your product, from a picture of each. For: one approved picture, many posts.
   Where: in Invoke, install the Qwen Image bundle, then add the pictures as reference images (up to five).
   Code: Apache-2.0. Model: Qwen-Image-Edit-2511 and Qwen-Image are Apache-2.0.
   Catch: Qwen-Image-2.1 is newer, but non-commercial unless you get a licence from its makers.
     https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
     Compare the product in the picture with the real one before you post.
   Hardware: the README gives no figure. Invoke lists the full download as about 40 GB, with smaller builds.
   Release: none on GitHub; last change 2026-02-10. Stars: 8,575.
4. OmniGen2  https://github.com/VectorSpaceLab/OmniGen2
   Job: add your product to her picture from a second photo. For: a second choice, once you've asked about the licence.
   Prompt pattern: "she ..., maintaining her facial features, hairstyle, and other attributes."
   Code: Apache-2.0. Model: labelled Apache-2.0 by its makers, but NOT SETTLED for a brand. One part comes from
     Qwen2.5-VL-3B, whose own licence is non-commercial. Ask OmniGen2's makers before business use.
     https://arxiv.org/abs/2506.18871 and https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
   Catch: it "sometimes produces objects that differ from the original ones", so compare the product.
   Hardware: about 17 GB of graphics memory, or less with its slower settings.
   Release: none on GitHub; last change 2026-03-20. Stars: 4,123.
5. AI Toolkit  https://github.com/ostris/ai-toolkit
   Job: train a small add-on file (a LoRA) on her pictures. For: a presenter you post often.
   Code: MIT. Model: depends on the one you train on. Choose Qwen-Image or Wan 2.2 (Apache-2.0), not Qwen-Image-2.1.
     Its FLUX.1 dev example uses a non-commercial model.
   Catch: the installer is marked experimental. Train only on pictures you're allowed to use that way:
     check the terms of the tool that made them.
   Hardware: the manual install asks for an "Nvidia GPU with enough ram to do what you need".
   Release: none on GitHub; last change 2026-12-31. Stars: 13,029.

## Moving and talking
6. Wan2.2  https://github.com/Wan-Video/Wan2.2
   Job: turn her picture into a clip; a second model makes a talking clip from a picture and a voice file.
   For: short clips of her with the product.
   Code: Apache-2.0. Model: Apache-2.0.
   Hardware, its own guide: at least 24 GB of graphics memory for the smallest model, 80 GB for the larger ones.
   Hardware, smaller builds in Invoke: its README lists 6 GB as the minimum, and its requirements page 8 GB
     (6 GB for the smallest build). Different builds, so don't compare.
   Catch: don't use its "replacement" mode on footage of a real person.
   Release: none on GitHub; last change 2026-09-21. Stars: 21,776.
7. kokoro-onnx  https://github.com/thewh1teagle/kokoro-onnx
   Job: turn her script into speech with one ready-made voice, the same in every video. For: any video where she talks.
   Code: MIT. Model and voices: Apache-2.0. Two parts it installs are GPL-3.0.
   Hardware: runs without a graphics card.
   Catch: set up with typed commands. Listen to every line before you use it.
   Release: model files only, v1.1, published 2025-03-01 (files updated 2026-08-18). Stars: 3,031.
8. InfiniteTalk  https://github.com/MeiGen-AI/InfiniteTalk
   Job: a talking clip from her picture and a voice file, "up to 1 minute". For: product explainers.
   Code: Apache-2.0. Model: Apache-2.0.
   Hardware: the README gives no figure, and has a low-memory setting.
   Catch: in our view the hardest setup here. Its README has you install conda, PyTorch, xformers, flash-attn and
     FFmpeg by hand. Use her picture and a ready-made voice, never video of a person.
   Release: none on GitHub; last change 2026-05-22. Stars: 8,649.

## Captions and posting
9. WhisperX  https://github.com/m-bain/whisperX
   Job: a caption file (.srt) from her clip, timed word by word. YouTube accepts .srt files.
   For: every clip with speech.
   Code: BSD-2-Clause. Model: Whisper's are MIT.
   Hardware: under 8 GB of graphics memory for the large model, or slower without a card.
   Catch: set up with typed commands. Skip speaker labels: they need an extra account and agreement.
   Release: v3.8.6, 2026-05-25. Stars: 27,318.
10. Postiz  https://github.com/gitroomhq/postiz-app
   Job: plan her Instagram, TikTok and YouTube posts on one calendar. For: posting several times a week.
   Code: AGPL-3.0. If you change it and offer it to others online, you have to share your changes. No model.
   Catch: to run it yourself, you create an app with each platform, and approval "can take weeks".
     The hosted version is a paid subscription.
   Release: v2.31.0, 2026-12-23, titled "security update, upgrade now". Keep it updated. Stars: 44,926.

## Before you post
[ ] An invented adult, fully clothed, not based on a real person
[ ] The code licence, the model licence and the licence of any model it's built on all allow business use
[ ] The product in the picture matches the real one
[ ] The platform's AI label is on (Instagram: edit profile, AI-generated profile)
[ ] The profile says the presenter is generated
[ ] The presenter describes the product and makes no claim to have used it
```
