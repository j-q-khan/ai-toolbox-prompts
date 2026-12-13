# Full code: Vast.ai Tutorial: Rent a GPU for AI, Step by Step

This video's file, written from Vast.ai's docs, its public offers listing and the repos named (checked 2026-12-13), not run. Also in `guide/rent-gpu-for-ai-github/part-02/`.

### vast-ai-offer-checklist.md
```
# Rent a GPU on Vast.ai, open ComfyUI, then stop paying: the checklist
Checked 13 December 2026 from the pages in Sources. Nothing here was run for the video. Prices and screens change: if a step looks different, check the page named next to it.

## Before you rent
- [ ] Only dummy files, and passwords and API keys you can throw away, on a rented machine. Vast.ai's docs: "Hosts can technically access files on their machines" and "For sensitive data, use verified datacenters." (docs.vast.ai/guides/instances/manage-instances)
- [ ] Verify your email: "Before you can rent a machine or create a team, you must verify your email address." (docs.vast.ai/guides/get-started/quickstart)
- [ ] Billing → Add Credit. "The minimum deposit amount on Vast.ai is $5." Card or crypto.
- [ ] Refunds: "After spending credits, there are absolutely no refunds." Unspent credits: "In most cases we can refund unspent credits" (ask on the website chat; card payments yes, crypto no). Add what one session needs. (docs.vast.ai/guides/reference/billing)
- [ ] Settings: turn on the low balance email notification. Optional: autobilling (credit card only).

## Load the ComfyUI template
- [ ] Templates (cloud.vast.ai/templates/) → search "ComfyUI" → the recommended template called "ComfyUI" → its play button. "This will load the template and take you to the available offers." (docs.vast.ai/guides/templates/quickstart; docs.vast.ai/video-generation)
- [ ] Already on the offers page? Click "Change Template" (upper left) and pick it there.
- [ ] Disk slider, before renting: "The disk size you choose when creating an instance cannot be changed later." Default 10 GB. "Allocate a bit more than you think you need to avoid interruptions", but not much past that: a stopped instance still pays for the whole disk.

## Check an offer
- [ ] Filter at the top: GPU RTX 4090, 1 GPU (or the card your model needs).
- [ ] GPU Memory (VRAM): the RTX 4090 has 24 GB; some listings show a 48 GB variant at a higher price.
- [ ] Price: hover over it. The hourly figure is the GPU plus your disk. Bandwidth (upload and download) is extra, per TB, set by the host. Big model downloads: pick a low bandwidth price.
- [ ] Reliability: "A measure of the machine's historical uptime and health. All machines start at 60%."
- [ ] Label: blue "Secure Cloud (Datacenter)" = in a certified datacenter; "Verified" = passed Vast.ai's internal tests; unverified machines are filtered out by default.
- [ ] Max Duration: the longest rental this offer allows.
- [ ] Selector: on-demand ("Cannot be interrupted"). "Once an instance is rented, you cannot change its type."
- [ ] RENT. "Offer is no longer available"? Someone rented it first: pick another.

## Prices when checked (Vast.ai public offers listing, cloud.vast.ai/api/v0/bundles, 13 December 2026, 10:16–10:24 UTC)
Single GPU, verified hosts, available, on-demand. Hourly price = GPU plus the default storage; bandwidth not included. Hosts set their own prices, so these move all the time.
| Card | Offers | Lowest | Median |
|---|---|---|---|
| RTX 4090 (24 GB) | 47 | $0.40/hr | $0.46/hr |
| RTX 3090 (24 GB) | 42 | $0.16/hr | $0.25/hr |
| RTX 5090 (32 GB) | 59 | $0.46/hr | $0.71/hr |

## Open ComfyUI
- [ ] Instances (cloud.vast.ai/instances/): the status reads Loading first. "fresh pulls may take 10-60 minutes", and "With slow internet and large images, downloads can take an hour or more"; "you're not charged while instances show "Loading" status."
- [ ] When the blue button says Open, click it: the Instance Portal opens.
- [ ] Launch Application under ComfyUI (a new browser tab; "a secure token is appended to the link").
- [ ] Models: the template's start-up script fetches "popular image models and custom nodes".
- [ ] Missing models? ComfyUI's download buttons save to YOUR computer, not the instance ("the interface does not know it is running in the cloud"). Vast.ai's guide gives two ways around it:
  1. Download the model to your computer, then upload it to the instance (Jupyter's Upload button).
  2. In the Instance Portal, open Jupyter Terminal and download it straight to the instance, into the right folder, for example a checkpoint:
     wget --content-disposition -P /workspace/ComfyUI/models/checkpoints/ "MODEL_FILE_URL"
     Use only a model whose licence you've checked, from its own page.
- [ ] Make a picture: Part 1 of this series walks the ComfyUI steps (prompt, Run, the picture in the last box).
- [ ] Download your pictures: Instance Portal → Jupyter → workspace › ComfyUI › output (/workspace/ComfyUI/output) → tick the files → Download. (Or right-click a picture in ComfyUI and save it.)

## Stop paying (do both, every time)
1. [ ] Save your pictures first.
2. [ ] Stop: the square icon. "Pauses instance, preserves data, continues storage charges." The GPU is released, so the hourly GPU charge ends.
3. [ ] Destroy: the trash icon (some pages say Delete). "Permanently deletes instance and all data." All charges end.
4. [ ] Check the Instances page shows no instance. "Instances showing in your account are never free, even if your balance is negative or zero."
- From a terminal, with the vast-cli (pip install vastai, then your own API key, never one shared in a video):
     vastai show instances
     vastai destroy instance INSTANCE_ID
- Balance hits $0: instances are "stopped automatically, but not destroyed"; disk storage keeps billing; the data is "scheduled for deletion" unless you add credit; a saved card "will be periodically and automatically charged to cover any negative balance". Destroy it yourself instead.

## Interruptible: only for jobs that save as they go
- Cheaper ("often 50%+ cheaper than on-demand") because you bid; "May be paused if outbid or if on-demand requested."
- When it loses the bid: "Your instance is stopped (killing running processes)." A long render or training run that hasn't saved starts over.
- Use it only for work that saves to disk often (checkpoints). For anything long, stay on-demand.

## Sources (checked 13 December 2026)
- Quickstart: https://docs.vast.ai/guides/get-started/quickstart
- Pricing overview: https://docs.vast.ai/guides/pricing
- Billing: https://docs.vast.ai/guides/reference/billing
- Billing FAQ: https://docs.vast.ai/guides/reference/faq/billing
- ComfyUI on Vast.ai: https://docs.vast.ai/video-generation
- Templates: https://docs.vast.ai/guides/templates/quickstart
- Finding & Renting (offer cards): https://docs.vast.ai/guides/instances/choosing/find-and-rent
- Instance types: https://docs.vast.ai/guides/instances/choosing/instance-types
- Rental types FAQ: https://docs.vast.ai/guides/reference/faq/rental-types
- Instance Portal: https://docs.vast.ai/guides/instances/connect/instance-portal
- Managing Instances: https://docs.vast.ai/guides/instances/manage-instances
- CLI destroy: https://docs.vast.ai/cli/reference/destroy-instance
- Offers listing (public): https://cloud.vast.ai/api/v0/bundles/
Not affiliated with Vast.ai, Runpod, Comfy Org, NVIDIA, Project Jupyter, Ollama, vLLM, kohya_ss or Stability AI. No referral links.
```
