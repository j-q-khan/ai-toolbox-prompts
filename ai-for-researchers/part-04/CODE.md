# Full code: AI for Math: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs and the GitHub API (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-math-ai-tools.md
```
# Top 10 free, open-source AI tools for maths research (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-math-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI assistant gives you is a starting point. Unpublished results go only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder.
- Use invented or textbook problems only. No unpublished work until your institution approves the tool.
- The online pages (SymPy Live, SageMathCell, LeanExplore's hosted server) run on someone else's computer: invented problems only there too.

## Licences in plain words
- MIT, BSD 3-Clause, Apache 2.0: you can use and change the code freely; keep the licence notice.
- GPL v2 or later (SageMath): you can use and change the code freely, but changes you share must stay open too.

## Model weights
None of the ten ships trained-model weights under separate terms (checked in the repos list, 2026-12-13). Lean Copilot and LeanDojo-v2 can use models you bring yourself: check each model's own licence before paid work.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | SymPy | A free computer algebra system for symbolic maths in Python | BSD 3-Clause | 2026-12-12 | Try SymPy Live in your browser (https://live.sympy.org/) or pin release 1.14.0 in a test folder | https://github.com/sympy/sympy |
| 2 | SageMath | A full maths system, a free alternative to the big paid packages | GPL v2 or later | 2026-12-13 | Try SageMathCell in your browser (https://sagecell.sagemath.org/) with invented problems; a local install is large | https://github.com/sagemath/sage |
| 3 | sagemath-mcp (community, XBP-Europe, not SageMath's own) | A server that lets an AI assistant run a sandboxed part of SageMath, through MCP (a standard way for assistants to connect to apps) | MIT | 2026-12-13 | Very new (release v0.14.0, 2026-12-13): pin it and use invented problems in a test folder | https://github.com/XBP-Europe/sagemath-mcp |
| 4 | Lean 4 | A proof assistant: you write a proof in its language and it checks every step | Apache 2.0 | 2026-12-13 | Intermediate. Pin a release (v4.36.0 was latest) | https://github.com/leanprover/lean4 |
| 5 | Mathlib | The shared maths library that Lean's users maintain | Apache 2.0 | 2026-12-13 | Tagged to match each Lean version (v4.36.0 was latest) | https://github.com/leanprover-community/mathlib4 |
| 6 | lean-lsp-mcp (community, one developer, not Lean's own) | A server that lets an AI assistant work inside Lean: it sees what Lean reports and searches for theorems | MIT | 2026-11-03 | Intermediate. Pin release v0.33.0; a test Lean folder only | https://github.com/oOo0oOo/lean-lsp-mcp |
| 7 | Lean Copilot (LeanDojo team) | Language models inside Lean that suggest the next proof step or search for a whole proof; Lean still checks it | MIT | 2026-11-16 | Intermediate. Pin release v4.36.0, matched to your Lean version | https://github.com/lean-dojo/LeanCopilot |
| 8 | LeanExplore (community) | A search engine for Lean's definitions and theorems, with a hosted server for assistants (no Python install, account or key) | Apache 2.0 | 2026-12-09 | The hosted server is the easy start; it runs elsewhere, so invented problems only | https://github.com/lean-explore/lean-explore |
| 9 | LeanDojo-v2 (LeanDojo team) | Trains, tests and runs automatic theorem provers for Lean 4 | MIT | 2026-11-04 | The heaviest of the ten: for researchers training provers. Pin release v1.0.9 | https://github.com/lean-dojo/LeanDojo-v2 |
| 10 | Manim (Community edition) | A Python engine for explanatory maths animations, for talks and lectures | MIT | 2026-12-07 | Pin release v0.22.1 (not the v0.30 pre-release) in a test folder | https://github.com/ManimCommunity/manim |

## The mistake to avoid
Working that looks right isn't checked. And Lean checks the statement as you typed it, so make sure it's the theorem you meant.

No statistics (stars, forks, downloads) on purpose. Last pushes, releases and licences from the GitHub API, 2026-12-13.
```
