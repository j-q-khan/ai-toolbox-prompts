# Spec Driven Development with Claude Code: Spec Kit vs OpenSpec vs Kiro (AI Harness Engineering, Part 5)

Files for the video. Written from GitHub's Spec Kit docs, OpenSpec's and BMAD's READMEs and docs, Kiro's docs and pricing page, and Birgitta Böckeler's article, all checked 2026-12-15. **Nothing here was installed or run for the video**: read each file before you use it, and try it first in a scratch copy of your repo.

| File | What it is |
|---|---|
| `spec-template.md` | A one-page spec for a dummy feature (export a task list as CSV). Copy it to `specs/your-feature/spec.md` and change every line, or paste it into `/speckit-specify` or `/openspec-propose`. |
| `sdd-tools-compared.md` | Spec Kit, OpenSpec, Kiro and BMAD side by side: maker, licence, latest release, install step, what each writes, commands in Claude Code, price. Dated and sourced. |
| `BUILD-PROMPT.md` | A prompt for Claude Code: it writes a one-page spec with you, waits for your yes, then builds from it one rule at a time, test first. It installs nothing and asks before every change. |

## Spec-driven development in one paragraph
You write what the software should do first, as a spec, and the coding agent builds from it, instead of being prompted one change at a time. GitHub's Den Delimarsky (2 September 2025): the spec "becomes the source of truth your tools and AI agents use to generate, test, and validate code." Birgitta Böckeler (Thoughtworks, on martinfowler.com, 15 October 2025) splits it into three levels: **spec-first** (a spec written for the task at hand), **spec-anchored** (kept afterwards to change the feature later) and **spec-as-source** (people edit only the spec, never the code). The template here is spec-first.

## Use the template without any tool
1. Copy `spec-template.md` to `specs/your-feature/spec.md` in your repo.
2. Fill it in: why, the numbered rules (each one a test can check), the checks that prove it, what's out of scope, open questions. Keep it to one page.
3. In Claude Code, ask it to plan from the spec first, then build one rule at a time with a test for each. `BUILD-PROMPT.md` does exactly this and stops for your yes at each step.

