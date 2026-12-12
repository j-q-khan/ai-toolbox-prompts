# Train a tiny GPT on your laptop with nanoGPT (Karpathy for Beginners, Part 1)

`run_nanogpt_cpu.py` is our own short helper. It contains none of nanoGPT's code. It clones Andrej Karpathy's nanoGPT (MIT licence) at a fixed commit, then runs the steps his README prints for "I only have a macbook (or other cheap computer)":

1. `pip install torch numpy transformers datasets tiktoken wandb tqdm` (the README's install line)
2. `python data/shakespeare_char/prepare.py` (downloads the 1 MB Shakespeare file, writes `train.bin` and `val.bin`)
3. `python train.py config/train_shakespeare_char.py --device=cpu --compile=False --eval_iters=20 --log_interval=1 --block_size=64 --batch_size=12 --n_layer=4 --n_head=4 --n_embd=128 --max_iters=2000 --lr_decay_iters=2000 --dropout=0.0`
4. `python sample.py --out_dir=out-shakespeare-char --device=cpu`

The README says the CPU run "still runs in about ~3 minutes, but gets us a loss of only 1.88". That is his figure; your time depends on your computer. Nothing here was run for the video.

## What you need
- Python 3.11 or newer (the current PyTorch, 2.15.0 on 12 December 2026, asks for 3.11+), and git.
- Internet: it downloads nanoGPT, the Python packages (PyTorch is the big one) and the Shakespeare file. No account and no key.

## Run it
Use a fresh virtual environment in a scratch folder, so nothing mixes with your other Python work. The script refuses to run outside one.

Windows (PowerShell):
```
python -m venv nanogpt-env
nanogpt-env\Scripts\python run_nanogpt_cpu.py nanoGPT
```
(This calls the virtual environment's own Python directly, so you don't need `Activate.ps1`, which PowerShell's default script policy often blocks.)

Mac or Linux (Terminal):
```
python3 -m venv nanogpt-env
source nanogpt-env/bin/activate
python run_nanogpt_cpu.py nanoGPT
```

On an Apple Silicon Mac, `python run_nanogpt_cpu.py nanoGPT mps` trains with `--device=mps` (the README: "can significantly accelerate training (2-3X)"). Sampling stays on the CPU.

## What you'll see
- A line per training step, in the form `iter N: loss X, time ...`, and every 250 steps a `step N: train loss ..., val loss ...` line.
- At the end, a few blocks of Shakespeare-style text with made-up names and words.

## If it stops
The script stops at the first failed step and deletes the half-made nanoGPT folder (it tells you if it couldn't). The packages it installed stay in the virtual environment; delete the `nanogpt-env` folder to remove them.

## Notes
- nanoGPT's README now says: "nanoGPT (this repo) is now very old and deprecated but I will leave it up for posterity", and points to nanochat. The laptop run is still in it.
- Pinned commit: `3adf61e154c3fe3fca428ad6bc3818b27a3b8291` (12 November 2025), the latest on 12 December 2026.
- Where next (linked, not copied): microgpt (https://gist.github.com/karpathy/8627fe009c40f57531cb18360106ce95), build-nanogpt and its lecture (https://github.com/karpathy/build-nanogpt), nanochat (https://github.com/karpathy/nanochat).

Not affiliated with Andrej Karpathy, OpenAI, GitHub, Apple, NVIDIA or the PyTorch Foundation. Andrej Karpathy does not endorse this channel.

Sources (checked 2026-12-12): https://github.com/karpathy/nanoGPT (README, LICENSE, config/train_shakespeare_char.py, data/shakespeare_char/prepare.py, train.py, sample.py).
