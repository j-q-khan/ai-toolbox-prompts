# Fine-tune Qwen 3.8 27B on your own data, free, with Unsloth's Kaggle notebook

Files for "Unsloth Qwen 3.8: Fine-Tune Qwen 3.8 27B on Your Own Data for Free" (Fine-Tune with Unsloth, Part 2).
Written on 2026-12-12 from Unsloth's docs and notebook, Qwen's model card, and llama.cpp's and Ollama's docs.
**Nothing here was run for the video.** Test it on a throwaway Kaggle account with these invented examples first.
Not affiliated with Unsloth AI, Alibaba Cloud or Qwen, Google or Kaggle, Hugging Face, ggml-org or llama.cpp, Ollama, or LM Studio.

## What's here
- `qwen38_sft.py`: the training run for one Kaggle cell (memory check, 4-bit load, LoRA rank 8, Qwen's chat template, a reasoning-share check, training on the replies only, save only the LoRA).
- `data/messages.jsonl`: 30 **invented** houseplant-care chats in the `messages` format. 23 of them (77%) carry a short `reasoning_content` note.
- `Modelfile`: for Ollama, **only** if you have a merged GGUF (see "Ollama or LM Studio" below).
- `BUILD-PROMPT.md`: a prompt for Claude Code that sets these files up and checks them.

## Why Kaggle, and why two T4s
- Qwen 3.8's smallest size is 27B (27 billion parameters). Unsloth's Qwen 3.8 guide: "QLoRA works with 24GB and LoRA needs >36GB".
- Unsloth's Kaggle notebook: "One T4 cannot hold this in 4-bit; Kaggle gives you two." Pick **Settings, Accelerator, GPU T4 x2**.
- Unsloth's guide (checked 2026-12-12): its Kaggle notebooks "offer 30 hours of free GPU usage with 2× Tesla T4 GPUs". That's Unsloth's figure; check your own Kaggle account's quota, which can change.
- You need a Kaggle account. Use a throwaway one, and put no real keys or personal data in the notebook.

## On Kaggle
1. Open Unsloth's Qwen 3.8 guide, https://unsloth.ai/docs/models/qwen3.8/train, and click the **Conversational** Kaggle notebook.
2. Settings, Accelerator, **GPU T4 x2**. The script stops with a clear message if it sees less than about 28 GB of GPU memory in total.
3. Run the notebook's own **Installation** cell. It pins the library versions that work on Kaggle (on 2026-12-12: `transformers==5.15.1`, `trl==0.22.2`).
4. Upload `data/messages.jsonl` to the notebook. Set `DATA_FILE` at the top of `qwen38_sft.py` to the path where it landed.
5. Paste `qwen38_sft.py` into a new cell and run it **in place of every notebook cell after Installation**. Running the notebook's own model cell as well would load the 27B twice and run out of memory.
6. Watch the output: it prints how many chats carry reasoning, then the loss at every step. The loss should fall.
7. The first run is a 30-step test (`QUICK_TEST = True`). For the real run set `QUICK_TEST = False`: one epoch, a full pass over your data.
8. Download the `qwen38_lora` folder from the notebook's output. That small folder is your fine-tune.

### Don't merge on Kaggle
Unsloth's notebook: "A merged Qwen3.8-27B is about 52 GB on disk, which is more than a Kaggle kernel's output quota and more than its working disk once the 4-bit weights are already there." So don't call `save_pretrained_merged` or `save_pretrained_gguf` there. Take the LoRA home instead.

## The settings, and why
| Setting | Value | Why |
|---|---|---|
| Load | 4-bit (`load_in_4bit=True`) | QLoRA: the add-on trains on a 4-bit copy, so the model fits two T4s. |
| LoRA rank `r` | 8 | The Kaggle notebook's value on two T4s. The code in Unsloth's Qwen 3.8 guide uses 16 (the guide names no card for it). |
| `lora_alpha` | same as `r` | Both Unsloth pages set alpha equal to the rank. |
| Context (`MAX_SEQ_LENGTH`) | 1024 | The notebook: "1024 is what two T4s train on". The code in Unsloth's guide uses 2048. |
| Batch size | 1, with 4 accumulation steps | The notebook: "Raising the batch size is the fastest way to run out of memory here." |
| Learning rate | 2e-4 | Both pages. |
| Precision | Unsloth picks | The notebook: the model "produces NaN gradients in pure float16", so no `fp16=True` and no float16 dtype. |

## The data, and the mistake
- Each line: `{"messages": [{"role": "user", "content": "..."}, {"role": "assistant", "reasoning_content": "...", "content": "..."}]}`. Qwen 3.8's chat template puts `reasoning_content` in the model's thinking block.
- Unsloth's guide: "If you want to preserve reasoning ability, mix reasoning-style examples with direct answers and keep at least 75% reasoning data."
- **The mistake:** training on direct answers only. The model can learn to skip its thinking. Keep three in four with reasoning; the script prints the share and warns you under 75%.
- For your own data: questions that really differ, replies in one style, at least three in four with a reasoning note. Never personal data, real customer messages or anything scraped.

## After Kaggle: what the docs say about the LoRA folder
- The folder holds only your changes. Unsloth's Export docs, on LoRA Only: "Requires the original base model".
- To make one standalone model, merge the LoRA into the base. Unsloth's notebook: "The merge also needs enough CPU RAM to hold the dequantized model. Do this on a machine with the room, or push the adapters and merge elsewhere." The merged 27B is about 52 GB on disk (the notebook).
- With your own 24 GB NVIDIA card, Unsloth Desktop does the whole job without code: the Train tab (Unsloth's guide: "Go to the Train tab then search for Qwen3.8-27B in the search bar"), then Export, GGUF / llama.cpp ("for Unsloth / llama.cpp / Ollama / LM Studio inference").
- Wherever it runs, **keep Qwen's own chat template.** Unsloth: "use the SAME chat template that was used when training". A different template can give "gibberish, endless/infinite generations" (Unsloth's troubleshooting).

## Optional and untested: a llama.cpp adapter route
**No Unsloth or llama.cpp page shows this working for Qwen 3.8, and it wasn't run for the video.** Each piece is documented on its own, but only in general: llama.cpp's `convert_lora_to_gguf.py` says it will "Convert a Hugging Face PEFT LoRA adapter to a GGUF file", and llama-server's README lists `--lora FNAME`, "path to LoRA adapter". Qwen 3.8 is a vision-language model with an unusual attention layout, so the converter may refuse the adapter. Treat this as an experiment.

1. Get llama.cpp from https://github.com/ggml-org/llama.cpp (pre-built releases or a build). Its README now also shows newer `llama serve` / `llama cli` commands; the lines below use the `llama-server` binary and the script names from llama.cpp's repo.
2. Convert the LoRA folder to a GGUF adapter. **Not a documented example:** built from the converter's own options (`--base-model-id` "load the base model config from the Hugging Face hub", `--outfile`, `--outtype`):
   ```
   python llama.cpp/convert_lora_to_gguf.py qwen38_lora --base-model-id Qwen/Qwen3.8-27B --outfile qwen38-lora-f16.gguf --outtype f16
   ```
3. Download Unsloth's 4-bit GGUF of Qwen 3.8. **Unsloth's own command**, from its Qwen 3.8 page (it says to `pip install -U "huggingface_hub[cli]"` first):
   ```
   hf download unsloth/Qwen3.8-27B-GGUF --local-dir unsloth/Qwen3.8-27B-GGUF --include "*UD-Q4_K_XL*"
   ```
   Unsloth says the 4-bit model "runs locally on 17GB RAM/VRAM setups" (RAM and graphics memory together).
4. Run it with the adapter. **Not a documented example:** Unsloth's page runs this file with `llama-cli` and these sampling settings; `--lora` comes from llama-server's README flag table:
   ```
   ./llama.cpp/llama-server --model unsloth/Qwen3.8-27B-GGUF/Qwen3.8-27B-UD-Q4_K_XL.gguf --lora qwen38-lora-f16.gguf --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0
   ```
   llama-server uses the GGUF's built-in chat template by default (`--jinja` is on); don't pass a different `--chat-template`. If either step fails, use the merge route above.

## Ollama or LM Studio
Both run a **merged** GGUF (one file). Today's Ollama Modelfile docs (2026-12-12) build `FROM` a GGUF and list no adapter instruction, so the Kaggle LoRA folder isn't something Ollama loads directly.
- A merged GGUF needs room: about 52 GB for the merged 27B (Unsloth's notebook). With your own 24 GB NVIDIA card you can train in **Unsloth Desktop's Train tab** instead (Unsloth's guide: "Go to the Train tab then search for Qwen3.8-27B in the search bar") and use **Export, GGUF / llama.cpp, Save Locally**.
- Then use the `Modelfile` here (change the `FROM` file name), or better, the Modelfile Unsloth's export writes, which carries the training chat template. In a terminal in that folder: `ollama create qwen38-mine`, then `ollama run qwen38-mine`.
- For running GGUFs in Ollama or LM Studio, see Run Open Models: https://youtu.be/wNex6IjdhzI

## Licences
- Qwen/Qwen3.8-27B: Apache 2.0 on its model card (checked 2026-12-12). The licence grants the right "to reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute the Work and such Derivative Works", and section 4(a): "You must give any other recipients of the Work or Derivative Works a copy of this License". These are the licence's words, not legal advice. unsloth/Qwen3.8-27B-GGUF is also Apache 2.0.
- Unsloth's notebooks, including this one: LGPL-3.0. Unsloth's core library: Apache 2.0; its Studio and CLI: AGPL 3.0.
- llama.cpp and Ollama: MIT. Transformers and TRL: Apache 2.0.
- These files: written for the video from the docs above. `qwen38_sft.py` adapts lines from Unsloth's LGPL-3.0 Kaggle notebook (the memory check and its message, the `FastModel.from_pretrained` and `get_peft_model` calls, the `SFTConfig` values, `train_on_responses_only` and `save_pretrained`) and Unsloth's docs SFT recipe; those parts stay under the notebook's LGPL-3.0.

## Sources (checked 2026-12-12)
- https://unsloth.ai/docs/models/qwen3.8/train
- https://github.com/unslothai/notebooks/blob/main/nb/Kaggle-Qwen3.8_(27B)-Conversational.ipynb
- https://unsloth.ai/docs/models/qwen3.8
- https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-ollama
- https://unsloth.ai/docs/new/studio/export
- https://huggingface.co/Qwen/Qwen3.8-27B
- https://github.com/ggml-org/llama.cpp/blob/master/convert_lora_to_gguf.py and tools/server/README.md
- https://github.com/ollama/ollama/blob/main/docs/modelfile.mdx
