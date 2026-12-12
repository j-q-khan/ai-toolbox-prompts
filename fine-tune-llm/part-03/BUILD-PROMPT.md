# Claude build prompt: get a pixel-art LoRA training set and its AI Toolkit job ready

Use this in Claude Code or any A.I. assistant that can run commands on my computer. Written from the pages in the checklist's Sources, checked 2026-12-12. Nothing here was run for the video.

Goal: get a pixel-art style LoRA training set and its AI Toolkit job config ready on my computer, so that on a rented GPU I only upload, start and download.
Steps, in order:
1. Make a new empty folder called `pixicon-lora` in my home folder, and work only inside it. Tell me its full path.
2. Check Python 3 is installed, read-only (`python --version` or `python3 --version`). If it isn't, stop and tell me where to get it (https://www.python.org/downloads/). Don't install anything system-wide.
3. Make a virtual environment in `pixicon-lora/.venv` and install only `huggingface_hub` into it.
4. From the Hugging Face dataset `Angais/krea-2-pixelart-16x16-synthetic` (CC0 1.0), download `README.md`, `LICENSE` and `metadata.jsonl` with `hf_hub_download(repo_id=..., repo_type="dataset", filename=...)`. Show me the licence lines from `LICENSE` and stop if it no longer says CC0.
5. Read `metadata.jsonl`, print its field names, and pick 25 rows spread across object groups, skipping the "creature" group and anything that looks like a person or a known character. Show me the 25 captions and let me swap any before you continue.
6. For each picked row, download its `images/NNNN.png` and `images/NNNN.txt` into `pixicon-lora/dataset/`, keeping the names paired. Don't edit the captions: AI Toolkit adds the trigger word `pixicon` to each caption that lacks it.
7. Copy `job_config.yaml` from this folder into `pixicon-lora/`, and check it parses as YAML (install `pyyaml` into the venv for that). Don't change the settings; tell me the dataset path I'll need on the pod (AI Toolkit's Datasets page sets it for me when I upload there).
8. Zip `pixicon-lora/dataset/` as `pixicon-dataset.zip`, print the zip's size and the number of image and caption files (25 each), and remind me the pictures are AI-generated, so I say so if I publish anything made with this LoRA.
9. Print `checklist.md` from this folder, so I follow it on Runpod: set AI_TOOLKIT_AUTH, train, download the LoRA, then Stop and Terminate the pod.
Safety: work only inside `pixicon-lora`. Never ask for, read or store a Runpod, Hugging Face or any other key or password. Don't rent, start or connect to anything. Don't download any model weights. If a step fails, stop, say what failed and leave nothing half-written outside the folder.
Output: the folder path, the 25 captions you used, the zip's size, and the checklist.
