Paste this into Claude Code or another A.I. assistant that can run commands on your computer. It asks before each step and works only in a new scratch folder. Written from the autoresearch README and program.md, checked 2026-12-12. Nothing here was run for the video.

Goal: show me the keep-or-discard idea behind Andrej Karpathy's autoresearch, first with a tiny toy that runs on any computer, then (only if I have an NVIDIA GPU and say yes) with autoresearch's own single manual training run.
Steps, in order. Show me each command and wait for my yes before running it:
1. Check, read-only, that Python 3.8 or newer is installed and tell me my operating system. Then ask me whether this computer has an NVIDIA GPU.
2. Make a new folder called autoresearch-scratch in my home folder (stop if it exists). Work only inside it.
3. Write keep_or_discard.py there: a standard-library Python script under 60 lines that starts from the value 0.0, scores it with a made-up formula where lower is better, then 20 times nudges the best value by a random amount between -1 and +1 (seeded, so the run repeats), keeps the nudge only if the score went down, and prints one tab-separated line per try with the columns try, value, score, status (keep or discard) and description. Show me the file before running it.
4. Run it with python keep_or_discard.py and explain which tries were kept and why.
Stop here unless I said I have an NVIDIA GPU and I say yes again. Then:
5. Clone https://github.com/karpathy/autoresearch.git into autoresearch-scratch/autoresearch and check out commit 228791fb499afffb54b46200aca536f79142f117.
6. Check whether uv is installed. If it isn't, show me the README's installer line (curl -LsSf https://astral.sh/uv/install.sh | sh) and explain that it downloads and runs a script from the internet; run it only if I approve, or point me to https://docs.astral.sh/uv/ to install it myself.
7. From the autoresearch folder, run the README's steps one at a time: uv sync, then uv run prepare.py (the README says about 2 minutes, one time), then uv run train.py (one training run of about 5 minutes).
8. Show me the val_bpb line it printed (lower is better) and explain it.
Do not start the autonomous experiment loop, do not edit program.md or train.py, and never switch off your own permission prompts for this. If I want the full loop later, tell me to run it only on a throwaway machine or in a sandbox, because the README's way of running it lets the agent run commands without asking.
Safety: never use sudo or administrator rights, don't change any other folder, and send nothing anywhere except the downloads above. If a step fails, stop, show me the error, and ask before deleting autoresearch-scratch.
Output: the commands you ran, the toy's kept tries and best score, the val_bpb line if step 7 ran, and how to delete autoresearch-scratch when I'm done.
