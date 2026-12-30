# Claude build prompt: GLM 5.2 vs Claude Opus 4.8: Cost and Coding Quality Compared

Part 2 of the GLM AI series. Copy everything below the line into Claude Code or another A.I. assistant that can run commands on your computer.

What it does: asks how big your jobs are and how many you run, then works out what they would cost on GLM 5.2, Claude Opus 4.8 (and its batch rate) and Claude Opus 5.6 from the official list prices, showing every sum, and tells you which suits your jobs, using Z.ai's own benchmark numbers said as Z.ai's. If you say yes and paste the price sheet from this folder, it saves it to your Documents folder.
What you need: Claude Code or a similar assistant. Nothing else: no account, no key.
Safety: it installs, downloads and signs in to nothing, calls no model, spends no money, never asks for an API key, and changes no file except the one price sheet, and only after your yes.

To save the price sheet yourself instead (its text is `glm-5-2-vs-opus-4-8-cost.md` in this folder, written by us from Z.ai's and Anthropic's pages listed in SOURCES.md, checked 2026-12-30):
- Windows: open Notepad, paste the text, choose File, Save As, set "Save as type" to "All files" and name it `glm-5-2-vs-opus-4-8-cost.md`. Or copy the text, open PowerShell and run: `Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\glm-5-2-vs-opus-4-8-cost.md"`
- Mac: open TextEdit, choose Format, Make Plain Text, paste the text and save it as `glm-5-2-vs-opus-4-8-cost.md` in Documents. Or copy the text, open Terminal and run: `pbpaste | tee ~/Documents/glm-5-2-vs-opus-4-8-cost.md`

---

Use this in Claude Code or any A.I. assistant that can run commands on my computer. Help me work out what my own jobs would cost on GLM 5.2 and on Claude Opus 4.8, explaining each step in plain words before you do it. Written from Z.ai's and Anthropic's official pages, checked 2026-12-30. Nothing here was run for the video.
Steps, in order:
1. Explain in two sentences what a token is (a small piece of text, often part of a word) and that both makers charge one price per million tokens I send (input) and another per million the model writes (output).
2. Ask me, one at a time: (a) roughly how many tokens one of my jobs sends and how many it gets back, or, if I don't know, what the job is (for example "a long coding session on a big codebase") so we can pick a rough size together, and say plainly that it's a rough guess; (b) how many such jobs I run a month.
3. Work out the cost per job and per month on each, showing the sum line by line, from these list prices per 1 million tokens (input / output), checked 2026-12-30: GLM 5.2 $1.40 / $4.40 (Z.ai, https://docs.z.ai/guides/overview/pricing); Claude Opus 4.8 $5 / $25 (Anthropic, https://platform.claude.com/docs/en/about-claude/pricing); Claude Opus 4.8 batch $2.50 / $12.50 (requests sent in bulk and collected later); Claude Opus 5.6 $4 / $20 (Anthropic's newer model). Example to check your sums: 1M in + 200K out is $2.28 on GLM 5.2, $10.00 on Opus 4.8, $5.00 on Opus 4.8 batch and $8.00 on Opus 5.6.
4. Tell me the cost is a guide, not a quote: if one model writes more tokens for the same job, it costs more, and prices change, so check both pages before I rely on them.
5. Tell me what Z.ai's own benchmark table says (https://huggingface.co/zai-org/GLM-5.2), as Z.ai's numbers, not a test of ours: nearly level on FrontierSWE (74.4 vs 75.1), Opus 4.8 ahead on SWE-bench Pro (69.2 vs 62.1) and SWE-Marathon (26.0 vs 13.0), GLM 5.2 ahead on the AIME 2026 maths contest (99.2 vs 95.7), while Opus 4.8 is ahead on both HMMT maths contests. Then, in two or three plain sentences, say which suits my jobs and why: GLM 5.2 when cost per token matters most and I can check its work; Opus when tricky fixes in existing code have to be right (SWE-bench Pro, for example, is where Z.ai's table shows Opus 4.8 ahead).
6. Ask whether I want the price sheet saved. Only if I say yes, ask me to paste the text of glm-5-2-vs-opus-4-8-cost.md (from the GitHub folder linked in the video's description), show me the exact path first (glm-5-2-vs-opus-4-8-cost.md in my Documents folder), save it exactly as I pasted it, and tell me where it went. If I say no, save nothing.
Safety: don't install, download, sign up for or sign in to anything, don't ask for or print any API key, don't call any model or spend any money, and don't change any file except the one in step 6, and only after my yes.
Output: my cost per job and per month on each model, with the sums, which one suits my jobs and why, and whether the price sheet was saved.
