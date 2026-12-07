# Full code: Seedance 2.5 Tutorial: Make Your First AI Video From Text or a Picture

This video's files, written 2026-12-07 from Dreamina's, CapCut's and BytePlus's own pages, not run and nothing generated. The copyable files in `guide/seedance-github/part-01/` match these blocks byte for byte, and `BUILD-PROMPT.md` carries the build prompt above. Save each block as a .md file with the name in its heading, in any text editor.

### seedance-prompt-template.md
```
# Seedance 2.5 prompt template (checked 2026-12-07)

Source: Dreamina's text to video guide, "Step 1: Describe the Scene With 5 Essentials" (https://dreamina.capcut.com/tools/text-to-video-ai, checked 2026-12-07). Save this file as seedance-prompt-template.md in any text editor, then copy one line at a time into Dreamina's AI Video prompt box.

Never use a photo or the likeness of a real person. The BytePlus docs say Seedance 2.5 does not accept reference images with real human faces, and Dreamina's rules bar "the unauthorized use of likeness". Use invented subjects, drawings, products or landscapes.

## The five essentials, plus sound

| Essential | What to write | Example |
|---|---|---|
| Subject | who or what is in it | a red paper boat |
| Action | what happens | sails down a rainy gutter |
| Setting | where it happens | a quiet street at dusk |
| Camera | how the camera moves | follows it low, close to the water |
| Style | the light and the look | soft orange evening light, realistic |
| Sound | a short sound line (Seedance makes sound with the picture) | rain and distant traffic |

Fill-in line:
[Subject] [action] [setting]. The camera [camera]. [Style]. Sound: [sound].

## Three example prompts (invented subjects)

1. Text to video, 16:9: A red paper boat sails down a rainy gutter on a quiet street at dusk. The camera follows it low, close to the water. Soft orange evening light, realistic. Sound: rain and distant traffic.
2. Text to video, 9:16: A ceramic coffee mug on a wooden counter slowly fills with steam as morning sun moves across it. The camera stays still, then pushes in. Warm, clean product-ad look. Sound: a soft pour and quiet cafe noise.
3. Image to video (upload your own drawing with "+"): The cartoon fox in the picture swishes its tail and blinks. The camera pushes in slowly. Keep the drawing's colours and style. Sound: birdsong and wind in grass.

## Settings to pick (Dreamina, checked 2026-12-07)

- Model menu: Dreamina Seedance 2.5 (the page warns a different model may be selected by default).
- Aspect ratio: 9:16 for phones, 16:9 for wide screens.
- Duration: start with a short draft; standard mode goes up to 30 seconds (a beta long-video mode goes to 180 seconds).
- Resolution: Dreamina's unlimited allowance lists 480p or 720p for Seedance 2.5 (1080p on Ultra quarterly or annual plans). 4K is listed on BytePlus, Runway and CapCut's page, not on that allowance.
- Check the credit cost Dreamina shows before you press Generate.

## Second take: one detail at a time

Check who's in it, the motion, the framing and the style. Change the one instruction that failed, and generate again.
```

### dreamina-click-path.md
```
# Dreamina click path for Seedance 2.5 (checked 2026-12-07)

Every step below is quoted from Dreamina's own pages, fetched on 2026-12-07. Dreamina's pages warn that settings can differ by model and account. No Dreamina help-centre article gives a click path; these come from Dreamina's tool pages. Save this file as dreamina-click-path.md in any text editor. Nothing here was run for the video.

## Text to video
Source: https://dreamina.capcut.com/tools/text-to-video-ai
1. "Step 1: Describe the Scene With 5 Essentials": "Open AI Video and describe the subject, action, setting, camera and visual style." "Add a short sound instruction when the selected model supports audio."
2. "Step 2: Choose the Format and Generate a First Draft": "choose the aspect ratio, duration and resolution. For the Seedance 2.5 workflow, select Dreamina Seedance 2.5 in the model menu; a different model may be selected by default." "Start with a short draft and check its displayed credit cost before generating."
3. "Step 3: Refine One Detail at a Time and Export": "Review the subject, motion, framing and style. Listen to the result if sound is part of the brief. Change one failed instruction or use a model-supported editing option".

## Image to video
Source: https://dreamina.capcut.com/tools/ai-video-generator-from-image
1. "Open Dreamina's "AI Video" and click "+" to upload the image. Add a detailed text prompt."
2. "Select "Dreamina Seedance 2.5" and customize available settings such as duration, resolution, and aspect ratio. You can also choose "Long video". Once done with settings, click "Generate"."
3. "Once satisfied, click "Download" to export."

## Short form
AI Video, then "+" (optional picture), then your prompt, then the model menu: Dreamina Seedance 2.5, then aspect ratio, duration and resolution, then Generate, then Download.

## Where else Seedance 2.5 is offered (checked 2026-12-07)
- CapCut (https://www.capcut.com/features/seedance-2-5-for-video-editor): "Launch CapCut's video editor, navigate to AI video generation, and select Seedance 2.5." "Seedance 2.5 appears as a selectable model as it becomes available in your region."
- Runway (https://dev.runwayml.com/learn/seedance-2-5-api), fal (https://fal.ai/models/bytedance/seedance-2.5/text-to-video) and Higgsfield (https://higgsfield.ai/pricing) list Seedance 2.5.
- BytePlus ModelArk, for developers (https://byteplus.com/en/blog/dreamina-seedance2-5): "BytePlus is not available in the United States."
- United States: Dreamina's pages don't say plainly that US accounts get Seedance 2.5. If it isn't in your model menu, try a partner site.

## Rules from the pages
- Real faces: "Dreamina-Seedance-2.5 series does not support directly uploading reference images or videos containing real human faces." (https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Likeness: Dreamina lists "the unauthorized use of likeness" among prohibited content (https://dreamina.capcut.com/resource/seedance-2-5-launch).
- Length: "up to 30 seconds in standard mode or extend them to 180 seconds with the beta long-video mode" (https://dreamina.capcut.com/seedance/seedance-2-5).
- Resolution on Dreamina's unlimited allowance: Seedance 2.5 "480p / 720p; up to 1080p on Ultra quarterly / annual" (https://dreamina.capcut.com/resource/dreamina-unlimited).
```
