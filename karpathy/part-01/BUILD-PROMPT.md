Paste this into Claude Code or another A.I. assistant that can run commands on your computer. It asks before each step and works only in a new scratch folder. Written from nanoGPT's README, checked 2026-12-12. Nothing here was run for the video.

Goal: train Andrej Karpathy's nanoGPT on the Shakespeare text on my computer's CPU, using the "I only have a macbook (or other cheap computer)" run from its README, then show me what it writes.
Steps, in order. Show me each command and wait for my yes before running it:
1. Check, read-only, that Python 3.11 or newer (current PyTorch needs it) and git are installed, and tell me my operating system. On a Mac, tell me whether it's Apple Silicon.
2. Make a new folder called nanogpt-scratch in my home folder (stop if it exists), and inside it a virtual environment called nanogpt-env. Use that environment's Python for every later step.
3. Clone https://github.com/karpathy/nanoGPT.git into nanogpt-scratch/nanoGPT and check out commit 3adf61e154c3fe3fca428ad6bc3818b27a3b8291.
4. Install exactly the README's line into the virtual environment: pip install torch numpy transformers datasets tiktoken wandb tqdm
5. From the nanoGPT folder run: python data/shakespeare_char/prepare.py
6. Then run: python train.py config/train_shakespeare_char.py --device=cpu --compile=False --eval_iters=20 --log_interval=1 --block_size=64 --batch_size=12 --n_layer=4 --n_head=4 --n_embd=128 --max_iters=2000 --lr_decay_iters=2000 --dropout=0.0
   On an Apple Silicon Mac, offer --device=mps instead of --device=cpu (the README says it "can significantly accelerate training (2-3X)").
7. Then run: python sample.py --out_dir=out-shakespeare-char --device=cpu
8. Tell me the last loss it printed and compare it with the README's CPU figure, 1.88 (lower is better), and show me the first sample.
Safety: never use my global Python, never run anything as administrator or with sudo, don't change any other folder, and send nothing anywhere except the downloads above. If a step fails, stop, show me the error, and ask before deleting nanogpt-scratch.
Output: the commands you ran, the final loss, one sample, and how to delete nanogpt-scratch when I'm done.
