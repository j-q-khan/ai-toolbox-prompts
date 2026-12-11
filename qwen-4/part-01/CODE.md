# Full code: Qwen 4 Explained: What's New and Which Size to Pick

This video's file, written from the pages in Sources (checked 2026-12-11), not run.

### 1. which-qwen-should-i-run.md
```
# Which Qwen should I run? (checked 2026-12-11)

Find your memory first. Windows: Task Manager, Performance, Memory (graphics card memory: Performance, GPU). Mac: Apple menu, About This Mac, Memory (a Mac shares one pool for both).
Qwen gives no memory figure of its own. Every number below says whose it is.

| Your memory | Pick | Memory figures (whose) | Licence | Official download |
|---|---|---|---|---|
| Under 22 GB | Qwen3.5-9B, or Qwen3.5-4B on a smaller machine | Ollama: 9b 6.6-7.6 GB, 4b 3.3-4.0 GB | Apache 2.0 | https://huggingface.co/Qwen/Qwen3.5-9B , https://huggingface.co/Qwen/Qwen3.5-4B , https://ollama.com/library/qwen3.5 |
| 22 to 24 GB | Tight: Unsloth's 3-bit copy of Qwen4-35B-A3B, or Qwen3.5-9B | Unsloth: 3-bit 17-19 GB ("3-bit GGUFs run on 18GB RAM, with 20GB engram on SSD"); smaller copies lose some quality | Apache 2.0 | https://unsloth.ai/docs/models/qwen4 , https://huggingface.co/Qwen/Qwen3.5-9B |
| 24 GB or more | Qwen4-35B-A3B at 4-bit | Unsloth: 21-25 GB at 4-bit (RAM + VRAM, or unified memory). LM Studio: at least 22 GB of RAM (download 21.50 GB). Ollama: qwen4 download 36-37 GB. | Apache 2.0 | https://huggingface.co/Qwen/Qwen4-35B-A3B , https://lmstudio.ai/models/qwen4 , https://ollama.com/library/qwen4 , https://unsloth.ai/docs/models/qwen4 |
| Smaller than that, or you want the biggest | The cloud: Qwen4-Max (cloud only) or qwen4-35b-a3b on Qwen Cloud | no download | Alibaba Cloud's terms | https://www.qwencloud.com/models |

## The models, as checked
- Qwen4-35B-A3B: the only open Qwen 4 model so far. "35B with 3B activated, plus 20B n-gram embedding and 2B MTP". Context 1,048,576 tokens. Text, image and video in. Thinking levels: off, low, high (default), xhigh. Apache 2.0, no user or revenue limits.
- Qwen4-Max: the flagship, launched 2026-11-16. 2.4 trillion parameters, 71 billion active per token. Cloud only: Qwen Cloud (Token Plan and API), QwenWork and QwenStudio.
- Smaller open Qwen 4 models: Alibaba says they "will soon be released". No date given.
- Unsloth's full table (RAM + VRAM, or unified memory): 1-bit 10-11 GB, 2-bit 12-16, 3-bit 17-19, 4-bit 21-25, 5-bit 26-28, 6-bit 29-31, 8-bit 41. Smaller copies lose some quality.

## Licences
- Apache 2.0: Qwen4-35B-A3B, Qwen3.5 (all sizes), Qwen3.8-27B.
- Qwen Community License 1.0: Qwen3.8-Flash-Next. Products over 100,000,000 monthly active users or US$20,000,000 monthly revenue must show the model name; a Model as a Service or AI Work Assistant business needs a separate licence from Qwen first.
- Qwen3.8-Max License: Qwen3.8-2.4T-A95B. The same display rule, plus a separate licence for those businesses above US$50,000,000 revenue in 12 months.
- Read the LICENSE file on the model's own page before you build anything to sell. This is not legal advice.

## Where to download
- Qwen's own pages: https://huggingface.co/Qwen (or ModelScope, if you can't reach Hugging Face).
- Qwen publishes no GGUF files for Qwen 4. Use the copies your app links to (Ollama's or LM Studio's library, or the GGUF copies from unsloth or ggml-org, llama.cpp's own organisation).
- Skip unofficial re-uploads that change the model.

## Open-source tools Qwen names
- Transformers (Python library): https://github.com/huggingface/transformers
- vLLM (server): https://github.com/vllm-project/vllm
- SGLang (server): https://github.com/sgl-project/sglang
- llama.cpp (runs GGUF copies): https://github.com/ggml-org/llama.cpp
- Unsloth (smaller copies, desktop app): https://github.com/unslothai/unsloth
- mlx-vlm (Mac, Apple chips): https://github.com/Blaizzy/mlx-vlm

## Faster replies
Set the thinking level to low: Qwen's card says "`low`: for fast responses with minimal thinking". In code: reasoning_effort="low".

Sources: huggingface.co/Qwen/Qwen4-35B-A3B ; github.com/QwenLM/Qwen4 ; alibabacloud.com/press-room/alibaba-unveils-qwen4-max ; ollama.com/library/qwen4/tags ; ollama.com/library/qwen3.5/tags ; lmstudio.ai/models/qwen4 ; unsloth.ai/docs/models/qwen4 ; huggingface.co/Qwen/Qwen3.8-Flash-Next/raw/main/LICENSE ; huggingface.co/Qwen/Qwen3.8-2.4T-A95B/raw/main/LICENSE
```
