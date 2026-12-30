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
