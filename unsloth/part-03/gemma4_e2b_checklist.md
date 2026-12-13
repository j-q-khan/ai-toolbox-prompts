# Gemma 4 E2B on an 8 GB card: the checklist

For "Unsloth Gemma 4: Fine-Tune Gemma 4 on an 8 GB GPU" (Fine-Tune with Unsloth, Part 3). Written from Unsloth's docs, Unsloth's Gemma4_(E2B)-Text notebook, Google's Gemma 4 model card and Google's Colab FAQ, all checked on 12 December 2026. Nothing here was run for the video. Every figure is the source's, not a promise; Unsloth calls its memory figures "the absolute minimum".

## 1. Size: which Gemma 4 fits your card

Unsloth's Gemma 4 fine-tuning guide (https://unsloth.ai/docs/models/gemma-4/train), its own words:

| Size | What Unsloth says | Method named |
|---|---|---|
| E2B | "Gemma 4 E2B trains on 8GB VRAM." | none named in that line |
| E2B | "Gemma 4 E2B LoRA works on 8-10GB VRAM." | LoRA (16-bit) |
| E4B | "E4B LoRA requires 17GB VRAM." | LoRA (16-bit) |
| E4B | "E4B requires 10GB VRAM." | none named in that line |
| 31B | "31B QLoRA works with 22GB" | QLoRA (4-bit) |
| 26B-A4B | "26B-A4B LoRA needs more than 40GB" (the page writes the symbol) | LoRA |

