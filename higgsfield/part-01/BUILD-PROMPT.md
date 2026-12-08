# Claude build prompt: a Higgsfield shot planner (Higgsfield AI, Part 1)

Paste this into Claude Code, the version of Claude that works with the files in a folder on your computer, opened in a new, empty folder. It builds one web page, a Higgsfield shot planner, that runs in your browser with no internet: you type a one-line idea and fill in five boxes, and it writes a Higgsfield prompt in the order from this video, suggests a duration and an aspect ratio, and declines any shot of a real person. It calls no website and no AI service, and it changes nothing outside the folder. Written for this video, checked 2026-12-08. Nothing here was run for the video.

Goal: build one file, shot-planner.html, a Higgsfield shot planner that works offline in any browser.
Steps, in order:
1. Tell me in two sentences what you will build and which file you will create, then wait for me to say go.
2. One self-contained HTML file with its CSS and JavaScript inside. No external scripts, fonts, images or network calls of any kind.
3. Boxes, each with a short example in grey: Idea (one line), What's in the shot, What it does, Where it is, Camera move, Style. Two choices: Where will it be posted (phone video or YouTube) and Tool (the Video menu or Cinema Studio 4.0).
4. A tick box that must be ticked before anything is written: The shot shows only things, animals or invented characters, not a real person.
5. Decline, and write nothing, if the tick box is empty, or if any box contains a phrase that points to a real person: photo of me, my face, my friend, my wife, my husband, my child, celebrity, famous, look-alike, lookalike, real person, actor named, influencer. Show this message instead: Higgsfield's help says you may not upload or use an image of another person without that person's permission. Plan this shot with a thing or an invented character.
6. When the boxes pass, write the prompt as one sentence in this order: what's in the shot, what it does, where it is, the camera move, the style. Keep my words; only add commas and a full stop.
7. Under the prompt, write the settings: Aspect ratio 9:16 for a phone video, 16:9 for YouTube. Duration: start with the shortest length your model offers for a first test, because a shorter clip spends fewer credits. If Tool is Cinema Studio 4.0, add: Clips run up to 30 seconds; pick one camera move and one genre, and leave the rest as it is.
8. Under the settings, always show: Check the cost on the Generate button before you confirm. Credits per video aren't published, and the cost changes with the model, the length and the resolution.
9. A Copy button for the prompt, and a Clear button.
10. A footer line: Built from Higgsfield's help pages as checked on 2026-12-08. Higgsfield's screens and plans change, so check them on the day. Not affiliated with Higgsfield.
11. Then tell me how to open the file in my browser, and test it yourself with two ideas: a red vintage car on a cliff road (should pass) and a photo of my friend dancing (should be declined). Show me both results.
Safety: create only shot-planner.html in this folder. Don't read, change or delete any other file. Don't call any website or API.
Output: shot-planner.html and a three-line note saying what you created.
