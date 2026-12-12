# Add the "Karpathy skills" rules to your CLAUDE.md, with a backup (Karpathy for Beginners, Part 3)

`add_karpathy_rules.py` is our own short helper. It contains none of the guidelines. It downloads `CLAUDE.md` from **Jiayuan Zhang's** repo [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) (formerly forrestchang/andrej-karpathy-skills; the old address forwards) at a fixed commit, then:

- **No `CLAUDE.md` in the folder:** saves it as `CLAUDE.md`.
- **A `CLAUDE.md` already there:** copies it to `CLAUDE.md.backup-<date-time>` first, then adds the guidelines at the end, after a blank line. That's the same as the README's "Existing project (append)" lines, plus the backup.
- **The guidelines already in it:** stops and changes nothing.

Why the backup: the README's line for a new project, `curl -o CLAUDE.md …`, writes over any `CLAUDE.md` that's already in the folder. Nothing here was run for the video.

The repo is Jiayuan Zhang's, not Andrej Karpathy's. Its description says the file is "derived from Andrej Karpathy's observations on LLM coding pitfalls". Its README says MIT, but the repo has no licence file (checked 2026-12-12), so we download the file rather than copy it into ours.

## What you need
- Python 3.8 or newer. Nothing to install: standard library only.
- Internet, for one download from raw.githubusercontent.com. No account and no key.

## Run it
Windows (PowerShell) or Mac/Linux (Terminal), with the folder you use Claude Code in:
```
python add_karpathy_rules.py C:\path\to\your\folder
python3 add_karpathy_rules.py ~/path/to/your/folder
```
With no folder named, it uses the current folder.

## What you'll see
One line for the backup (if there was a file), then one line saying it created or added the rules. To check Claude Code picked them up, start a new Claude Code session in that folder, type `/context all`, and look for `CLAUDE.md` under **Memory files** (Claude Code docs, checked 2026-12-12).

To undo: delete `CLAUDE.md` and rename the backup back to `CLAUDE.md` (or, if there was no file before, delete the new one).

## The four rules (the repo's own one-line mottos)
1. **Think Before Coding:** "Don't assume. Don't hide confusion. Surface tradeoffs."
2. **Simplicity First:** "Minimum code that solves the problem. Nothing speculative."
3. **Surgical Changes:** "Touch only what you must. Clean up only your own mess."
4. **Goal-Driven Execution:** "Define success criteria. Loop until verified."

Its own trade-off note: "These guidelines bias toward caution over speed." For tiny fixes, it says to use your judgment. It's meant to be merged with your own project rules: add yours under it.

## The other way: the plugin (from the README)
Inside Claude Code, the README's two commands, exactly as printed (they still use the old forrestchang name, which forwards):
```
/plugin marketplace add forrestchang/andrej-karpathy-skills
/plugin install andrej-karpathy-skills@karpathy-skills
```
The README says this "installs the guidelines as a Claude Code plugin, making the skill available across all your projects". To check it installed, type `/plugin` and look on the **Installed** tab (Claude Code docs, checked 2026-12-12). The repo also has a Cursor rule, `.cursor/rules/karpathy-guidelines.mdc` (see its CURSOR.md).

## Links
- The guidelines repo: https://github.com/multica-ai/andrej-karpathy-skills
- Claude Code docs, CLAUDE.md and memory: https://code.claude.com/docs/en/memory
- Our video, CLAUDE.md Explained: https://youtu.be/EU643UxyjF0
- Our Claude Skills series: https://www.youtube.com/playlist?list=PLMZdUdTyL7f0

Not affiliated with Jiayuan Zhang, Multica, Andrej Karpathy, Anthropic, Cursor or GitHub. Andrej Karpathy does not endorse this channel.

Sources (checked 2026-12-12): the repo's README.md, CLAUDE.md and .claude-plugin files, and the GitHub API (latest commit `2c60614`, 2026-04-20; no licence file).
