# Full code: Grok AI Video Generator: How to Use Grok Imagine for Videos and Images

Written from xAI's own pages (checked 2026-11-30), not run for this video. Invented examples only.

### 1. grok-imagine-prompt-template.txt
```
# Grok Imagine prompt template (written 2026-11-30 from xAI's docs; invented examples only)
# Fill in the four parts in this order, then paste the finished sentence into grok.com/imagine or the Grok app.
# Use made-up characters and things you own. Not real people.
# The lines starting with # are notes for you: don't paste them.

# PART 1 - WHAT'S IN THE SHOT (subject): who or what it's about, its form, what holds it up, where.
#   xAI's guide: open with one sentence that names the subject, the form it is in, what holds or supports it, and the setting.
# PART 2 - THE LOOK AND THE LIGHT: the style, where the light comes from, bright enough to see the main thing.
# PART 3 - THE CAMERA (video only): following alongside, slowly pushing in, looking down from above.
# PART 4 - LENGTH AND SOUND (video only): how long, and what you want to hear.
#   The developer models make clips of 1 to 15 seconds; that's the API's limit. The app's own lengths aren't published.
#   xAI's docs: describe the shot, including camera movement, lighting, and sound.

# Example 1 - a picture from a sentence:
A small tin toy robot with a red key on its back, on a pale wooden desk in bright morning sun.

# Example 2 - a photo of a thing you own, brought to life (add the photo first; it becomes the first frame):
Steam curls up from the mug as the camera slowly pushes in, soft morning light, with the quiet clink of a spoon.

# Example 3 - a clip from words alone, all four parts:
A small red fox sitting in a folded paper boat, drifting down a calm stream in a storybook forest, soft watercolor look, warm sun from the left, the camera following alongside, gentle water sounds, six seconds.

# Say what you want to see ("brushed steel with fine lines"), not a long list of things to avoid ("not shiny").
# Nearly right? Edit instead: name one to three changes first, then one sentence keeping the same subject, angle, crop and prop placement.
# Save each prompt next to its picture. Next time, change only the detail that failed.
```

### 2. grok-imagine-fix-list.txt
```
# Grok Imagine fix list (written 2026-11-30 from xAI's help page and developer docs)
# The app's own on-screen messages aren't published on any xAI page we could open,
# so these are the words people search for, matched to what xAI's pages say.

LIMIT REACHED
- Grok's help page: "Hitting the weekly usage limit is not a hard stop."
- Paid features pause until your weekly limit resets. The free limits on Chat and Voice still apply.
- Check your reset date and time: Settings, then Usage (web or app).
- Or: upgrade, turn on Auto Top Up, or buy Extra Usage Credits (from $5, web only, when checked 2026-11-30).
- Video uses far more of the weekly pool than chat: make pictures first, then turn the best one into a clip.

ASKED FOR 720p, GOT 480p
- Grok's help page: "720p videos automatically fall back to 480p once you hit the 720p cap for your tier."

MODERATED (blocked)
- xAI's developer docs (written for API requests) list "content blocked by moderation" as one reason a video fails.
- Their advice: "Fix the request parameters or input media, then submit a new request."
- Change the prompt or the picture. Keep to made-up characters and things you own.
- xAI's rules: https://x.ai/legal/acceptable-use-policy

GENERATION FAILED
- xAI's developer docs (written for API requests): "temporarily overloaded" (retry later) or "an internal failure" (retry).
- Still failing? Grok's help page: "Use the Report an issue feature in the product."

THE WATERMARK
- Grok's help page: "There is no setting to remove the watermark."
- Removing, altering or obscuring it is prohibited under xAI's Acceptable Use Policy.
```
