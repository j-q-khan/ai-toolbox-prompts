# Your first no-code fine-tune with Unsloth: checklist

Written from Unsloth's docs on 2026-12-12 for the video "Unsloth Tutorial: Fine-Tune Your First AI Model With No Code". Nothing here was run for the video. Menus change between versions: if a label differs, the linked page is the current word.

## 1. Hardware
- [ ] Training works on an NVIDIA graphics card or a Mac; Unsloth's requirements page also lists AMD and Intel GPUs. Without a GPU, Unsloth still runs Chat and Data Recipes, but not training. https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements
- [ ] Unsloth's figure for the model below: Qwen3.5-2B, about 5 GB of VRAM with LoRA (16-bit). https://unsloth.ai/docs/models/qwen3.5/fine-tune
- [ ] No suitable card: use Unsloth's free Studio notebook on Google Colab ("Run all", then scroll down to the interface). https://colab.research.google.com/github/unslothai/unsloth/blob/main/studio/Unsloth_Studio_Colab.ipynb (Google, checked 2026-12-12: "Colab is free of charge to use", with usage limits that "can vary over time". https://research.google.com/colaboratory/faq.html)

## 2. Install
- [ ] Unsloth Desktop (Beta): download from https://unsloth.ai/download, run the installer, follow the setup prompts, launch the app. https://unsloth.ai/docs/desktop
- [ ] Or from a terminal (Unsloth's docs): Windows `winget install --id UnslothAI.Unsloth -e`; Mac `brew install --cask unsloth`.
- [ ] The browser version (Unsloth Studio) instead: `unsloth studio`, then open http://127.0.0.1:8888 and create a password. https://unsloth.ai/docs/new/studio/start

## 3. Model
- [ ] Train tab, the Model box (older screens call it Base Model): `Qwen/Qwen3.5-2B` (Apache 2.0, not gated, so no Hugging Face token). https://huggingface.co/Qwen/Qwen3.5-2B
- [ ] Method: **LoRA (16-bit)**. Unsloth: "It is not recommended to do QLoRA (4-bit) training on the Qwen3.5 models". https://unsloth.ai/docs/models/qwen3.5/fine-tune

## 4. Dataset
- [ ] The upload box beside Dataset ("Or upload a local file", "Drop file or click to upload"): `sample-dataset.jsonl` (30 invented chats in the `messages` format). Format, if the app asks: `auto` (or `chatml`, the docs' name for a `messages` list). https://unsloth.ai/docs/new/studio/start
- [ ] It's a format sample: Unsloth's datasets guide asks for "a bare minimum of at least 100 rows", and over 1,000 for its best results. Add your own examples in the same format. https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/datasets-guide
- [ ] A Hugging Face dataset instead (pick it in the Dataset box): check the licence on its page first. Never train on personal data or scraped text.

## 5. Settings
- [ ] Max Steps `0` (use epochs), Epochs `3` (Unsloth: "Recommended: 1-3 epochs"), Learning Rate `2e-4` for LoRA, Context Length `2048`. https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide
- [ ] Out of memory: set Batch Size to 1, 2 or 3 (Unsloth's requirements page).
- [ ] With only 30 examples, the pre-filled batch settings (the get-started page lists batch size 4 and gradient accumulation 8; Unsloth pre-fills per model) can make only a step or two per epoch. To see a loss curve on this practice set, set Gradient Accumulation to 1 (our suggestion, not Unsloth's; it changes nothing else you need to know).

## 6. Train
- [ ] Start Training. The loading overlay downloads the model first; then the training view shows the progress bar, VRAM and the loss chart.
- [ ] Loss should fall. Unsloth: "a loss around 0.5 to 1.0 is a good sign, but it depends on your dataset and task", and "If the loss goes to 0, that could mean overfitting". https://unsloth.ai/docs/get-started/fine-tuning-llms-guide
- [ ] At 100% the run saves itself. To end early: Stop Training, then Stop & Save (keeps a checkpoint).

## 7. Compare
- [ ] Chat, Compare, then your run from the **Fine-tuned** tab of the model menu. Ask a question that isn't in your examples; it goes to both models. https://unsloth.ai/docs/models/gemma-4/train

## 8. Export
- [ ] Export tab: pick the training run, then the checkpoint (the last one is usually the final model). https://unsloth.ai/docs/new/studio/export
- [ ] Method: Merged Model (the LoRA merged into a 16-bit copy), LoRA Only (needs the original base model), or **GGUF / llama.cpp** (for llama.cpp, Ollama, LM Studio).
- [ ] Save Locally, or Push to Hub (needs a Hugging Face write token).
- [ ] Run the GGUF in Ollama or LM Studio with the **same chat template** you trained with. Unsloth: "The most common cause of this error is using an incorrect chat template." https://unsloth.ai/docs/basics/troubleshooting-and-faqs
- [ ] Where it lives in LM Studio: My Models, the gear beside the model, Prompt Template. LM Studio's docs: "By default, LM Studio will automatically configure the prompt template based on the model file's metadata", and "In most cases you don't need to change the prompt template". If the box is hidden: right-click the sidebar, "Always Show Prompt Template". https://lmstudio.ai/docs/app/advanced/prompt-template
- [ ] Where it lives for Ollama: the Modelfile (Unsloth's Ollama page, code path: "we automatically create a `Modelfile` which Ollama requires", which "includes the chat template which we used for the finetune process"). https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-ollama

## Bonus: Data Recipes
- [ ] Turn PDFs, CSV or other documents into a dataset with a recipe; its LLM blocks need a model provider (a hosted API, vLLM, llama.cpp or any OpenAI-compatible endpoint). https://unsloth.ai/docs/new/studio/data-recipe
