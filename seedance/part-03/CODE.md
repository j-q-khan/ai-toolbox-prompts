# Full code: Seedance 2.5 vs Kling 4.0 vs Veo 3.1: Which AI Video Model Should You Use?

This video's file, written 2026-12-07 from each maker's and venue's own pages, not run and nothing generated. The copyable file in `guide/seedance-github/part-03/` matches this block byte for byte, and `BUILD-PROMPT.md` carries the build prompt above. Save the block as a .md file with the name in its heading, in any text editor.

### seedance-kling-veo-table.md
```
# Seedance 2.5 vs Kling 4.0 vs Veo 3.1: side by side (checked 2026-12-07)

Every cell comes from the maker's or the venue's own page, fetched on 2026-12-07 (sources at the bottom). Nothing was signed up for or generated. Prices and limits change: check the site you'll use before you pay. Save this file as seedance-kling-veo-table.md in any text editor; paste the tables into the Claude model picker (BUILD-PROMPT.md) if you use it.

## The models

| | Seedance 2.5 | Kling 4.0 | Veo 3.1 |
|---|---|---|---|
| Maker | ByteDance (Seed) [1] | Kling (no maker named on kling.ai pages checked) [5] | Google [8] |
| Clip length | 4 to 30 s (BytePlus, Runway); up to 30 s in standard mode (Dreamina) [2][3][4] | 3 to 30 s [5] | 4, 6 or 8 s [9][10] |
| Longer clips | beta long-video mode up to 180 s (Dreamina, CapCut) [4] | not stated | Veo Extend retired in Flow on 2026-11-05 [10] |
| Sound | "30-second audio-video clips in a single pass" [1] | "Stereo, 2-channel" [5] | "video with audio" [8] |
| Frame rate | not stated for output | not stated | 24 FPS (Google Cloud) [9] |

## Resolution: always name the site

| Model, site | Resolution |
|---|---|
| Seedance 2.5, Runway | 480p, 720p, 1080p, 4K [3] |
| Seedance 2.5, BytePlus API (not available in the United States) | 480p, 720p, 1080p, 4K [2][12] |
| Seedance 2.5, CapCut | "native 4K resolution at up to 30 seconds in standard mode" [13] |
| Seedance 2.5, fal | 480p, 720p, 1080p, 4K [14] |
| Seedance 2.5, Dreamina unlimited offer | 480p / 720p; up to 1080p on Ultra quarterly / annual [15] |
| Kling 4.0, Kling | 720p / 1080p / 4K [5] |
| Veo 3.1, Google Cloud (developers) | 720p, 1080p, 4K [9] |
| Veo 3.1 Lite, Google Flow | 720p [10] |

## One 5-second clip at 720p (was, when checked on 2026-12-07)

| Model, site | Price | Whose figure |
|---|---|---|
| Kling 4.0, Kling API | $0.157 a second, about $0.785 a clip | rate from Kling [6]; clip total our arithmetic |
| Seedance 2.5, Runway API | $1.50 a clip (150 credits; minimum 80 credits a generation) | Runway's developer page [3] |
| Seedance 2.5, BytePlus | $1.156 a clip (not available in the United States) | BytePlus's table [11][12] |
| Seedance 2.5, fal | about $0.4730 a second, about $2.37 a clip | rate from fal [14]; clip total our arithmetic |
| Veo 3.1 Lite, Google Flow | 10 credits a clip of 4, 6 or 8 s (5 on Google AI Ultra) | Flow help [10] |

Free tries (as the pages word them):
- Google Flow: "With or without a subscription, you receive 50 Google Flow credits per day." By our arithmetic that's 5 Veo 3.1 Lite clips. But "During peak hours, roughly 2 PM to 5 PM UTC, you may not be able to generate videos without a subscription." [10]
- Kling: "free-tier exports generally include a watermark". [7]
- Dreamina: see Part 2's cost sheet (seedance/part-02/seedance-cost-sheet.md).

Where you use each one:
- Seedance 2.5: Dreamina (ByteDance's site; its pages don't say plainly that US accounts get 2.5), CapCut ("as it becomes available in your region"), Runway, fal, and the BytePlus API (not in the United States).
- Kling 4.0: Kling's own site and its API.
- Veo 3.1: Google Flow (Veo 3.1 Lite) and, for developers, Google Cloud. Google says "Gemini Omni will replace Veo in the Gemini app" [8b]; the Gemini API's Veo 3.1 preview models were shut down on 2026-10-22 [16].

## Which model? A checklist

1. Clip longer than 8 seconds? Look at Seedance 2.5 or Kling 4.0, not Veo 3.1.
2. Need 4K? Check that the site you'll use lists 4K for that model (see the resolution table), not just the model's own page.
3. In the United States? Skip BytePlus. If Seedance 2.5 isn't in your Dreamina model menu, try Runway.
4. Writing code? An API (Kling's, Runway's, fal's, or Google Cloud for Veo) prices per second or per clip.
5. Want to test for free first? Google Flow's daily credits cover Veo 3.1 Lite clips (outside peak hours, without a subscription).
6. Before you press Generate: check the length, resolution and price the site shows.
7. Never upload a real person's photo or use anyone's likeness.

## Sources (all fetched 2026-12-07)

[1] https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5
[2] https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md
[3] https://dev.runwayml.com/learn/seedance-2-5-api
[4] https://dreamina.capcut.com/seedance/seedance-2-5
[5] https://kling.ai/quickstart/kling-4-model-user-guide
[6] https://kling.ai/document-api/pricing/base/video.md
[7] https://kling.ai/explore/kling_ai_daily_free_credits
[8] https://deepmind.google/models/veo/
[8b] https://gemini.google/us/overview/video-generation/?hl=en
[9] https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate
[10] https://support.google.com/flow/answer/16526234?hl=en
[11] https://docs.byteplus.com/docs/en/modelark/model-pricing.md
[12] https://byteplus.com/en/blog/dreamina-seedance2-5
[13] https://www.capcut.com/features/seedance-2-5-for-video-editor
[14] https://fal.ai/models/bytedance/seedance-2.5/text-to-video
[15] https://dreamina.capcut.com/resource/dreamina-unlimited
[16] https://aistudio.google.com/docs/veo
```
