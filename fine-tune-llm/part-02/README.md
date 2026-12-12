# Fine-tune a small LLM on your own data in Google Colab, then run it in Ollama

Files for "Fine-Tune an LLM on Your Own Data: Train an AI Model in Google Colab" (Fine-Tune an LLM series, Part 2). Written on 12 December 2026 from the makers' docs. **Nothing here was run for the video**; every output shown in the video is an illustration, labelled as one.

| File | What it is |
|---|---|
| `train_colab.py` | The whole Colab run in one file: install, check the GPU, load your examples, ask a test question, train a LoRA with TRL, ask again, save the LoRA, merge it, convert to GGUF. |
| `data/support_replies.jsonl` | **50 invented examples** for a made-up bike shop's help desk, all in one house style. Nothing in it is real: no real shop, customer, order or policy. |
| `Modelfile` | Ollama's recipe for the GGUF file, with Qwen's chat layout. |
| `BUILD-PROMPT.md` | A prompt for Claude Code (or a similar assistant) that sets these files up on your computer and checks your examples. |

## What you need
- A Google account for Google Colab. Colab says it is "free of charge to use", but its usage limits and the GPUs on offer "vary over time", and free notebooks run "for at most 12 hours" (Colab FAQ, checked 2026-12-12).
- Ollama on your own computer, from https://ollama.com/download, to run the result.

## 1. The examples
One chat per line, in TRL's conversational format:

```json
{"messages": [{"role": "user", "content": "the question"}, {"role": "assistant", "content": "the reply you want"}]}
```

Every reply in our file follows one house style: a thank-you naming the topic, two numbered steps, the same closing line and sign-off. That habit is what fine-tuning teaches. It doesn't teach facts that change (prices, policies, stock): for those, use RAG (Part 1 of the series).

To use your own: keep the format, write at least 50, make the **questions** really different from each other, and keep the **replies** in one style. Use only examples you wrote or openly licensed data. Never personal data, real customer messages, passwords or API keys.

## 2. Colab
1. Open a new notebook at https://colab.research.google.com.
2. **Runtime > Change runtime type**, then under **Hardware accelerator** pick **T4 GPU** (Google's Gemma cookbook gives the same steps from the small arrow at the top right, "Additional connection options").
3. Upload `train_colab.py` and `support_replies.jsonl`. The script looks for the examples in a folder called `data` first, then next to the script, so two plain uploads are enough.
4. In a code cell, run: `!python train_colab.py`

## 3. What the script does, and the settings that matter
- **Model:** `Qwen/Qwen3-0.6B`, Apache 2.0 licence (model card). It's the model in TRL's own SFT example, text only, and 0.6B parameters is small for a 16 GB T4. (The newer Qwen3.5 small models are image-and-text models on Hugging Face.)
- **LoRA (PEFT `LoraConfig`):** `r=16` (the rank, the add-on's size; TRL lists 8, 16, 32, 64 as typical), `lora_alpha=32` ("typically 2x the rank"), all the linear layers as `target_modules`.
- **Learning rate:** `2e-4`, TRL's figure for SFT with LoRA ("approximately 10x" the full fine-tuning rate).
- **Epochs:** 3 passes over the data. With 50 examples and a batch of 4, that's 13 steps an epoch, 39 in all.
- **Precision:** TRL's `SFTConfig` switches bfloat16 on by default, so the script uses the check from Google's Gemma notebook for a T4: compute capability 8 or more gets bfloat16, otherwise float16.
- **Loss:** printed every 5 steps. It should fall. If it drops close to zero on a small set, see "The mistake" below.
- **Outputs:** `support-lora/` (the LoRA alone, a few MB), `support-merged/` (base model plus LoRA), `support-model-q8_0.gguf` (the file Ollama runs).
- **Conversion:** `python llama.cpp/convert_hf_to_gguf.py support-merged --outfile support-model-q8_0.gguf --outtype q8_0` (llama.cpp's converter), after installing llama.cpp's Python requirements as its quantize README says. Those requirements pin a CPU build of PyTorch, so the conversion runs last. To train again, use **Runtime > Disconnect and delete runtime** first, then upload the two files again (a fresh runtime starts empty). Download the GGUF before you do.

## 4. Ollama, on your computer
1. Download `support-model-q8_0.gguf` from Colab's file list.
2. Put it in the same folder as `Modelfile`.
3. In a terminal in that folder:
   ```
   ollama create support-bot
   ollama run support-bot
   ```
The Modelfile's `FROM ./support-model-q8_0.gguf` points at the file ("relative to the Modelfile location", Ollama's docs). Ollama doesn't quantize a GGUF on import, so the q8_0 file is used as it is.

## The mistake: near-copy examples (overfitting)
If your questions are near copies of each other, the model memorises them: the loss drops towards zero, but new questions get odd answers. Vary the questions, keep the reply style, and add examples rather than more epochs.

## Sources (checked 2026-12-12)
- TRL SFT Trainer: https://huggingface.co/docs/trl/sft_trainer
- TRL PEFT integration: https://huggingface.co/docs/trl/peft_integration
- PEFT quicktour: https://huggingface.co/docs/peft/quicktour
- Datasets, loading JSON: https://huggingface.co/docs/datasets/loading
- Qwen3-0.6B model card: https://huggingface.co/Qwen/Qwen3-0.6B
- Colab FAQ: https://research.google.com/colaboratory/faq.html
- Gemma cookbook (Colab T4 steps; the bfloat16 check): https://github.com/google-gemini/gemma-cookbook
- llama.cpp quantize README (convert to GGUF): https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md
- Ollama Modelfile: https://docs.ollama.com/modelfile
- Ollama, importing a model: https://docs.ollama.com/import

Not affiliated with Hugging Face, Google, Alibaba Cloud or Qwen, ggml-org or llama.cpp, Ollama, Axolotl or Unsloth.
