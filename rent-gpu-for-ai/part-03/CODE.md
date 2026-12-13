# Full code: RunPod vs Vast.ai: Prices, Setup and Which One to Pick

This video's file, written from Runpod's and Vast.ai's own pages and the repos named (checked 2026-12-13), not run. Also in `guide/rent-gpu-for-ai-github/part-03/`.

### runpod-vs-vast-ai.md
```
# Runpod vs Vast.ai: the comparison table
Checked 13 December 2026 from the pages in Sources. Nothing here was run for the video. Prices move (Vast.ai's all day): check the page named next to each figure before you rent.

## Pick
- New, or you want one price you can plan around: Runpod, Community Cloud.
- You'll compare hosts and their extra charges (bandwidth, stopped disk): Vast.ai.
- Anything private: Runpod Secure Cloud, or a verified datacenter on Vast.ai. Vast.ai's docs: "Hosts can technically access files on their machines" and "For sensitive data, use verified datacenters." On any rented machine: dummy files, and passwords and API keys you can throw away.

## Prices when checked (13 December 2026, per hour, one GPU)
| Card | Runpod Community | Runpod Secure | Vast.ai lowest | Vast.ai median | Vast.ai offers |
|---|---|---|---|---|---|
| RTX 3090 (24 GB) | $0.22 | $0.50 | $0.15 | $0.22 | 39 |
| RTX 4090 (24 GB) | $0.34 | $0.89 | $0.30 | $0.46 | 41 |
| RTX 5090 (32 GB) | $0.69 | $1.39 | $0.47 | $0.70 | 61 |
- Runpod: runpod.io/pricing, page "Updated December 11, 2026", read 10:42 UTC. The card only; disk extra; no data fees.
- Vast.ai: its public offers listing (cloud.vast.ai/api/v0/bundles), 11:14 UTC; single GPU, verified hosts, available, on-demand. Hourly figure = GPU plus the default disk; bandwidth extra, set by each host. RTX 4090 listings of 22 GB and 48 GB left out.
- Vast.ai moves: its cheapest RTX 4090 that morning was $0.40 (10:16 UTC), $0.34 (10:42), $0.35 (11:00) and $0.30 (11:14); the median $0.46, $0.44, $0.47 and $0.46.
- Like with like: Vast.ai's verified hosts include data centers and individuals, so they're set against Runpod Community (vetted individual providers). Runpod Secure (T3/T4 data centers) is the dearer tier.

## The differences that decide it
| | Runpod | Vast.ai |
|---|---|---|
| Prices | One price list: "Community Cloud $0.34/hr, Secure Cloud $0.89/hr" (RTX 4090) | "a marketplace, not a fixed-price provider. Hosts set their own rates" |
| Tiers | Community: "a vetted, secure peer-to-peer system"; Secure: "Operates in T3/T4 data centers" | Unverified (hidden by default), Verified ("passed our internal tests"), Secure Cloud (Datacenter) |
| Cheaper, interruptible machines | None: "No. Runpod sells on-demand pods, billed per second." | "Interruptible instances use a bidding system"; "often 50%+ cheaper than on-demand"; "May be paused if outbid or if on-demand requested" |
| On-demand | "cannot be displaced by another customer while it runs" | "Cannot be interrupted" |
| Billing | By the second | By the second |
| Data in and out | "no fees for data ingress or egress" | "per byte for both ingress and egress. Rates are host-set" (shown per TB) |
| Stopped disk | Volume disk $0.20/GB/month stopped ($0.10 running); container disk not charged when stopped, and erased | "Storage costs vary by host and are typically higher for stopped instances than running instances." |
| ComfyUI | Official template; "set COMFYUI_PASSWORD to a password of at least 12 characters. ComfyUI doesn't start without it"; first start "can take up to 30 minutes" | Recommended "ComfyUI" template, opened from the Instance Portal; "downloads can take an hour or more" on slow hosts; not charged while "Loading" |
| Credit | Prepaid; "you can start with as little as $10" | Prepaid; "The minimum deposit amount on Vast.ai is $5." |
| Refunds | "Runpod credits are non-refundable and cannot be withdrawn once deposited." | "After spending credits, there are absolutely no refunds." Unspent: "In most cases we can refund unspent credits" (card yes, crypto no) |
| At a $0 balance | "Runpod automatically stops all of your running Pods." "Pods without a network volume are terminated, and their data can't be recovered." | "Your instances are stopped automatically." Disk storage keeps billing; data "scheduled for deletion" unless you add credit |

## Stop paying (both, every time)
1. Save your pictures and files first.
2. Stop is the square icon on both: the GPU is handed back, but the disk keeps billing.
3. Delete with the trash icon: Terminate on Runpod ("Terminating permanently deletes all data not stored in a network volume"), Destroy on Vast.ai ("Permanently deletes instance and all data").
4. Check the Pods page (Runpod) or the Instances page (Vast.ai) is empty.
5. Turn on the low-balance alert: Runpod Settings → Notification settings → Low balance notification; Vast.ai: low balance email notification.

## Open-source tools that work on either
- SkyPilot (Apache 2.0): launches the same job on many clouds; its README lists RunPod and Vast.ai. https://github.com/skypilot-org/skypilot
- dstack (MPL-2.0): runs jobs on GPU clouds; its backends page covers Runpod and Vast.ai. https://github.com/dstackai/dstack
- ComfyUI (GPL-3.0): the picture app; both makers have a template. Trying both? Its README: "drag any image … made with ComfyUI onto the canvas to get back the full workflow that made it, seeds included" (the model files still have to be on the second machine). https://github.com/Comfy-Org/ComfyUI
- Ollama (MIT): runs chat models. https://github.com/ollama/ollama
- vLLM (Apache 2.0): serves chat models. https://github.com/vllm-project/vllm

## Sources (checked 13 December 2026)
- Runpod pricing: https://www.runpod.io/pricing
- Runpod Pod pricing: https://docs.runpod.io/pods/pricing
- Runpod billing: https://docs.runpod.io/accounts-billing/billing
- Runpod cloud types: https://docs.runpod.io/pods/overview
- Runpod ComfyUI tutorial: https://docs.runpod.io/tutorials/pods/comfyui
- Runpod Stop and Terminate: https://docs.runpod.io/pods/manage-pods
- Vast.ai offers listing (public): https://cloud.vast.ai/api/v0/bundles/
- Vast.ai pricing overview: https://docs.vast.ai/guides/pricing
- Vast.ai instance pricing: https://docs.vast.ai/guides/instances/pricing
- Vast.ai instance types: https://docs.vast.ai/guides/instances/choosing/instance-types
- Vast.ai rental types FAQ: https://docs.vast.ai/guides/reference/faq/rental-types
- Vast.ai billing: https://docs.vast.ai/guides/reference/billing
- Vast.ai quickstart: https://docs.vast.ai/guides/get-started/quickstart
- Vast.ai finding and renting: https://docs.vast.ai/guides/instances/choosing/find-and-rent
- Vast.ai managing instances: https://docs.vast.ai/guides/instances/manage-instances
- dstack backends: https://dstack.ai/docs/concepts/backends
Not affiliated with Runpod, Vast.ai, NVIDIA, Comfy Org, SkyPilot, dstack, Ollama or vLLM. No referral links.
```
