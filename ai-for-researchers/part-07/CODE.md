# Full code: AI for Economics: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-economics-ai-tools.md
```
# Top 10 free, open-source AI tools for economics research (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-economics-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI assistant or model gives you is a starting point. Unpublished or confidential data goes only into tools your institution has approved. Nothing here is financial advice.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder.
- Use public data (FRED, Census or statistics-office series, for example) or invented data only. Nothing confidential until your institution approves the tool.
- The FRED and Census servers each need your own key. Put it in the server's settings, never in a chat, a shared file or a screenshot.

## Licences in plain words
- MIT, BSD 2- or 3-Clause, NCSA, Apache 2.0: you can use and change the code freely; keep the licence notice.
- CC0 (the Census Bureau server): public domain, no conditions.
- AGPL 3.0 (the community FRED server): you can use and change it, but if you share your changed version, or offer it to others over a network, your changes must stay open under the same licence.

## Model weights
- None of the ten ships trained model weights under separate terms. EconML and DoubleML train models on the data you give them; check the licence of any dataset you use.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | PyFixest | Fast fixed-effects regressions in Python, with syntax much like fixest in R. Ships an Agent Skill, a file that tells a coding assistant how to write PyFixest code correctly | MIT | 2026-12-12 | Start with "A first Regression with PyFixest" (made-up twins data); pin release 0.70.1; needs Python 3.11 or newer | https://github.com/py-econometrics/pyfixest |
| 2 | linearmodels | Panel regressions, instrumental-variable and system estimators for Python, extending statsmodels | NCSA | 2026-12-11 | Pin release 7.1 | https://github.com/bashtage/linearmodels |
| 3 | QuantEcon.py | A Python code library for economics: solving economic models, with the QuantEcon lectures showing it at work | MIT | 2026-11-17 | Pin release 0.13.1; the lectures are at https://quantecon.org/lectures/ | https://github.com/QuantEcon/QuantEcon.py |
| 4 | fred-mcp-server (community, one developer, not affiliated with the Federal Reserve) | A server that lets an AI assistant search FRED, the Federal Reserve Bank of St. Louis's economic database, through MCP (a standard way for assistants to connect to apps) | AGPL 3.0 | 2026-08-22 | Pin release v1.2.0; needs your own FRED key, kept in the server's settings | https://github.com/stefanoamorelli/fred-mcp-server |
| 5 | U.S. Census Bureau Data API MCP (the Census Bureau's own) | A server that brings official Census Bureau statistics to an AI assistant, through MCP | CC0 | 2026-03-06 | Beta: pin release v0.1.2-beta; needs Docker, Node 18 or newer and your own Census key | https://github.com/uscensusbureau/us-census-bureau-data-api-mcp |
| 6 | sdmx (sdmx1 on PyPI) | Pulls data published in SDMX, the standard central banks and statistics offices use (World Bank, IMF, Eurostat, OECD, UN), into Python | Apache 2.0 | 2026-10-18 | Pin release 2.28.0; install it as sdmx1 | https://github.com/khaeru/sdmx |
| 7 | pandas-datareader | Pulls macroeconomic and factor data (FRED, Fama/French, World Bank, OECD, Eurostat) into pandas tables | BSD 3-Clause | 2026-07-21 | Pin release 0.11.1; market-factor data is not financial advice | https://github.com/pydata/pandas-datareader |
| 8 | DoWhy (PyWhy) | Causal inference (working out what caused what), with refutation tests that check your causal assumptions | MIT | 2026-12-07 | Intermediate. Pin release 0.14 | https://github.com/py-why/dowhy |
| 9 | EconML (PyWhy; built at Microsoft Research) | Uses machine learning to estimate how an effect varies between groups (heterogeneous treatment effects) | MIT | 2026-11-20 | Intermediate. Pin release 0.17.1 | https://github.com/py-why/EconML |
| 10 | DoubleML | Double machine learning: machine learning handles many control variables while the effect you care about keeps valid standard errors. Has an R twin | BSD 3-Clause | 2026-12-09 | Intermediate. Pin release 0.11.5 | https://github.com/DoubleML/doubleml-for-py |

## The mistake to avoid
Don't take a regression coefficient as a policy's effect without testing the causal assumptions behind it. DoWhy's README says: "A key feature of DoWhy is its refutation and falsification API that can test causal assumptions for any estimation method".

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its LICENSE or README, 2026-12-13.
```
