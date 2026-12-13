# Full code: RunPod Tutorial: Run ComfyUI on a Rented GPU (and Stop Paying When You're Done)

This video's file, written from Runpod's pricing page and docs, the template's README and the repos named (checked 2026-12-13), not run. Also in `guide/rent-gpu-for-ai-github/part-01/`.

### runpod-comfyui-checklist.md
```
# Run ComfyUI on a rented Runpod GPU, then stop paying: the checklist
Checked 13 December 2026 from the pages in Sources. Nothing here was run for the video. Prices and screens change: if a step looks different, check the page named next to it.

## Before you rent
- [ ] Make a Runpod account on runpod.io (the tutorial's first requirement: "A Runpod account").
- [ ] Decide what you'll spend, and add only that. Runpod: "you can start with as little as $10" and "Runpod credits are non-refundable and cannot be withdrawn once deposited." (docs.runpod.io/accounts-billing/billing)
- [ ] Add it on the Billing page: pick an amount (or Other), then pay. To deploy, "your account must have at least one hour's worth of credits for your selected configuration."
- [ ] Make a fresh password of 12 characters or more for ComfyUI. Don't reuse a real one.
- [ ] Test prompts only. No real keys, passwords or personal files on a rented machine.

## Prices when checked (runpod.io/pricing, page "Updated December 11, 2026", checked 13 December 2026)
| GPU | VRAM | Community Cloud | Secure Cloud |
|---|---|---|---|
| RTX 4090 | 24 GB | $0.34 an hour | $0.89 an hour |

| Storage (docs.runpod.io/pods/pricing) | Running pod | Stopped pod |
|---|---|---|
| Container disk | $0.10 per GB a month | not charged (erased when the pod stops) |
| Volume disk | $0.10 per GB a month | $0.20 per GB a month |

- "Pods are billed by the second for compute and storage, with no fees for data ingress or egress."
- Example: a 100 GB volume disk left stopped is 100 x $0.20 = $20 a month.

## Rent the GPU (docs.runpod.io/tutorials/pods/comfyui)
- [ ] Open the official Runpod ComfyUI template: https://console.runpod.io/hub/template/comfyui?id=cw3nka7d08 . Click Deploy.
- [ ] Pick a GPU with 24 GB of VRAM. The tutorial: "Choose an L40 or RTX 4090 for optimal performance with SDXL-Turbo." Runpod's guide lists 16 to 24 GB for image generation, and says "SDXL requires ~8 GB minimum, but 16–24 GB provides headroom" (docs.runpod.io/pods/choose-a-pod).
- [ ] Cloud type: click Filter and set Cloud type to Secure or Community (docs.runpod.io/get-started). Secure Cloud: "T3/T4 data centers", best for "Production, sensitive data". Community Cloud: "Peer-to-peer providers", best for "Cost-sensitive workloads". Runpod "is no longer accepting new hosts for Community Cloud", so Community cards may run out; then use Secure Cloud.
- [ ] Click Edit Template, expand Environment Variables, and set COMFYUI_PASSWORD to your password (at least 12 characters). "ComfyUI doesn't start without it."
- [ ] Leave the template's disk sizes as they are.
- [ ] Select On-Demand, then click Deploy On-Demand. The first start "can take up to 30 minutes".

## Open ComfyUI
- [ ] Pods page: expand your pod, click Connect, then the last button, "Connect to HTTP Service [Port 8188]". The address looks like https://[POD_ID]-8188.proxy.runpod.net
- [ ] "Not Ready" on the button, or "Bad Gateway" on the page: "wait 2–3 minutes for the service to fully start, then refresh the page."
- [ ] Sign in with any username and your COMFYUI_PASSWORD.

## Make a picture
- [ ] The template browser should open by itself. If not: Workflow, then Browse Templates.
- [ ] Image tab: click SDXL Turbo.
- [ ] A "Missing Models" box opens: the pod has no models yet. Click "Download to Pod" (from ComfyUI-RunpodDirect, a community add-on by Madiator2011Work that Runpod's template includes). Don't click plain "Download": that saves the model to your own computer.
- [ ] If there's no "Download to Pod" button, use Runpod's tutorial route: close the box with the X, then open the Manager. Runpod's template README says ComfyUI-Manager 4.x opens from the Extensions icon at the top right of the canvas; Runpod's tutorial, written for the older layout, calls it the Manager button. Choose Model Manager, search "SDXL-Turbo 1.0 (fp16)", click Install. This route saves the file as SDXL-TURBO/sd_xl_turbo_1.0_fp16.safetensors, so after refreshing, pick that name in the Load Checkpoint node's ckpt_name list.
- [ ] Press R to refresh. The Load Checkpoint node should show sd_xl_turbo_1.0_fp16.safetensors.
- [ ] Type your prompt in the CLIP Text Encode (Prompt) box. Click Run. The first picture is slower while the model loads.
- [ ] Right-click the picture and save it to your computer. Do it now: Terminate deletes it.
- [ ] SDXL-Turbo's licence is Stability AI's "sai-nc-community" (non-commercial); for commercial use, its model card points to stability.ai/license.

## Stop paying (do both, every time)
- [ ] Pods page: expand your pod, click Stop (square icon) and confirm. "Stopping a Pod releases the GPU and preserves data in /workspace (volume disk)." "You'll still be charged for volume disk storage while stopped."
- [ ] Then click Terminate (trash icon) and confirm. "Terminating permanently deletes all data not stored in a network volume. Export important data first."
- [ ] Check the Pods page shows no pod.

## Safety nets
- [ ] Keep only a little credit on the account. "When your balance reaches $0, Runpod automatically stops all of your running Pods." "Pods without a network volume are terminated, and their data can't be recovered."
- [ ] Optional: Settings, Notification settings, General notifications, Edit: turn on "Low balance notification" and set a threshold.

Sources: runpod.io/pricing ; docs.runpod.io/accounts-billing/billing ; docs.runpod.io/pods/pricing ; docs.runpod.io/pods/choose-a-pod ; docs.runpod.io/get-started ; docs.runpod.io/tutorials/pods/comfyui ; docs.runpod.io/pods/manage-pods ; github.com/runpod/containers (official-templates/comfyui README and Dockerfile) ; github.com/Madiator2011Work/ComfyUI-RunpodDirect ; github.com/Comfy-Org/workflow_templates (templates/index.json, sdxlturbo_example.json) ; huggingface.co/stabilityai/sdxl-turbo
```