## The tools, as checked on 2026-12-15
- **Spec Kit** (GitHub, MIT, v1.5.0 of 2026-12-09). In Claude Code: `specify init my-project --integration claude`, then `/speckit-constitution`, `/speckit-specify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-implement`, `/speckit-converge`. Older guides and GitHub's 2025 blog use `/specify`, `/plan` and `/tasks`; those are the earlier names. Its reference pages write `/speckit.specify`; Claude Code uses the hyphen.
- **OpenSpec** (Fission AI, MIT, v2.4.1 of 2026-12-12). `openspec init`, then `/openspec-propose NAME` (a folder `openspec/changes/NAME/` with `proposal.md`, `specs/`, `design.md`, `tasks.md`), `/openspec-apply-change`, `/openspec-archive-change`. `openspec view` prints a dashboard.
- **Kiro** (built by "a small, opinionated team within AWS"; not open source). Its own app on desktop (IDE), CLI, web and mobile. Every spec makes `requirements.md` (or `bugfix.md`), `design.md` and `tasks.md`. Prices when checked: Free was $0 a month with 50 credits, Pro was $20 per user a month with 1,000 credits (full list in `sdd-tools-compared.md`; check kiro.dev/pricing).
- **BMAD Method** (BMad Code, LLC; README says MIT). Named agent roles; "Small changes go straight to bmad-build in one step". Installer: `npx bmad-method`.
- Two lighter ones: **speq-skill** (exasol-labs, MIT, v0.32.2) keeps specs small on purpose; **SpecKit Companion** (MIT, v0.42.0; a community VS Code extension, not GitHub's) shows each spec as a page you can comment on.

## Check before you install (looked at as text, never run)
- **Spec Kit** installs from PyPI (`uv tool install specify-cli`); the docs recommend pinning a release tag (`uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@vX.Y.Z`). Needs Python 3.11+ and uv; on Windows its PowerShell scripts need PowerShell 7+. For Claude Code it writes skills to `.claude/skills/speckit-COMMAND/SKILL.md` and, by default, adds event handlers (hooks) to `.claude/settings.json`; `--integration-options="--events false"` turns those off. We didn't check which events it registers: look at `.claude/settings.json` after `init`. Its README: catalog listings "are not audits or endorsements, so review community source code before installing or running it."
- **OpenSpec**'s `install.sh` (read in full) downloads `SHA256SUMS` and a ready-built binary from the project's GitHub releases, refuses on a checksum mismatch, and installs to `~/.local/bin`. We didn't look at the Windows `install.ps1`. Or install with npm (`npm install -g @fission-ai/openspec@latest`, Node.js 22.20.0+). `openspec init` puts its skills machine-wide in `~/.agents/skills` (linked into `~/.claude/skills`) unless you add `--scope project`. In a repo set up before OpenSpec 1.0, init with `--tools` or `--force`, or run non-interactively, removes old OpenSpec marker blocks in `CLAUDE.md` and `AGENTS.md` without asking, including edits inside them, so back them up or commit first. It sends anonymous usage stats (command names and version) unless you run `openspec config set telemetry.enabled false` or set `OPENSPEC_TELEMETRY=0`.
- **BMAD**: `npx bmad-method` downloads and runs an npm package. Pin a release (see its install docs) and look at what it adds (`_bmad/` and its skills) before you commit it.
- For a full check of any skill or plugin from GitHub (fix one release, list what it adds, go through every file it loads or runs), see our Claude Skills series, Part 5: https://youtu.be/1TPjAuNcSp0

## The mistake: a spec too long to check
Böckeler, trying the 2025 versions: Kiro turned a small bug into "4 user stories" with "16 acceptance criteria", and spec-kit's Markdown was "very verbose and tedious to review"; "I'd rather review code than all these markdown files." Thoughtworks' Technology Radar (5 November 2025): "some generate lengthy spec files that are hard to review." So:
- Keep the spec to one page, and check it the way you'd check code. GitHub's own post: "your role isn't just to steer. It's to verify."
- In Spec Kit, `specify preset add lean` gives "a shorter, more direct workflow", and `/speckit-analyze` before `/speckit-implement` checks spec, plan and tasks against each other ("It never edits files").
- Size the tool to the job: Kiro's Quick Spec and BMAD's fast lane exist for small changes.

## Sources (checked 2026-12-15)
- GitHub blog, Spec-driven development with AI (Den Delimarsky, 2 September 2025): https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/
- Birgitta Böckeler, Understanding Spec-Driven-Development (15 October 2025): https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- Thoughtworks Technology Radar, Spec-driven development (5 November 2025): https://www.thoughtworks.com/radar/techniques/spec-driven-development
- Spec Kit: https://github.com/github/spec-kit ; docs, Claude Code: https://github.github.io/spec-kit/integrations/claude.html ; command reference: https://github.github.io/spec-kit/reference/agentic-sdd.html ; lean preset: https://github.com/github/spec-kit/tree/main/presets/lean
- OpenSpec: https://github.com/Fission-AI/OpenSpec ; setup: https://openspec.dev/docs/setup ; CLI: https://openspec.dev/docs/cli ; install script: https://openspec.dev/cli/install.sh
- Kiro: https://kiro.dev/about/ ; specs: https://kiro.dev/docs/specs/ ; pricing: https://kiro.dev/pricing/
- BMAD Method: https://github.com/bmad-code-org/BMAD-METHOD
- speq-skill: https://github.com/exasol-labs/speq-skill ; SpecKit Companion: https://github.com/alfredoperez/speckit-companion

Not affiliated with Anthropic, GitHub, Amazon Web Services, Fission AI, BMad Code, Thoughtworks, Exasol Labs or the makers of SpecKit Companion.
