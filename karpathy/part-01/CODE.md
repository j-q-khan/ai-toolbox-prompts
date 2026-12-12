# Full code: Karpathy nanoGPT: Train a Tiny GPT on Your Laptop in 3 Minutes

This video's file, our own, written from nanoGPT's README (checked 2026-12-12), not run. Also in `guide/karpathy-github/part-01/` with its README.md.

### run_nanogpt_cpu.py
```
"""Run nanoGPT's laptop (CPU) Shakespeare example, exactly as its README prints it.

Our own helper (The AI Toolbox, Karpathy for Beginners, Part 1). It holds no nanoGPT code:
it clones Andrej Karpathy's nanoGPT (MIT licence) at a fixed commit into a NEW folder,
then runs the README's install line and its three commands in order.
Needs Python 3.11+ (current PyTorch asks for it), git and internet. Run it inside a fresh virtual environment (README.md).
Usage: python run_nanogpt_cpu.py [folder] [cpu|mps]     (mps = Apple Silicon Mac, training only)
Written from the README checked 2026-12-12; not run for the video.
"""
import os, shutil, stat, subprocess, sys

REPO = "https://github.com/karpathy/nanoGPT.git"
COMMIT = "3adf61e154c3fe3fca428ad6bc3818b27a3b8291"  # 2025-11-12, the latest commit on 2026-12-12
INSTALL = ["torch", "numpy", "transformers", "datasets", "tiktoken", "wandb", "tqdm"]


def run(args, cwd=None):
    print("\n>>", " ".join(args), flush=True)
    subprocess.run(args, cwd=cwd, check=True)


def remove(folder):
    for root, _, files in os.walk(folder):  # git makes some files read-only on Windows
        for name in files:
            os.chmod(os.path.join(root, name), stat.S_IWRITE)
    shutil.rmtree(folder, ignore_errors=True)
    return not os.path.exists(folder)


def main():
    if sys.prefix == sys.base_prefix:
        sys.exit("Activate a fresh virtual environment first (see README.md). Nothing was changed.")
    folder = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "nanoGPT")
    device = sys.argv[2] if len(sys.argv) > 2 else "cpu"
    if device not in ("cpu", "mps"):
        sys.exit("The device must be cpu or mps.")
    if os.path.exists(folder):
        sys.exit(f"{folder} already exists. Give a new folder name. Nothing was changed.")
    py = sys.executable
    train = ["train.py", "config/train_shakespeare_char.py", f"--device={device}", "--compile=False",
             "--eval_iters=20", "--log_interval=1", "--block_size=64", "--batch_size=12", "--n_layer=4",
             "--n_head=4", "--n_embd=128", "--max_iters=2000", "--lr_decay_iters=2000", "--dropout=0.0"]
    try:
        run(["git", "clone", REPO, folder])
        run(["git", "checkout", "--quiet", COMMIT], cwd=folder)
        run([py, "-m", "pip", "install", *INSTALL])
        run([py, "data/shakespeare_char/prepare.py"], cwd=folder)
        run([py, *train], cwd=folder)
        run([py, "sample.py", "--out_dir=out-shakespeare-char", "--device=cpu"], cwd=folder)
    except (subprocess.CalledProcessError, KeyboardInterrupt) as err:
        gone = remove(folder)  # leave no half-made clone behind
        where = "was removed" if gone else "could not be removed: please delete it"
        sys.exit(f"Stopped ({err}). The folder {folder} {where}. The packages stay in your virtual environment.")
    print(f"\nDone. The trained model is in {os.path.join(folder, 'out-shakespeare-char')}.")


if __name__ == "__main__":
    main()
```
