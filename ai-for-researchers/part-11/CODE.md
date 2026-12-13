# Full code: AI for Statistics: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, LICENSE and DESCRIPTION files, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-statistics-ai-tools.md
```
# Top 10 free, open-source AI tools for statistics (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-statistics-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. When an assistant writes your analysis, ask it to name the test it ran and what that test assumes, and check both against your analysis plan before anything goes in a paper. Unpublished data, participants' data and anything under an ethics or data agreement goes only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page or CRAN), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python or R environment.
- Use invented data or a public data set. No unpublished or participant data until your institution approves the tool.
- The four R tools (gptstudio, ellmer, btw, mcptools) send what you type, and any data the assistant is shown, to the chatbot model you choose. A paid model through your own API key sends it to that company; a free model on your own computer (gptstudio's README names Ollama) keeps it there.
- gptstudio's tools that edit files or run R code start switched off. Turn on only what you need.

## Licences in plain words
- MIT, BSD 3-Clause or Apache 2.0 (all ten): you can use and change the code freely; keep the licence notice.
- Stan: the core is BSD 3-Clause, but its README says "RStan and PyStan are licensed under GPLv3": if you change those interfaces and share the changes, they must stay open under the same licence. CmdStanPy, another Python interface, is BSD 3-Clause.

## Model weights and terms
- None of the ten ships trained model weights. The R chat tools use whichever model you connect, under that provider's own terms.
- gptstudio, ellmer and mcptools carry an "experimental" lifecycle badge on their READMEs: expect changes between releases.
- gptstudio's README says that for an everyday assistant inside RStudio or Positron, "Check out Posit Assistant first", and that gptstudio fits best for sharing a chat app with a team or class.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | gptstudio | A friendly AI chat app inside R: RStudio, Positron or a plain browser | MIT | 2026-12-06 | Fix release: v0.5.0 from GitHub, or 0.4.0 from CRAN; experimental; use a free local model or a test key | https://github.com/MichelNivard/gptstudio |
| 2 | ellmer (Posit) | Lets your R code call large language models from many providers | MIT | 2026-12-10 | Fix release v0.5.2 (CRAN 0.5.2); experimental | https://github.com/tidyverse/ellmer |
| 3 | btw (Posit) | Describes your data frames, packages and help pages to an assistant | MIT | 2026-12-11 | Fix release v1.5.1 (CRAN 1.5.1); it can describe your data, so use invented data frames | https://github.com/posit-dev/btw |
| 4 | mcptools (Posit) | The Model Context Protocol in R: assistants such as Claude Desktop or Claude Code can run R code | MIT | 2026-12-10 | Fix release v1.0.3 (CRAN 1.0.3); experimental; the assistant runs code in your R session, so use a test folder | https://github.com/posit-dev/mcptools |
| 5 | SciPy | Scientific computing in Python; its statistics module has distributions, correlations and statistical tests | BSD 3-Clause | 2026-12-13 | Fix release v1.18.1; Python 3.12 or newer | https://github.com/scipy/scipy |
| 6 | statsmodels | Statistical models, tests and data exploration in Python, regressions included | BSD 3-Clause | 2026-12-13 | Fix release v0.15.0; Python 3.10 or newer | https://github.com/statsmodels/statsmodels |
| 7 | PyMC | Bayesian statistical models, fitted by sampling (MCMC) or variational inference | Apache 2.0 | 2026-12-12 | Intermediate. Fix release v6.5.0; Python 3.12 or newer | https://github.com/pymc-devs/pymc |
| 8 | Bambi | Bayesian mixed-effects models written as formulas, much as in R; built on PyMC | MIT | 2026-12-10 | Intermediate. Fix release 0.22.0; Python 3.12 or newer | https://github.com/bambinos/bambi |
| 9 | Stan | An engine for full Bayesian inference, called from R, Python and other languages | BSD 3-Clause (RStan and PyStan: GPL 3.0) | 2026-12-13 | Intermediate. Fix release v2.40.0 of Stan, and a fixed release of the interface you use | https://github.com/stan-dev/stan |
| 10 | ArviZ | Plots and diagnostics for checking and comparing Bayesian models | Apache 2.0 | 2026-12-01 | Intermediate. Fix release v1.3.0 (its README installs it as arviz[preview]); Python 3.12 or newer | https://github.com/arviz-devs/arviz |

## The mistake to avoid
Don't paste a result from a test an assistant picked. Ask which test it ran and what that test assumes, check both against your analysis plan, look at how missing values and dropped rows were handled, and re-run one number yourself.

## Also worth knowing
- Two more live, well-kept projects that did not fit the ten: CmdStanPy (BSD 3-Clause), a light Python interface to Stan; and chatlas (MIT), ellmer's Python sibling for building chat apps.
- For the same kind of job inside a Claude chat: Part 3 of the AI for Researchers series, Data Analysis with Claude for Scientists.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, CRAN or PyPI, licences from its LICENSE, DESCRIPTION or README, 2026-12-13.
```
