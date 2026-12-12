# Train an image LoRA with AI Toolkit on a rented GPU, then delete the machine

Files for "LoRA Training Tutorial: Train an Image LoRA With AI Toolkit on a Rented GPU" (Fine-Tune an LLM series, Part 3). Written on 12 December 2026 from the makers' docs and AI Toolkit's own source. **Nothing here was run for the video**: nothing was rented, trained or downloaded, and every sample image in the video is an illustration, labelled as one.

| File | What it is |
|---|---|
| `job_config.yaml` | The AI Toolkit job the video sets up: Z-Image (Apache 2.0), trigger word `pixicon`, rank 32, 3,000 steps, a checkpoint and samples every 250 steps. Built from AI Toolkit's example config, its UI defaults and its Z-Image defaults, with their comments. |
| `captions_example.txt` | What the caption files look like (one `.txt` per picture, same name), and how the trigger word gets in. |
| `checklist.md` | Rent → train → download → **delete**, step by step, with the price and the exact Runpod buttons. |
| `BUILD-PROMPT.md` | A prompt for Claude Code (or a similar assistant) that picks the 25 pictures, downloads them with their captions and zips them on your own computer. It rents nothing and asks for no keys. |

## The pieces, and their licences
- **AI Toolkit** by Ostris (MIT): https://github.com/ostris/ai-toolkit . Its web UI runs on port 8675. On a cloud machine its README says: "I highly recommend securing it with an auth token", set with the environment variable `AI_TOOLKIT_AUTH`.
- **Z-Image** by Tongyi-MAI (Apache 2.0, per its model card): https://huggingface.co/Tongyi-MAI/Z-Image . The card calls it "a good base for LoRA training". AI Toolkit also offers FLUX.1-dev, whose licence is non-commercial.
- **The pictures**: Krea 2 Pixel Art 16x16 synthetic icons, CC0 1.0: https://huggingface.co/datasets/Angais/krea-2-pixelart-16x16-synthetic . Every picture is AI-generated and comes with a caption file. It's one style by design, which is what a style LoRA needs. We pick 25 objects and skip the "creature" group: no people, faces or characters.
- **Runpod**, to rent the GPU: https://www.runpod.io/pricing . An RTX 4090 with 24 GB of VRAM was $0.89 an hour on Secure Cloud ($0.34 on Community Cloud) when checked, on 12 December 2026. Pods bill by the second, and a stopped pod still bills for its storage, so the checklist ends with Terminate.

## Why 24 GB
AI Toolkit's example configs are written for 24 GB cards (`train_lora_flux_24gb.yaml`, `train_lora_qwen_image_24gb.yaml`). No AI Toolkit page gives a Z-Image training figure, so 24 GB is the safe pick, not a quoted minimum. The config keeps the UI's Z-Image memory savers on (8-bit, low VRAM).

## The settings, in one line each
- **Trigger word** `pixicon`: a made-up word that switches the LoRA on. AI Toolkit adds it to every caption that lacks it. Caching text embeddings stays off, because AI Toolkit's example says "Trigger words will not work when caching text embeddings".
- **Steps** 3,000: the UI's default; AI Toolkit's example says "500 - 4000 is a good range".
- **Linear Rank** 32: how much room the LoRA has to learn; the UI's default.
- **Learning rate** 0.0001: the default in both the example and the UI.
- **Save Every / Sample Every** 250: a checkpoint and a set of sample pictures every 250 steps; it keeps the last 4 checkpoints.

## The mistake
If the later samples get worse, or start copying your training pictures, that's overfitting: too many steps. Download an earlier checkpoint instead. And keep the set to one style (Unsloth's docs: "Keep the set to one style or one subject").

## Other open-source trainers
kohya_ss (Apache 2.0), OneTrainer (AGPL-3.0), Hugging Face diffusers (Apache 2.0, LoRA training scripts) and Unsloth (core Apache 2.0, Studio and CLI AGPLv3; it trains image LoRAs too). ComfyUI (GPL-3.0) loads the result.

## Safety
- A throwaway Runpod account with a little credit; no real keys or personal files on the pod.
- A long password of your own for `AI_TOOLKIT_AUTH`. The repo's `docker-compose.yml` falls back to the word `password` when it isn't set.
- Download the LoRA, then **Stop and Terminate** the pod, every time.

Not affiliated with Ostris, Runpod, Tongyi-MAI, Hugging Face, NVIDIA, Unsloth, Comfy Org, kohya_ss, OneTrainer, Krea or Black Forest Labs.
