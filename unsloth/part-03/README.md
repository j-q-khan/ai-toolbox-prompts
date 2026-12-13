# Fine-Tune with Unsloth, Part 3: Gemma 4 on an 8 GB GPU

Files for the video "Unsloth Gemma 4: Fine-Tune Gemma 4 on an 8 GB GPU". Written from Unsloth's docs and notebooks, Google's Gemma 4 model card, Google's Colab FAQ and Ollama's docs, all checked on 12 December 2026. Nothing here was run for the video, and nothing here trains anything on its own: the training happens in Unsloth Desktop, or in Unsloth Studio's free Colab notebook, and you do that yourself.

Not affiliated with Unsloth AI, Google, Hugging Face, ggml-org or llama.cpp, Ollama, LM Studio or Open WebUI.

## What's here

- `gemma4_e2b_checklist.md`: size → card → template → settings → expected loss → compare → export → licence, each step with the source's own words and link.
- `data/messages.jsonl`: 30 **invented** baking-help chats, one per line, in the `messages` format (one `user` message, then one `assistant` reply in a "Short answer / Why / Try this" style). No thinking notes. They show the format only: Unsloth's datasets guide asks for "a bare minimum of at least 100 rows of data".
- `BUILD-PROMPT.md`: a prompt for Claude Code (or another assistant that can run commands) that sets these files up, checks your card and your examples, and prints the clicks. It installs and trains nothing.

## Who it's for

You've run an open model and you have an 8 GB graphics card, or none. You want to fine-tune Gemma 4, Google's open model family, without renting a bigger card. Training on your own card: Unsloth's Gemma 4 guide names NVIDIA ("Intel, MLX and AMD training support coming this month"), while its requirements page lists NVIDIA, AMD, Intel and Mac; check both on your day. No suitable card: use the Colab route.

## Two routes

1. **Your own card (Unsloth Desktop).** Download from https://unsloth.ai/download . Train tab → type Gemma 4 in the model box → `unsloth/gemma-4-E2B-it` → Method LoRA → the upload box beside Dataset → `data/messages.jsonl` (format `chatml`, or `auto`) → Start Training → Chat, Compare Mode → Export, GGUF / llama.cpp, Save Locally. Unsloth: "Gemma 4 E2B trains on 8GB VRAM" and "Gemma 4 E2B LoRA works on 8-10GB VRAM"; "E4B LoRA requires 17GB VRAM".
2. **No card (Google Colab).** Unsloth Studio's notebook: https://colab.research.google.com/github/unslothai/unsloth/blob/main/studio/Unsloth_Studio_Colab.ipynb . Runtime → Run all, then open the link it prints; the same screens follow. Google's FAQ (12 December 2026): free notebooks "can run for at most 12 hours", and "Colab does not publish these limits". Use a throwaway account.

## The three things that trip people up

- **Size.** On 8 GB, stay on E2B with a LoRA. E4B with a LoRA needs 17 GB (Unsloth).
- **The loss.** E2B and E4B can start at a loss of 13 to 15. Unsloth: "this is perfectly normal". A loss of 100 or 300 is the one to worry about (Unsloth: gradient accumulation miscounted, fixed in Unsloth and Unsloth Studio).
- **The template.** E2B and E4B use the plain `gemma-4` chat template; `gemma-4-thinking` is for 26B and 31B (Unsloth's tip). Run your exported file with the same template you trained with. In code, the guide's long recipe uses `gemma-4-thinking` because it's written for 26B-A4B: change it to `gemma-4` for E2B.

## Running your GGUF

- LM Studio or Ollama: see "Run Open Models, Part 1" (https://youtu.be/wNex6IjdhzI).
- Ollama: if your export folder has a Modelfile (Unsloth's saving-to-Ollama page says its code route writes one, with the training chat template), then in that folder (Ollama's Modelfile docs): `ollama create my-gemma4 -f ./Modelfile`, then `ollama run my-gemma4`. Unsloth's docs don't say whether the app's Export tab writes one; if it doesn't, load the GGUF in LM Studio instead (see the video above).
- Open WebUI (https://github.com/open-webui/open-webui) can put a chat page in front of Ollama; its licence is the "Open WebUI License" (BSD-style, with a branding clause).

## Your own data

Replace `data/messages.jsonl` with your own chats in the same shape: questions that really differ, replies in one style, no thinking notes, 100 rows or more. Never include personal data, real customer messages, passwords or API keys.

## Licence

- Gemma 4 E2B and E4B (`google/gemma-4-E2B-it`, `google/gemma-4-E4B-it`): Apache 2.0 on their model cards. You can modify and share your trained copy if a copy of the licence goes with it (sections 2 and 4(a)). Not legal advice.
- Unsloth: "Files under unsloth/*, tests/*, scripts/* are Apache 2.0 licensed. Files under studio/*, unsloth_cli/* which is optional to install are AGPLv3 licensed." Unsloth's notebooks: LGPL-3.0.
- These files: free to use and change.