- Unsloth also says: "It is recommended to train **E4B QLoRA** rather than **E2B LoRA** as the E4B is bigger and the quantization accuracy difference is miniscule." Our reading (not Unsloth's words): the 10 GB line is the QLoRA figure, since the LoRA one is 17 GB. Check it against the app's own memory hint before you rely on it.
- Unsloth Studio's model search shows the hint itself: on its Gemma 4 screen, E4B with Method "LoRA (16-bit)" shows "~17.4GB VRAM".
- The "E" in E2B and E4B "stands for "effective" parameters" (Google's model card): E2B is "2.3B effective (5.1B with embeddings)".
- Unsloth's guide also lists a 12B size for training; it gives no training memory figure for it.

**On an 8 GB card: E2B, Method LoRA.** Unsloth's E2B Text notebook loads it with `load_in_4bit = False`, so a 16-bit LoRA. Don't pick QLoRA for E2B on the strength of this checklist: no Unsloth line gives an E2B QLoRA figure.

Training needs an NVIDIA card in Unsloth's Gemma 4 guide ("train NVIDIA GPUs. Intel, MLX and AMD training support coming this month"); Unsloth's requirements page lists more ("Training: Works on NVIDIA, AMD, Intel GPUs and Mac devices"). The two pages disagree on 12 December 2026; check both on your day.

## 2. Card: no card at all?

- Unsloth Studio's free Colab notebook opens the same screens in a browser: https://colab.research.google.com/github/unslothai/unsloth/blob/main/studio/Unsloth_Studio_Colab.ipynb . Its first cell says "press "Runtime" and press "Run all" on a free Tesla T4 Google Colab instance". Unsloth's Studio page: "You can train and run most models up to 22B parameters".
- Google's Colab FAQ (https://research.google.com/colaboratory/faq.html), on 12 December 2026: Colab "provides free of charge access to computing resources, including GPUs and TPUs"; "In the version of Colab that is free of charge notebooks can run for at most 12 hours, depending on availability and your usage patterns."; "Colab does not publish these limits, in part because they can vary over time."
- Use a throwaway Google account. No real keys or personal data in a notebook.

## 3. Template: Gemma's chat layout

- Unsloth's tip: "Use `gemma-4` for the non thinking chat-template and `gemma-4-thinking` for the thinking variant. Use the thinking one for the larger 26B and 31B ones, and the non thinking one for the small ones."
- In the app, you upload your file and pick its format: `chatml` is the "OpenAI-style `messages` array" (or `auto`, "Let Unsloth detect the format automatically"). Unsloth's docs show no separate template picker in the app.
- In code (Unsloth Core), the line from Unsloth's Gemma4_(E2B)-Text notebook:

```python
from unsloth.chat_templates import get_chat_template
tokenizer = get_chat_template(
    tokenizer,
    chat_template = "gemma-4",
)
```

- **The trap:** the long SFT recipe on Unsloth's Gemma 4 page is written for 26B-A4B and uses `chat_template = "gemma-4-thinking"`; its model line says "Change this to unsloth/gemma-4-E2B-it etc". If you change only the model line for E2B, you keep the thinking template. Use `"gemma-4"` for E2B and E4B.
- Our `data/messages.jsonl` has no thinking notes, to match. Unsloth's data advice: "do **not** mix multiple incompatible thought formats in the same dataset".

## 4. Settings

- In the app: Train tab → type Gemma 4 in the model box → `unsloth/gemma-4-E2B-it` → Method LoRA → the upload box beside Dataset → our `data/messages.jsonl` (format `chatml`, or `auto`) → Start Training.
- Dataset size: Unsloth's datasets guide asks for "a bare minimum of at least 100 rows of data"; our 30 lines only show the format.
- Out of memory: "Set it to 1, 2, or 3 to use less VRAM." (batch size; Unsloth's requirements page). The Gemma guide adds: "Drop `per_device_train_batch_size` to **1** and/or reduce `max_seq_length`."
- Unsloth's E2B Text notebook, for reference: `max_seq_length = 1024`, `r = 8`, `per_device_train_batch_size = 1`, `gradient_accumulation_steps = 4`, `learning_rate = 2e-4`, `max_steps = 60` ("you can set `num_train_epochs=1` for a full run").

## 5. Expected loss

- Unsloth: "If you see **Gemma-4 E2B and E4B having a loss of 13-15, this is perfectly normal** - this is a common quirk of multimodal models." Don't stop the run for that.
- "Gemma 26B and 31B have lower loss at 1-3 or lower."
- The real warning: "If you see losses higher than 13-15 (like 100 or 300) most likely gradient accumulation is not being accounted properly - we have **fixed this as part of Unsloth and Unsloth Studio.**"
- What you want: "The training loss should be steadily decreasing." Unsloth's Gemma 4 chart falls from about 15 to about 2 within the first 20 steps.

## 6. Compare

- "Click on `Compare Mode` to compare the LoRA adapter and the original model." Ask both a question that's not in your file. If the fine-tuned side answers in your style, the training took.

## 7. Export and run

- Unsloth's Export page (https://unsloth.ai/docs/new/studio/export): pick the training run, then the checkpoint, then the method: "Merged Model", "LoRA Only" ("Requires the original base model") or "GGUF / llama.cpp" ("for Unsloth / llama.cpp / Ollama / LM Studio inference"); then Save Locally.
- Run it with the same chat template you trained with. Unsloth: "The most common cause of this error is using an incorrect chat template." Unsloth's export to Ollama "automatically create[s] a `Modelfile` … and includes the chat template which we used for the finetune process".
- Ollama, only if your export folder has a Modelfile (Unsloth's page describes this for its code route; its docs don't say whether the app's Export tab writes one). From Ollama's Modelfile docs (https://github.com/ollama/ollama/blob/main/docs/modelfile.mdx), in that folder: `ollama create my-gemma4 -f ./Modelfile`, then `ollama run my-gemma4`. (The docs' own example names the model `choose-a-model-name`.)
- In code, Unsloth's E2B notebook saves a GGUF with `quantization_method = "Q8_0"` and says "For now only Q8_0, BF16, F16 supported".

## 8. Licence

- `google/gemma-4-E2B-it` and `google/gemma-4-E4B-it`: `license: apache-2.0` on their model cards (Hugging Face, 12 December 2026), linking https://ai.google.dev/gemma/docs/gemma_4_license ("Apache License 2.0").
- Apache 2.0 lets you "reproduce, prepare Derivative Works of, publicly display, publicly perform, sublicense, and distribute" (section 2), and "You must give any other recipients of the Work or Derivative Works a copy of this License" (section 4(a)). The licence's own words, not legal advice.
