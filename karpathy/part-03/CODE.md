# Full code: Karpathy Skills for Claude Code: the CLAUDE.md File With 4 Rules

This video's file, our own, written from the guidelines README (checked 2026-12-12), syntax-checked only, not run. Also in `guide/karpathy-github/part-03/` with its README.md.

### add_karpathy_rules.py
```
"""Add the Karpathy-inspired guidelines to a folder's CLAUDE.md, with a backup first.

Our own helper (The AI Toolbox, Karpathy for Beginners, Part 3). It holds none of the guidelines:
it downloads CLAUDE.md from Jiayuan Zhang's repo multica-ai/andrej-karpathy-skills (its README says MIT;
the repo has no licence file) at a fixed commit, then
  - no CLAUDE.md in the folder: saves it as CLAUDE.md
  - a CLAUDE.md already there: copies it to CLAUDE.md.backup-<date-time>, then adds the guidelines at the end.
Standard library only. Needs Python 3.8+ and internet. No key, no account.
Usage: python add_karpathy_rules.py [folder]        (default: the current folder)
Written from the repo's README, checked 2026-12-12; not run for the video.
"""
import datetime, os, shutil, sys, urllib.request

COMMIT = "2c606141936f1eeef17fa3043a72095b4765b9c2"  # 2026-04-20, the latest commit on 2026-12-12
URL = f"https://raw.githubusercontent.com/multica-ai/andrej-karpathy-skills/{COMMIT}/CLAUDE.md"
MARK = "## 1. Think Before Coding"  # a heading in the guidelines, used to spot a second copy


def download():
    with urllib.request.urlopen(URL, timeout=30) as reply:
        text = reply.read().decode("utf-8")
    if MARK not in text:
        sys.exit("The downloaded file doesn't look like the guidelines. Nothing was changed.")
    return text


def main():
    folder = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    if not os.path.isdir(folder):
        sys.exit(f"{folder} is not a folder. Nothing was changed.")
    target = os.path.join(folder, "CLAUDE.md")
    old = ""
    if os.path.exists(target):
        with open(target, encoding="utf-8") as f:
            old = f.read()
        if MARK in old:
            sys.exit(f"{target} already has the guidelines. Nothing was changed.")
    rules = download()
    if os.path.exists(target):
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        backup = f"{target}.backup-{stamp}"
        shutil.copy2(target, backup)
        print(f"Backup saved: {backup}")
        with open(target, "a", encoding="utf-8") as f:
            f.write(("" if old.endswith("\n") else "\n") + "\n" + rules)
        print(f"Added the four rules to the end of {target}.")
    else:
        with open(target, "w", encoding="utf-8") as f:
            f.write(rules)
        print(f"Created {target} with the four rules.")
    print("Start a new Claude Code session, type /context all, and look for CLAUDE.md under Memory files.")


if __name__ == "__main__":
    main()
```
