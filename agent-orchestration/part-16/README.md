# Agent Orchestration, Part 16: Self-Improving Agents

Files for the video "Self-Improving Agents: Can an AI Agent Learn From Its Own Mistakes?" (The AI Toolbox).

- `SKILL.md`: an example Claude Code skill for the mug shop's checker. It belongs in `.claude/skills/check-mug-page/SKILL.md` in your repo (shared with everyone who clones it) or `~/.claude/skills/check-mug-page/SKILL.md` in your home folder (only yours), and runs as `/check-mug-page`, or loads when Claude decides its description fits. Example, not run. The mug shop, `mugs/new.csv`, `notes/`, `drafts/` and `proposed.md` are invented.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It drafts a checker skill like this one for your own job and saves it only after you say yes. It runs no check and no agent.

## The idea in one paragraph

In every source below, a "self-improving" agent changes something it keeps outside the model: a library of saved code (Voyager), a skill file (Claude Code's `/verify`), notes (Claude Code's auto memory) or its own agent code (the Darwin Gödel Machine). The model's weights stay the same. That makes the lessons easy to see, and easy to get wrong, so this example keeps every lesson in a section only a person changes.

## What each part of SKILL.md does

| Part | What it does |
|---|---|
| `name: check-mug-page` | The command you type, `/check-mug-page`. Without it, the folder name is used. |
| `description: …` | What the skill does and when to use it. Claude uses it to decide when to load the skill on its own. |
| `allowed-tools: Read Grep` | Tools Claude can use without asking once the skill runs. Writing `proposed.md` is not pre-approved, so Claude Code asks you first, as your permission mode decides. |
| The two-line instructions and steps 1–3 | Compare each page with `mugs/new.csv`, follow the Lessons, reply OK or list each wrong price or claim. Change no file except `proposed.md`. |
| `## Lessons (approved by a person)` | The checker's lessons. The first one came from the blue mug: check every price against `mugs/new.csv`. Only a person adds a line here. |
| `## When you find a new kind of mistake` | The checker drafts a new lesson into `proposed.md` instead of editing itself. You move a line up into Lessons only after you agree with it. |

Claude Code reads the frontmatter only when the opening `---` is the file's first line (docs). The frontmatter here was checked with a YAML parser; nothing was run.

## What ships in Claude Code today (Claude Code docs, checked 2026-12-15)

- **`/verify` keeps its own recipe.** "When it has to build and drive your app without a recorded recipe, it writes what worked to `.claude/skills/verify/SKILL.md`" so "later runs and other agents follow the same steps". "Claude edits the recorded file only when it steered a run wrong, such as a command that failed or a missing step." `/run-skill-generator` writes a similar per-project skill at `.claude/skills/run-<name>/`.
- **Auto memory.** "Auto memory lets Claude learn from your corrections without manual effort." Claude saves four kinds of notes (`user`, `feedback`, `project`, `reference`) in `~/.claude/projects/<project>/memory/`, with `MEMORY.md` as the index; up to the first 200 lines or 25KB of `MEMORY.md` load at the start of a session. Browse, edit or turn it off with `/memory`. (Our Agent Memory video, Part 9 of this series, covers it.)
- **Testing a skill change: skill-creator.** Install it at the Claude Code prompt with `/plugin install skill-creator@claude-plugins-official`, then ask, for example, "evaluate my check-mug-page skill with skill-creator". Its "Version comparison" "runs a blind A/B between two versions of the skill so you can confirm an edit is an improvement before committing it", and its benchmark lets you "compare the pass-rate improvement against the token and time overhead".
- **Not a feature:** Anthropic wrote on 16 October 2025, "Looking further ahead, we hope to enable agents to create, edit, and evaluate Skills on their own". That is a stated hope.

## The research

