# Full code: GLM 5.2 Local: What It Really Takes (and Why 5.3 Flash Fits)

This video's files, written from the pages in Sources (checked 2026-12-30), not run. The size sheet is ours; `server.json` is exactly as Ollama's FAQ gives it (https://docs.ollama.com/faq, "How do I disable Ollama's cloud features?"). To save the size sheet: on Windows, open Notepad, paste it, choose File, Save As, set "Save as type" to "All files" and name it glm-local-sizes.md (or copy it, open PowerShell and run: Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\glm-local-sizes.md"); on a Mac, open TextEdit, choose Format, Make Plain Text, paste it and save it as glm-local-sizes.md in Documents (or copy it, open Terminal and run: pbpaste | tee ~/Documents/glm-local-sizes.md). To use Ollama's local only mode: the file is server.json in the .ollama folder in your home folder (on Windows, C:\Users\your name\.ollama; on a Mac, ~/.ollama, which is hidden: in the Save dialog, or in Finder, press Shift-Command-G and type ~/.ollama). If server.json already exists, open it and paste the "disable_ollama_cloud": true line inside its braces instead of replacing the file, with a comma at the end of the line before it, so the file stays valid. If it doesn't exist, on Windows open Notepad, paste the text, choose File, Save As, set "Save as type" to "All files" and save it as server.json in that folder; on a Mac, open TextEdit, choose Format, Make Plain Text, paste it (paste rather than type, because TextEdit can turn typed quote marks into curly ones that break the file) and save it as server.json in that folder. Then restart Ollama; Ollama's FAQ says its logs will then show "Ollama cloud disabled: true". Turning cloud off means Ollama's cloud models and web search stop working (Ollama's FAQ).

### 1. glm-local-sizes.md
```
# GLM at home: sizes and memory, and whose figures they are (checked 2026-12-30)

Figures change. Check each page before you rely on them. "Memory" means RAM plus the graphics card's own memory, or a Mac's shared (unified) memory. Nothing here was tested by us.

## GLM 5.2

| What | Figure | Whose |
|---|---|---|
| Parameters | 744B total, 40B active | Z.ai (GLM-5 GitHub) |
| Parameters | 753,329,940,480 | Hugging Face file data |
| Files, full (zai-org/GLM-5.2) | 1,506.7 GB | our sum of Hugging Face's file list |
| Files, smaller official copy (zai-org/GLM-5.2-FP8) | 755.6 GB | our sum of Hugging Face's file list |
| Software named on the model card | SGLang, vLLM, Transformers, KTransformers, Unsloth (no hardware named) | Z.ai |
| vLLM's recipe | "8xH200 or 8xH20 (141 GB each) for single-node FP8" | vLLM |
| Unsloth copies, total memory | 1-bit 223 GB; 2-bit 245 GB; 3-bit 290-360 GB; 4-bit 372-475 GB; 5-bit 570 GB; 8-bit 810 GB | Unsloth |
| Unsloth 2-bit file | 239 GB; "can directly fit on a 256GB unified memory Mac" or one 24 GB graphics card with 256 GB of RAM | Unsloth |
| Colibri (community tool, Apache 2.0) | 429 GB download, 16 / 24 GB of RAM; 0.05-0.1 tokens/s cold on a 25 GB laptop; 1.83 on a 128 GB desktop; 5.8-6.8 on 6x RTX 5090, or 9.0-9.2 with selective NUMA interleave | Colibri's guide (its author's and users' measurements) |
| Ollama | glm-5.2:cloud only: runs on Ollama's cloud service, needs an Ollama account | Ollama |

## GLM 5.3 Flash

| What | Figure | Whose |
|---|---|---|
| Parameters | 320B total, 18B active | Z.ai (docs and GitHub) |
| Files (zai-org/GLM-5.3-Flash) | 328.3 GB | our sum of Hugging Face's file list |
| Unsloth copies, total memory | 1-bit 100 GB; 2-bit 115 GB; 3-bit 128-150 GB; 4-bit 162-210 GB; 8-bit 350 GB | Unsloth |
| Unsloth's note | "3-bit works on 128GB devices like a Mac or NVIDIA DGX Spark" | Unsloth |
| Ollama | glm-5.3-flash:cloud only | Ollama |
| Licence | MIT | Z.ai (Hugging Face) |

A model needs some memory beyond its file size while it works, so leave room.

## Sources

- https://huggingface.co/zai-org/GLM-5.2
- https://huggingface.co/zai-org/GLM-5.3-Flash
- https://github.com/zai-org/GLM-5
- https://docs.z.ai/guides/vlm/glm-5.3-flash
- https://recipes.vllm.ai/zai-org/GLM-5.2
- https://unsloth.ai/docs/models/glm-5.2
- https://unsloth.ai/docs/models/glm-5.3-flash
- https://github.com/JustVugg/colibri/blob/main/docs/guide.md
- https://ollama.com/library/glm-5.2/tags
- https://docs.ollama.com/cloud
```

### 2. server.json
```
{
  "disable_ollama_cloud": true
}
```
