# Full code: GPU for AI: Rent a Cloud GPU or Buy Your Own? (Plus the Free Options)

This video's file, written from Runpod's, NVIDIA's, Google's, Kaggle's and Ollama's own pages and the repos named (checked 2026-12-13), not run. Also in `guide/rent-gpu-for-ai-github/part-04/`.

### rent-or-buy-calculator.md
```
# Rent or buy a GPU for AI: the break-even calculator
Checked 13 December 2026 from the pages in Sources. Nothing here was run for the video. The worked numbers are an example, not advice: fill in your own, and check each page on your day, because prices move.

## 1. Your numbers (fill in)
| What | Your number | Where to get it |
|---|---|---|
| Hours a week you'd really use a card | ___ | Your own week |
| GPU memory (VRAM) your biggest model needs, in GB | ___ | The model's page, or the bonus check below |
| The card you'd buy, and its price | ___ | The maker's or a major shop's own page, with the date |
| The same card's hourly price to rent | ___ | runpod.io/pricing (or another rental page), with the date |
| GB of models and files you'd keep on a rented machine | ___ | Your model folder |
| Your electricity price per kWh | ___ | Your power bill (left blank here: no source gives one figure for everyone) |

## 2. The sums
- Break-even hours = card price ÷ hourly rent.
- Weeks to break even = break-even hours ÷ your hours a week.
- Stopped disk on Runpod, per month = GB kept × $0.20 (volume disk while the Pod is stopped; $0.10 while it runs).
- Card power per hour of use = card watts ÷ 1000 × your price per kWh. This is the card only: the whole computer draws more.
- What pushes break-even later (buying looks worse): the rest of the computer, the power bill.
- What pushes it earlier (renting looks worse): hours you leave a rented machine on, and a stopped machine's disk.

## 3. Example: an RTX 5090 bought (launch price, January 2025) vs rented (13 December 2026)
| | Figure | Source |
|---|---|---|
| Buy | $1,999, the launch price ("available on Jan. 30 at $1,999") | NVIDIA's newsroom, 6 Jan 2025, read 13 Dec 2026 |
| Rent | $0.69 an hour, Community Cloud ($1.39 Secure Cloud) | runpod.io/pricing, page "Updated December 11, 2026", read 11:41 UTC 13 Dec 2026 |
| Break-even | $1,999 ÷ $0.69 = about 2,897 hours | |
| At 4 hours a day (28 a week) | about 103 weeks, roughly 2 years | |
| At 8 hours a day (56 a week) | about 52 weeks, roughly 1 year | |
| At 5 hours a week | about 579 weeks, over 11 years | |
| Card power | 575 W "Total Graphics Power"; 1000 W "Required System Power" | NVIDIA's RTX 5090 specs |
| Stopped disk, example | 50 GB kept stopped on Runpod = 50 × $0.20 = $10 a month | runpod.io/pricing |
- $1,999 is NVIDIA's launch price from January 2025 (its RTX 5090 page shows no price as text today); shops may charge a different price. Put in what you would really pay.
- The RTX 5090 has 32 GB of GPU memory (NVIDIA). A model that needs more usually means renting a data-center card: on 13 Dec 2026 Runpod listed the A100 PCIe (80 GB) at $1.19 an hour on Community Cloud ($2.09 Secure) and the H100 PCIe (80 GB) at $1.99 ($2.89 Secure).

## 4. Privacy
A rented card sits in someone else's computer. Keep personal files and real passwords off it; use dummy files and keys you can throw away. Anything private: Runpod's Secure Cloud ("Production, sensitive data", Runpod's docs) or your own card.

## 5. Small jobs without a card: Colab and Kaggle
- Google Colab, in Google's words: "Colab is free of charge to use." "Colab resources are not guaranteed and not unlimited, and usage limits sometimes fluctuate." "In the version of Colab that is free of charge notebooks can run for at most 12 hours, depending on availability and your usage patterns." "Runtimes will time out if you are idle." "Colab does not publish these limits."
- Apps that open in their own web page, on the free version: Colab's FAQ lists "bypassing the notebook UI to interact primarily via a web UI" among the things "disallowed from managed Colab runtimes running free of charge", which "may be terminated at any time without warning". ComfyUI is used through its own web page, so read that rule before you plan a ComfyUI job on free Colab.
- Kaggle, in Kaggle's words: "Explore and run AI code in free cloud notebooks with GPUs." (its Notebooks page, kaggle.com/code). Its own command-line tool (Kaggle CLI) shows the "weekly GPU and TPU accelerator quota" for Kaggle notebooks with `kaggle quota` (used, remaining and total hours, and when it refreshes). It needs Python 3.11 or newer and your Kaggle credentials. Kaggle's docs list "NvidiaTeslaT4" (GPU T4 ×2) as the default GPU, "as of Sep 2026". The number of hours wasn't on a Kaggle page we could read, so it isn't given here.

## 6. Before you buy: does your model fit your card?
If you have Ollama, run your model, then type this in a terminal:
~~~
ollama ps
~~~
Ollama's FAQ: "100% GPU means the model was loaded entirely into the GPU"; "48%/52% CPU/GPU means the model was loaded partially onto both the GPU and into system memory". Under 100% GPU, the model doesn't fit your card's memory: that's the job to rent a bigger card for, or the reason to buy one.

## 7. Stop paying (every rented machine)
1. Save your pictures and files first.
2. Stop is the square icon: the GPU is handed back, but the disk keeps billing ($0.20/GB/month for a stopped volume disk on Runpod).
3. Delete with the trash icon: Terminate on Runpod ("Terminating permanently deletes all data not stored in a network volume"); on Vast.ai it's Destroy.
4. Check the Pods page is empty.

## 8. Open-source tools that work on your card, a rented one, or a notebook
- Ollama (MIT): runs chat models; `ollama ps` shows whether one fits. https://github.com/ollama/ollama
- llama.cpp (MIT): "LLM inference in C/C++", runs chat models. https://github.com/ggml-org/llama.cpp
- ComfyUI (GPL-3.0): makes pictures and video from node graphs. https://github.com/Comfy-Org/ComfyUI
- Unsloth notebooks (LGPL-3.0): training notebooks with "Open in Colab" and "Open in Kaggle" links. https://github.com/unslothai/notebooks
- Kaggle CLI (Apache-2.0): Kaggle's official command-line tool; `kaggle quota` shows your weekly GPU hours. https://github.com/Kaggle/kaggle-cli

## Sources (checked 13 December 2026)
- Runpod pricing: https://www.runpod.io/pricing
- Runpod billing: https://docs.runpod.io/accounts-billing/billing
- Runpod Stop and Terminate: https://docs.runpod.io/pods/manage-pods
- Runpod choosing a Pod (Secure Cloud): https://docs.runpod.io/pods/choose-a-pod
- NVIDIA RTX 50 Series launch (6 January 2025): https://nvidianews.nvidia.com/news/nvidia-blackwell-geforce-rtx-50-series-opens-new-world-of-ai-computer-graphics
- NVIDIA RTX 5090: https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090/
- Google Colab FAQ: https://research.google.com/colaboratory/faq.html
- Kaggle Notebooks: https://www.kaggle.com/code
- Kaggle CLI quota: https://github.com/Kaggle/kaggle-cli/blob/main/skills/references/quota.md
- Kaggle CLI kernels (accelerators): https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels.md
- Ollama FAQ: https://github.com/ollama/ollama/blob/main/docs/faq.mdx
Not affiliated with Runpod, Vast.ai, NVIDIA, Google, Kaggle, Ollama, llama.cpp (ggml-org), Comfy Org or Unsloth. No referral links.
```
