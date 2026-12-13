# Full code: AI for Psychology: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, licence and DESCRIPTION files, docs, release pages, CRAN pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-psychology-ai-tools.md
```
# Top 10 free, open-source AI tools for psychology research (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-psychology-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. When a language model labels open-ended answers, code a sample of them by hand, compare, and say in any write-up which model and which version made the labels. Participants' data, unpublished results and anything under an ethics approval or data agreement go only into tools your institution allows.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page, CRAN, PyPI or npm), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own R library or Python environment.
- Use the project's own examples or invented answers and invented participants. No participants' data until your institution approves the tool and your ethics approval covers it.
- Language models: mall can use a model on your own computer (through Ollama), which its docs say keeps the data from leaving your network, or an online provider, which receives every answer you send. The text package downloads its language models from Hugging Face, and each model has its own licence: check it before paid work.
- OpenSesame's assistant, SigmundAI, is a separate hosted online service with its own sign-in and terms. Keep participants' data out of it unless your institution approves it.

## Licences in plain words
- MIT (jsPsych, mall): you can use and change the code freely; keep the licence notice.
- GPL (text, PsychoPy, OpenSesame, lavaan, lme4, brms) and AGPL (the JASP and jamovi desktop apps; parts of both are GPL): you can use and change the code freely, but if you share a changed version, you must share its source under the same licence. The AGPL also covers changed versions you run for others over a network.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | text | An R package that analyses language with language models from Hugging Face, turning text into numbers (word embeddings) you can analyse | GPL-3 | 2026-12-11 | Fix CRAN version 1.9; each downloaded model has its own licence | https://github.com/oscarkjell/text |
| 2 | mall | Runs a language model over a column of text, row by row, in R or Python: sentiment, summaries, classification, extraction, translation | MIT | 2026-05-21 | Fix release 0.2.0 (CRAN and PyPI); a model on your own computer keeps the answers there; responses are cached as JSON files in _mall_cache | https://github.com/mlverse/mall |
| 3 | PsychoPy | Experiments in behavioural science, in Python code or the graphical Builder (this repository is the library; the apps are PsychoPy Studio and PsychoPy App) | GPL-3.0 | 2026-12-10 | Fix release 2026.2.5 (PyPI); needs Python 3.10 to 3.12 | https://github.com/psychopy/psychopy |
| 4 | jsPsych | Behavioural experiments that run in a web browser, built from plugins in plain JavaScript; webcam eye tracking through its WebGazer extension | MIT | 2026-12-11 | Fix release 8.5.0 (npm), and pin each plugin's version; the WebGazer file it loads for eye tracking has its own licence, GPLv3 (LGPLv3 for companies valued under 1 million dollars) | https://github.com/jspsych/jsPsych |
| 5 | OpenSesame | A graphical, point-and-click experiment builder that works with eye trackers, button boxes and EEG equipment | GPL-3.0 | 2026-12-01 | Fix release 4.1.24; its assistant, SigmundAI, is a separate online service | https://github.com/open-cogsci/OpenSesame |
| 6 | JASP | Statistical analyses without programming, Bayesian and Frequentist, familiar to SPSS users | AGPL-3.0 (desktop), GPL-2.0 or later (engine) | 2026-12-12 | Fix release v0.99.0 | https://github.com/jasp-stats/jasp-desktop |
| 7 | jamovi | A free statistics package with a spreadsheet editor that can show the R syntax for each analysis | AGPL-3.0, some parts GPL-2.0 or later | 2026-12-05 | Fix release v2.7.30 | https://github.com/jamovi/jamovi |
| 8 | lavaan | Latent variable models in R: path analysis, confirmatory factor analysis, structural equation models, growth curve models | GPL-2.0 or later | 2026-12-13 | Intermediate. Fix CRAN version 0.7-4 (no GitHub releases) | https://github.com/yrosseel/lavaan |
| 9 | lme4 | Mixed-effects models in R, with nested and crossed random effects | GPL-2.0 or later | 2026-12-13 | Intermediate. Fix CRAN version 2.1-0 (the GitHub release marked latest is a commit tag) | https://github.com/lme4/lme4 |
| 10 | brms | Bayesian multilevel models in R, fitted with Stan, with formulas much like lme4's | GPL-2 | 2026-12-10 | Intermediate. Fix CRAN version 2.24.1 (newer than GitHub's v2.24.0); needs a C++ compiler for Stan | https://github.com/paul-buerkner/brms |

## The mistake to avoid
Don't report a language model's labels as findings without checking them. Code a sample of the answers by hand, compare your codes with the model's, and only then decide whether to trust the rest. Fix the model and its version, and keep the responses (mall keeps them in its cache folder) so anyone can check them later.

## Also worth knowing
- mall's docs: "By default mall caches the requests and corresponding results from a given LLM run. Each response is saved as individual JSON files." You can also set a seed and a temperature for a local model, so a re-run is more repeatable.
- jamovi can show the R syntax behind each analysis, so a point-and-click result can be re-run in R by hand.
- Two more live projects that did not make the ten: Pingouin (GPL-3.0), "an open-source statistical package written in Python 3", with ANOVAs, post-hoc tests and Bayes factors, and afex (GPL-2.0 or later), "Analysis of Factorial EXperiments" in R.

No statistics (stars, forks, downloads) and no accuracy numbers on purpose. Last pushes from each repo's commit feed, releases from its releases page, CRAN, PyPI or npm, licences from its licence or DESCRIPTION file or README, 2026-12-13.
```
