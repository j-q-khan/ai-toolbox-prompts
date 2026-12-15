# Full code: Spec Driven Development with Claude Code: Spec Kit vs OpenSpec vs Kiro

Two files from this video, written from GitHub's Spec Kit docs, OpenSpec's and BMAD's READMEs and docs, Kiro's docs and pricing page, and Birgitta Böckeler's article, all checked 2026-12-15; nothing was installed or run. `spec-template.md` is a one-page spec for a dummy feature: copy it to `specs/your-feature/spec.md` (or paste it into `/speckit-specify` or `/openspec-propose`) and change every line. `sdd-tools-compared.md` is a dated, sourced table of the four tools; prices and versions change, so check the makers' pages.

### spec-template.md
```
# Spec: export the task list as a CSV file

One page. A dummy feature to show the shape: change every line for yours.
Template from AI Harness Engineering, Part 5 (checked 2026-12-15).

## Why
People want their tasks in a spreadsheet. Today they copy them by hand.

## What it must do
1. WHEN the user clicks "Export CSV" on the task list, THEN the app downloads tasks.csv.
2. The file starts with one header row: title,status,due_date,assignee
3. It has one row per task the user can see, in the order shown on screen.
4. A field holding a comma, a double quote or a line break is wrapped in double quotes, and each double quote inside it is doubled.
5. WHEN the list is empty, THEN the file holds the header row only.
6. Dates are written as YYYY-MM-DD.

## Checks that prove it
- One automated test per numbered rule above, plus the existing test suite, all passing with the repo's test command.
- By hand: export a list where one title has a comma in it, open the file in a spreadsheet app, and the title stays in one cell.

## Out of scope
- Excel files, filters, scheduled exports, and any new API endpoint.
- Archived tasks.

## Open questions (answer before building)
- Should the file name include the date? (Assumed no.)

## Done when
Every numbered rule has a passing test, nothing out of scope was built, and every open question has an answer written here.
```

### sdd-tools-compared.md
```
# Spec Kit vs OpenSpec vs Kiro (and BMAD), checked 2026-12-15

Read as text from each maker's README, docs and pricing page and the GitHub API on 2026-12-15. Nothing was installed or run. Versions and prices change: check the links before you rely on a row. No star or download counts.

| | Spec Kit | OpenSpec | Kiro | BMAD Method |
|---|---|---|---|---|
| Maker | GitHub (github/spec-kit) | Fission AI (Fission-AI/OpenSpec) | "a small, opinionated team within AWS" (kiro.dev/about) | BMad Code, LLC (bmad-code-org/BMAD-METHOD) |
| Licence | MIT | MIT | Not open source; kirodotdev/Kiro is its issue tracker, with no licence | README: MIT (the GitHub API shows NOASSERTION). "BMad" and "BMAD-METHOD" are trademarks of BMad Code, LLC |
| Latest release | v1.5.0, 2026-12-09 | v2.4.1 "Safer skill updates", 2026-12-12 | An app; no GitHub releases | v7.2.1, 2026-12-07 |
| Where it runs | Inside your coding agent; Claude Code's integration key is claude | Inside your coding agent; Claude Code's tool ID is claude | Its own app: IDE, CLI, Web and Mobile | Inside your coding agent (Claude Code, Codex and others) as skills, or as plugins |
| Install step (looked at as text) | uv tool install specify-cli (PyPI), or pinned: uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@vX.Y.Z; then specify init my-project --integration claude. Needs Python 3.11+ and uv; PowerShell 7+ for its PowerShell scripts | curl -fsSL https://openspec.dev/cli/install.sh piped to sh: downloads a binary and SHA256SUMS from the GitHub releases, refuses on a checksum mismatch, installs to ~/.local/bin. Or npm install -g @fission-ai/openspec@latest (Node.js 22.20.0+). Then openspec init | Download the app from kiro.dev | npx bmad-method (interactive) or npx bmad-method install -m method -t claude-code -y; or in Claude Code: /plugin marketplace add bmad-code-org/bmad-plugins |
| What setup adds for Claude Code | Skills at .claude/skills/speckit-COMMAND/SKILL.md; event handlers in .claude/settings.json unless --integration-options="--events false"; a .specify/ folder | openspec/ (config.yaml, specs/, changes/). Skills go machine-wide to ~/.agents/skills (linked into ~/.claude/skills) unless --scope project. In a repo set up before 1.0, init with --tools or --force (or run non-interactively) removes old OpenSpec marker blocks in CLAUDE.md and AGENTS.md without asking, including edits inside them | Nothing; it's a separate app | A _bmad/ folder and the BMad skills |
| Commands in Claude Code | /speckit-constitution, /speckit-specify, /speckit-plan, /speckit-tasks, /speckit-implement, /speckit-converge; optional /speckit-clarify, /speckit-checklist, /speckit-analyze. Older guides: /specify, /plan, /tasks (2025) | /openspec-explore, /openspec-propose, /openspec-apply-change, /openspec-archive-change (plus update-change and sync-specs by default; more in the expanded profile) | Specs from the + under Specs in the Kiro pane, or Spec in chat | Ask the bmad agent; bmad-build for small changes |
| What it writes | .specify/memory/constitution.md; specs/NNN-feature/spec.md, plan.md, tasks.md (and checklists) | openspec/changes/NAME/ with proposal.md, specs/, design.md, tasks.md; archived to openspec/changes/archive/DATE-NAME/, with the spec updates merged into openspec/specs/ | requirements.md (or bugfix.md), design.md, tasks.md | Briefs, specs, architecture and tickets, sized to the work |
| Lists Claude Code? | Yes (integrations page) | Yes (supported tools) | Not applicable; Kiro is its own agent (Spec Kit and OpenSpec both list Kiro) | Yes (README) |
| Worth knowing | Lean preset: specify preset add lean ("a shorter, more direct workflow"). /speckit-analyze checks spec, plan and tasks against each other and never edits files | Anonymous usage stats (command names and version) unless you opt out: openspec config set telemetry.enabled false, or OPENSPEC_TELEMETRY=0 | Quick Spec writes all three files without approval gates | "Small changes go straight to bmad-build in one step" |
| Price | No price: open source | No price: open source | When checked on 2026-12-15: Free was $0 a month (50 credits); Pro was $20 per user a month (1,000); Pro+ $40 (2,000); Pro Max $100 (5,000); Power $200 (10,000); teams $20 a seat (500 credits a seat); add-on credits $0.04 each. kiro.dev/pricing | README: "100% free and MIT-licensed" |

Spec-driven development, in its sources' words:
- GitHub (Den Delimarsky, 2025-09-02): the spec "becomes the source of truth your tools and AI agents use to generate, test, and validate code."
- Birgitta Böckeler (martinfowler.com, 2025-10-15): spec-first, spec-anchored and spec-as-source. In her tests of the 2025 versions, Kiro turned a small bug into "4 user stories" with "16 acceptance criteria", and spec-kit's files were "very verbose and tedious to review".
- Thoughtworks Technology Radar (2025-11-05, Assess): "some generate lengthy spec files that are hard to review".

Links: github.com/github/spec-kit · github.com/Fission-AI/OpenSpec · kiro.dev/docs/specs · kiro.dev/pricing · github.com/bmad-code-org/BMAD-METHOD · github.blog (Spec-driven development with AI) · martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
```
