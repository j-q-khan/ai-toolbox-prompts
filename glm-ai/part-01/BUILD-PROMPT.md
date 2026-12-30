# Claude build prompt: GLM 5.2 vs 5.3 vs 5.4: Which GLM AI Model Should You Use?

Part 1 of the GLM AI series. Copy everything below the line into Claude Code or another A.I. assistant that can run commands on your computer.

What it does: asks you four questions and tells you which GLM model to use (GLM-5.4, GLM-5.3, GLM-5.3-Flash or GLM-5.2), with its official page and the model name exactly as Z.ai's docs write it. If you say yes and paste the chooser text from this folder, it saves it to your Documents folder.
What you need: Claude Code or a similar assistant. Nothing else: no account, no key.
Safety: it installs, downloads and signs in to nothing, never asks for an API key, and changes no file except the one chooser file, and only after your yes.

To save the chooser yourself instead (its text is `which-glm-should-i-use.md` in this folder, written by us from Z.ai's pages listed in SOURCES.md, checked 2026-12-30):
- Windows: open Notepad, paste the text, choose File, Save As, set "Save as type" to "All files" and name it `which-glm-should-i-use.md`. Or copy the text, open PowerShell and run: `Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\which-glm-should-i-use.md"`
- Mac: open TextEdit, choose Format, Make Plain Text, paste the text and save it as `which-glm-should-i-use.md` in Documents. Or copy the text, open Terminal and run: `pbpaste | tee ~/Documents/which-glm-should-i-use.md`

---

Use this in Claude Code or any A.I. assistant that can run commands on your computer. It asks you four questions and tells you which GLM to use, with the official page and the model name to type. It changes nothing without your OK: the only thing it can do on your computer is save the chooser file, and only if you say yes. Written from the pages in Sources, checked 2026-12-30. Nothing here was run for the video.

Goal: help me pick one GLM model (GLM-5.4, GLM-5.3, GLM-5.3-Flash or GLM-5.2) using the "Which GLM should I use?" chooser in step 2, explaining each step in plain words before you do it.
Steps, in order:
1. Ask me these four questions, one at a time, and wait for each answer: (a) Will I send it pictures, screenshots, video or files, or text only? (b) Will I use it through Z.ai's pay-per-token API, through the GLM Coding Plan, or do I want to download the model files myself? (c) Is cost my main worry, or getting the strongest answers? (d) Does my company, or a group it belongs to, sell access to AI models as a service, and if so, is the group's revenue over 1 billion US dollars, or over 10 billion?
2. Pick my model from the chooser. Pictures, video or files in: GLM-5.3-Flash (cheapest) or GLM-5.4. Text only and Z.ai's newest flagship: GLM-5.4. Cost first: GLM-5.3-Flash. Coding Plan: GLM-5.4, GLM-5.3 or GLM-5.3-Flash (the plan does not include GLM-5.2). Downloading files with the plainest licence: GLM-5.2 (the full-size one) or GLM-5.3-Flash (smaller), both MIT. If my answer to (d) is over 1 billion US dollars, tell me that GLM-5.4's licence requires Z.ai's security review before commercial use; if it is over 10 billion, tell me GLM-5.3's licence requires it too. In either case, tell me to read the LICENSE file and get legal advice. Explain your pick in two or three plain sentences, and say that GLM-5.3 costs the same per token as GLM-5.4, uses more Coding Plan credits, and that Z.ai publishes no test of the two against each other.
3. Tell me the official page for my pick and the model name exactly as Z.ai's docs write it: glm-5.4 (https://docs.z.ai/guides/llm/glm-5.4), glm-5.3 (https://docs.z.ai/guides/llm/glm-5.3), glm-5.3-flash (https://docs.z.ai/guides/vlm/glm-5.3-flash) or glm-5.2 (https://docs.z.ai/guides/llm/glm-5.2), plus the pricing page https://docs.z.ai/guides/overview/pricing. Say that prices were checked on 2026-12-30 and may have changed.
4. If I'll download the files myself, tell me plainly that no ordinary computer runs the 744B models, that GLM-5.3-Flash is the realistic route and is still big, and give me https://huggingface.co/zai-org.
5. Ask me whether I want a copy of the one-page chooser saved. Only if I say yes, ask me to paste the text of which-glm-should-i-use.md (from the GitHub folder linked in the video's description), show me the exact path first (which-glm-should-i-use.md in my Documents folder), save it exactly as I pasted it, and tell me where it went. If I say no, save nothing.
Safety: don't install, download, sign up for or sign in to anything, don't open any website for me, don't ask for or print any API key, and don't change any file or setting except the one file in step 5, and only after my yes.
Output: my pick, why in two or three sentences, its model name and official page, and whether the chooser file was saved.
