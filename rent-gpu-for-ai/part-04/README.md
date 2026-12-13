# Rent a GPU for AI, Part 4: rent a cloud GPU or buy your own, plus the free options

Files for the video "GPU for AI: Rent a Cloud GPU or Buy Your Own? (Plus the Free Options)". Facts checked 13 December 2026 from Runpod's pricing page, NVIDIA's RTX 5090 page, NVIDIA's newsroom, Google Colab's FAQ, Kaggle's Notebooks page and its own command-line tool docs and Ollama's FAQ. Nothing here was run for the video.

- `rent-or-buy-calculator.md`: the break-even calculator. Fill in your hours a week, the card's price and the hourly rent; the sums, a worked example (an RTX 5090 bought vs rented, labelled as an example), the costs each side hides, Colab and Kaggle in their makers' words, a check that your model fits your card, the stop-paying steps and five open-source tools.
- `BUILD-PROMPT.md`: a prompt for Claude Code (or any assistant that can run commands on your computer). It asks for your own numbers (you read the prices off the pages yourself), works out your break-even and writes a dated table. It fetches nothing and never asks for a key.

The example: NVIDIA launched the RTX 5090 at $1,999 (January 2025); on 13 December 2026 Runpod rented it for $0.69 an hour on Community Cloud. $1,999 ÷ $0.69 is about 2,900 hours, roughly two years at four hours a day. Buying also needs a whole computer and power (575 W for the card, NVIDIA's figure); renting also costs the hours you leave it on and a stopped disk ($0.20 per GB a month on Runpod).

The one rule when you rent: save your files, then delete the machine with the trash icon (Terminate on Runpod, Destroy on Vast.ai).

Not affiliated with Runpod, Vast.ai, NVIDIA, Google, Kaggle, Ollama, llama.cpp (ggml-org), Comfy Org or Unsloth. No referral links.
