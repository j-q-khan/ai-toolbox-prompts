# Full code: AI for Social Science: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, licence files, R DESCRIPTION files, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-social-science-ai-tools.md
```
# Top 10 free, open-source AI tools for social science (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-social-science-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A model's codes, topics or keywords are something to check, not a finding: code a sample by hand and compare before you trust the rest. Participants' personal data, interviews, unpublished data and anything under an ethics or data agreement go only into tools your ethics approval and your institution allow.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page or CRAN), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python or R environment.
- Use the project's own examples, public data or invented data. No participants' data until your institution approves the tool.
- QualCoder's optional AI features and spacy-llm can send your text to an outside AI service (QualCoder's README names OpenAI and the Helmholtz Society's Blablador; spacy-llm lists OpenAI, Cohere, Anthropic, Google and Microsoft Azure, or open models you run yourself). Check where the text goes before you switch them on.

## Licences in plain words
- BSD 3-Clause (Taguette, OpenRefine), MIT (spacy-llm, stm, tidytext, KeyBERT) and Apache 2.0 (Label Studio): you can use and change the code freely; keep the licence notice.
- LGPL-3.0 (QualCoder): you can use and change it; if you share a changed version of QualCoder itself, those changes must be shared under the same licence.
- GPL-3 (quanteda) and CDDL 1.0 plus GPL-3 (Gephi): you can use and change them, but if you share a changed version, your changes must stay open under the same terms.

## Models these tools download or call
- KeyBERT: its README advises the all-MiniLM-L6-v2 model for English, which is Apache 2.0 on Hugging Face and runs on your own computer. Its KeyLLM option calls a large language model instead.
- QualCoder: on first AI use it downloads the multilingual-e5-large model (MIT on Hugging Face) to work on your documents locally; the chat model it calls is an outside service you choose, with its own terms and costs.
- spacy-llm: each hosted model service has its own terms; open models from Hugging Face each carry their own licence.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | QualCoder | Code interviews, documents, images and audio; optional AI to explore your coded data | LGPL-3.0 | 2026-12-13 | Fix release 4.0; leave the AI features off for participants' data until approved | https://github.com/ccbogel/QualCoder |
| 2 | Taguette | Highlight passages and tag them with your own codes; no AI | BSD 3-Clause | 2026-09-28 | GitHub marks the old v0.5 as latest; the newest tag is v1.5.2: install from taguette.org | https://github.com/remram44/taguette |
| 3 | OpenRefine | Clean up, transform and reconcile messy data in your browser, on your own computer | BSD 3-Clause | 2026-12-10 | Fix release 3.10.1 | https://github.com/OpenRefine/OpenRefine |
| 4 | quanteda | An R package for managing and analysing text (quantitative analysis of textual data) | GPL-3 | 2026-12-02 | CRAN 4.5.1 (GitHub release v4.5.0) | https://github.com/quanteda/quanteda |
| 5 | tidytext | Text mining in R with tidy data tools such as dplyr and ggplot2 | MIT | 2026-11-30 | Fix release v0.4.3 | https://github.com/juliasilge/tidytext |
| 6 | stm | The Structural Topic Model: topics, and how they change with things like party or year | MIT | 2026-11-12 | CRAN 1.3.10; practise on its built-in poliblog5k sample | https://github.com/bstewart/stm |
| 7 | Gephi | Desktop app to draw and explore networks | CDDL 1.0 and GPL-3 | 2026-12-06 | Fix release v0.11.4; example datasets on its wiki | https://github.com/gephi/gephi |
| 8 | spacy-llm (Explosion) | Large language models inside spaCy, Python's text toolkit, to tag or classify text with no training data | MIT | 2026-10-23 | Intermediate. Fix release v0.7.4; check where your text goes | https://github.com/explosion/spacy-llm |
| 9 | KeyBERT | Pulls out keywords and key phrases closest in meaning to a document | MIT | 2026-11-25 | Intermediate. Fix release v0.9.0 | https://github.com/MaartenGr/KeyBERT |
| 10 | Label Studio (HumanSignal) | People label text, images and audio, and can accept or fix a model's guesses | Apache 2.0 | 2026-12-12 | Intermediate. Fix Docker image heartexlabs/label-studio:1.23.2 | https://github.com/HumanSignal/label-studio |

## The mistake to avoid
Don't report a model's codes, topics or keywords as findings. Code a sample by hand (Taguette or Label Studio work well for this), compare it with the model's codes, and only then decide how far to trust the rest.

## Also worth knowing
- stm ships a random sample of 5,000 political blog posts (poliblog5k), so you can practise topic models before touching your own data.
- Two more live projects that did not make the ten: doccano (MIT), "an open-source text annotation tool for humans", and Orange Data Mining (GPL-3.0), "a data mining and visualization toolbox for novice and expert alike", with a text-mining add-on.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page or CRAN, licences from its licence file, README or DESCRIPTION file, 2026-12-13.
```
