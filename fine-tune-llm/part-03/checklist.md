# Train an image LoRA with AI Toolkit on Runpod: rent → train → download → delete
Checked 12 December 2026 from the pages in Sources. Nothing here was run for the video. Prices and screens change: if a step looks different, check the page named next to it.

## Before you rent
- [ ] Your 25 pictures and their .txt captions, from the CC0 set (see captions_example.txt). AI-generated, one style, no people.
- [ ] job_config.yaml from this folder, to copy the settings from.
- [ ] A long random password for AI_TOOLKIT_AUTH. Don't reuse a real one.
- [ ] A Runpod account with only a little credit. Runpod: "You must have at least one hour's worth of credits for your selected configuration to deploy an on-demand instance." Its default spend limit is "$80 per hour across all resources" (docs.runpod.io/accounts-billing/billing). No real keys or personal files on the pod.

## Rent (Runpod)
- [ ] Price when checked: an RTX 4090 with 24 GB VRAM was $0.89 an hour on Secure Cloud (Community Cloud: $0.34) on runpod.io/pricing (page "Updated December 11, 2026"). Pods are billed by the second for compute and storage (docs.runpod.io/pods/pricing).
- [ ] Open the Runpod template linked in AI Toolkit's README (kept by AI Toolkit's maker): https://console.runpod.io/deploy?template=0fqzfjy6f3
- [ ] Pick a GPU with 24 GB of VRAM or more. AI Toolkit's example configs are written for 24 GB (file names ending _24gb).
- [ ] Click Edit Template, expand Environment Variables, click Add Environment Variable: key AI_TOOLKIT_AUTH, value your long password (docs.runpod.io/pods/templates/environment-variables). If the template shows its own password field, use that too. Never leave it empty: the repo's docker-compose.yml falls back to the word "password" when it's unset.
- [ ] Check 8675 is in Expose HTTP Ports (Max 10); add it if it isn't (docs.runpod.io/pods/configuration/expose-ports).
- [ ] Deploy.

## Train (AI Toolkit)
- [ ] Open https://[POD_ID]-8675.proxy.runpod.net and enter your AI_TOOLKIT_AUTH password.
- [ ] Datasets: make a new dataset and add the 25 pictures and their captions.
- [ ] New Job: Training Name pixicon_zimage_lora_v1, Trigger Word pixicon.
- [ ] Model Architecture: Z-Image (Tongyi-MAI/Z-Image, Apache 2.0).
- [ ] Linear Rank 32, Steps 3000, Learning Rate 0.0001, Save Every 250, Sample Every 250 (as in job_config.yaml).
- [ ] Sample prompts starting with pixicon (four are in job_config.yaml).
- [ ] Create the job, then start it.
- [ ] Watch the samples every 250 steps. If later ones get worse or copy your pictures, that's overfitting: use an earlier checkpoint. It keeps the last 4.
- [ ] Optional safety net, in the pod's terminal (Runpod's docs, "Schedule a stop"): sleep 2h; runpodctl pod stop $RUNPOD_POD_ID &   A stopped pod still bills for storage, so you still terminate it.

## Download
- [ ] Under Checkpoints, click the download icon next to the checkpoint you want. It's a .safetensors file. Download it before anything else.
- [ ] Don't stop training while it's saving: AI Toolkit's README warns that can "corrupt that checkpoint".

## Delete (do this every time)
- [ ] Runpod, Pods page: expand your pod, click Stop (square icon) and confirm. "You'll still be charged for volume disk storage while stopped."
- [ ] Then click Terminate (trash icon) and confirm. "Terminating permanently deletes all data not stored in a network volume."
- [ ] Check the Pods page shows no pod, and your balance has stopped going down.

## Use it
- [ ] Load the LoRA in ComfyUI with Z-Image (our ComfyUI series, Part 4, shows loading LoRAs in a Flux workflow: https://youtu.be/gIusJj9GdLU).
- [ ] The training pictures are AI-generated: say so if you publish what you make.

Sources: github.com/ostris/ai-toolkit (README, config/examples, ui source) ; huggingface.co/Tongyi-MAI/Z-Image ; huggingface.co/datasets/Angais/krea-2-pixelart-16x16-synthetic ; unsloth.ai/docs/basics/fine-tune-diffusion-models-with-lora ; runpod.io/pricing ; docs.runpod.io/pods/pricing ; docs.runpod.io/pods/manage-pods ; docs.runpod.io/pods/templates/environment-variables ; docs.runpod.io/pods/configuration/expose-ports ; docs.runpod.io/accounts-billing/billing
