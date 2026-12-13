# Fine-Tune with Unsloth, Part 1: your first fine-tune with no code

Files for the video "Unsloth Tutorial: Fine-Tune Your First AI Model With No Code". Written from Unsloth's docs and the Qwen3.5-2B model card, checked 2026-12-12. Nothing here was run for the video.

## What's here
- `sample-dataset.jsonl`: 30 chats about houseplants, **invented for this video**. One chat per line, in the `messages` format (one `user` message, then one `assistant` message). Every reply keeps one style: "Short answer", "Why", "Next step". It shows the format; it is not enough data. Unsloth's datasets guide asks for "a bare minimum of at least 100 rows", and over 1,000 for its best results.
- `first-finetune-checklist.md`: every step, hardware to export, with the docs link for each.
- `BUILD-PROMPT.md`: a prompt for Claude Code or another assistant that can run commands. It sets up these files, checks the dataset and your hardware, and prints the clicks. It installs and trains nothing.

## How to use it
1. Install Unsloth Desktop from https://unsloth.ai/download (or open Unsloth's free Studio notebook on Google Colab if you have no NVIDIA card or Mac).
2. Train tab: the Model box, `Qwen/Qwen3.5-2B`; Method LoRA (16-bit).
3. The upload box beside Dataset ("Or upload a local file"): `sample-dataset.jsonl`; format auto if the app asks.
4. Set Max Steps 0, Epochs 3 and the learning rate the screen recommends for LoRA (2e-4); if you run out of memory, set Batch Size to 1, 2 or 3.
5. Start Training, then Chat, Compare, and your run from the Fine-tuned tab.
6. Export: GGUF / llama.cpp, Save Locally. Run it in Ollama or LM Studio with the same chat template you trained with (in LM Studio: My Models, the gear, Prompt Template).

## Your own data
Copy the format line for line. Write questions that really differ from each other, and replies in the one style you want the model to learn. Aim for at least 100 examples. Never include personal data, real customer messages, passwords or API keys. If you use a Hugging Face dataset instead, check its licence on its page.

## Licences
- Unsloth: "Files under unsloth/*, tests/*, scripts/* are Apache 2.0 licensed. Files under studio/*, unsloth_cli/* which is optional to install are AGPLv3 licensed." (Unsloth's LICENSE file, 2026-12-12)
- Qwen3.5-2B: Apache 2.0 (model card, 2026-12-12). The Apache License 2.0 lets you "reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute" the work, and says "You must give any other recipients of the Work or Derivative Works a copy of this License". Read the licence itself; this is not legal advice.
- These files: free to use and change.

Not affiliated with Unsloth AI, Alibaba Cloud or Qwen, Google, Hugging Face, NVIDIA, Apple, ggml-org, Ollama or LM Studio.