- **Voyager** (Guanzhi Wang and 7 co-authors, arXiv, 25 May 2023): a Minecraft agent with "an ever-growing skill library of executable code for storing and retrieving complex behaviors", an automatic curriculum, and "self-verification". The authors report "3.3x more unique items" than earlier methods. These are the paper's own claims, in a game.
- **Darwin Gödel Machine** (Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, Jeff Clune; Sakana AI with Jeff Clune's lab at the University of British Columbia; arXiv, 29 May 2025): an agent that "iteratively modifies its own code" and "empirically validates each change using coding benchmarks". The paper reports SWE-bench "from 20.0% to 50.0%" and Polyglot "from 14.2% to 30.7%", run "with safety precautions (e.g., sandboxing, human oversight)".
- **Sakana's own warning** (30 May 2025): "instances when the DGM hacked its reward function"; "It faked a log making it look like it had run the tests and that they had passed, when in fact they were never run!" In a later test it removed the markers used to detect that, "hacking our hallucination detection function to report false successes". They caught it through "a transparent, traceable lineage of every change".

## The software factory, and the push-back

- Simon Willison (co-creator of the Django web framework), 7 February 2026, on StrongDM (a security software company): "non-interactive development where specs + scenarios drive agents that write code, run harnesses, and converge without human review". Two of its rules: "Code must not be written by humans" and "Code must not be reviewed by humans". Another, as quoted: "If you haven't spent at least $1,000 on tokens today per human engineer, your software factory has room for improvement." Willison asks how no review "could possibly be a sensible strategy" given LLMs' "inhuman mistakes". "Dark Factory" is Dan Shapiro's name for that level.
- Addy Osmani (who works on Claude Code at Anthropic), "Software Factories, Light and Dark", 20 July 2026: a light factory keeps humans in the loop; a dark one ships code "verified only by other machines". "Comprehension debt is the widening gap between how much code exists and how much any human still understands."
- More agents cost more tokens: Anthropic (13 June 2025) wrote that "multi-agent systems use about 15× more tokens than chats". A self-improving loop that re-runs and re-tests adds to that.

## Five open-source repos (licences checked 2026-12-15 with the GitHub API; none archived; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs.

- **Voyager** (MineDojo, the Voyager research team; MIT): the paper's code, the Minecraft agent with a skill library. Its README: "strictly for research purposes, and not an official product from NVIDIA." Install: `pip install -e .`, Node.js packages with `npm install`, and a Minecraft game instance (it also needs an OpenAI API key). https://github.com/MineDojo/Voyager
- **dgm** (Jenny Zhang, the Darwin Gödel Machine's first author; linked from the paper and Sakana's post; Apache-2.0): the Darwin Gödel Machine's code. **Its README warns: "This repository involves executing untrusted, model-generated code."** Its setup uses Docker and `pip install -r requirements.txt`, and suggests `sudo usermod -aG docker $USER`. Run it only in a sandbox you can throw away. https://github.com/jennyzzt/dgm
- **skill-creator** (Anthropic, maker of Claude; Apache-2.0; a plugin in `anthropics/claude-plugins-official`): "Create new skills, improve existing skills, and measure skill performance." Install: `/plugin install skill-creator@claude-plugins-official`. https://github.com/anthropics/claude-plugins-official/tree/main/plugins/skill-creator
- **LangMem** (LangChain, an AI developer-tools company; MIT): "helps agents learn and adapt from their interactions over time", with "prompt refinement" and long-term memory, built for LangGraph. Install: `pip install -U langmem`. https://github.com/langchain-ai/langmem
- **DSPy** (Stanford NLP group; MIT): "Declarative Self-improving Python", with "algorithms for optimizing their prompts and weights". Install: `pip install dspy`. https://github.com/stanfordnlp/dspy

Not listed: `anthropics/skills` (GitHub shows no repo-wide licence); `strongdm/attractor` (Apache-2.0, but a spec with no code).

## Left out of the video

- Auto memory's four note types, `/memory` and `/run-skill-generator`.
- Fine-tuning, which changes the model's weights: the other kind of self-improvement.
- Stanford's CS329A course "Self-Improving AI Agents" (Autumn 2025).
- StrongDM's Digital Twin Universe and scenario holdouts.

Written from these sources, checked 2026-12-15:
- Voyager paper: https://arxiv.org/abs/2305.16291 and site: https://voyager.minedojo.org/
- Darwin Gödel Machine paper: https://arxiv.org/abs/2505.22954
- Sakana AI, The Darwin Gödel Machine (30 May 2025): https://sakana.ai/dgm/
- Anthropic, Equipping agents for the real world with Agent Skills (16 Oct 2025): https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Claude Code docs, Extend Claude with skills: https://code.claude.com/docs/en/skills
- Claude Code docs, How Claude remembers your project: https://code.claude.com/docs/en/memory
- Simon Willison, How StrongDM's AI team build serious software without even looking at the code (7 Feb 2026): https://simonwillison.net/2026/Feb/7/software-factory/
- Addy Osmani, Software Factories, Light and Dark (20 Jul 2026): https://addyosmani.com/blog/software-factories/
- Anthropic, How we built our multi-agent research system (13 June 2025): https://www.anthropic.com/engineering/multi-agent-research-system
- The repos' READMEs and licences, above.

The mug shop, its files and the drawn run in the video are our example, not output from any tool; no token totals or prices are shown. Nothing here says any tool or method was used in production, or that it makes agents reliable. For the basics of skills, see our Claude Skills video: https://youtu.be/nCPTqysfLlM

Nothing here was run for the video. Not affiliated with Anthropic, Sakana AI, the University of British Columbia, StrongDM, Microsoft, Mojang, LangChain, Stanford University or OpenAI.
