# Full code: AI for Market Research: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, LICENSE files, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-market-research-ai-tools.md
```
# Top 10 free, open-source AI tools for market research (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-market-research-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool or an AI report gives you is a starting point. Real respondents' answers and customer data go only into tools your institution or employer has approved.

## Collect data fairly
- Scraping: follow each site's terms and robots rules, and only collect public pages whose terms allow it.
- Follow privacy law wherever your respondents or customers are (for example GDPR in the EU and UK).
- Use invented data, public example data, or data from respondents who consented to this use. Nothing else.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder.
- Use invented or public example data only (the example data in a project's own docs). No real respondents' answers until your institution approves the tool.
- GPT Researcher needs keys for a paid model service and a search service, and ScrapeGraphAI needs a model too (a paid service, or a local model through Ollama): a paid service gets the text you send, so invented data only there.

## Paid cloud versions
Firecrawl, Crawl4AI, ScrapeGraphAI and Formbricks are also sold as hosted cloud services. The cloud versions are paid products with their own terms. The free part is the open-source code you run yourself.

## Licences in plain words
- Apache 2.0 or MIT (seven of the ten): you can use and change the code freely; keep the licence notice.
- LimeSurvey (GPL 2.0 or later), Formbricks' core (AGPL 3.0) and Firecrawl (AGPL 3.0): you can use and change them, but changes you share stay open. AGPL also counts running a changed version as a service for other people as sharing it.
- Formbricks: the folder apps/web/modules/ee is under its own enterprise licence, not AGPL. Check which features you use.

## Model weights
- None of the ten ships trained weights under restricted terms (repos list and READMEs, checked 2026-12-13).
- BERTopic downloads an embedding model on its first run. Check that model's own licence before paid work.
- The chatbot model behind GPT Researcher or ScrapeGraphAI is a paid service with its own terms.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | GPT Researcher | A research agent: plans its own searches and writes a report with its sources cited, from the web or your own documents | Apache 2.0 | 2026-11-28 | Fix release v3.8.0; needs keys for a paid model and a search service; it can be limited to web addresses you list | https://github.com/assafelovic/gpt-researcher |
| 2 | BERTopic | Topic modelling: groups thousands of open-ended answers or reviews into themes | MIT | 2026-08-27 | Fix release v0.17.4, not the v1.0.0b1 pre-release; start with the Quick Start on its public example data | https://github.com/MaartenGr/BERTopic |
| 3 | LimeSurvey | A survey platform you host on your own server | GPL 2.0 or later | 2026-12-11 | No release marked latest on GitHub: fix one tag (the newest was 7.13.1+261203, 2026-12-08); shared changes stay open | https://github.com/LimeSurvey/LimeSurvey |
| 4 | Formbricks | A survey platform with an open-source core | AGPL 3.0 core; enterprise folder under its own licence | 2026-12-11 | Fix release 6.2.10; self-host it, the cloud is a paid service | https://github.com/formbricks/formbricks |
| 5 | Crawl4AI | A web crawler that turns pages into clean text for AI models | Apache 2.0 | 2026-11-23 | Fix release v0.9.6; run the open crawler yourself, the cloud is a paid service | https://github.com/unclecode/crawl4ai |
| 6 | ScrapeGraphAI | Scraping where a model pulls out the details you describe | MIT | 2026-10-06 | Fix release v2.3.1; needs a model, a paid service or a local one through Ollama; the cloud is a paid service | https://github.com/ScrapeGraphAI/Scrapegraph-ai |
| 7 | Firecrawl | Web pages into clean data, as one program on your own machine | AGPL 3.0 | 2026-12-13 | Fix release v2.11.0, the one GitHub marks latest (newer tags exist); by default a page that will not load on your machine is fetched by Firecrawl Cloud instead, so set FIRECRAWL_CLOUD=off to keep everything local; the cloud is a paid service | https://github.com/firecrawl/firecrawl |
| 8 | PyMC-Marketing (supported by PyMC Labs) | Marketing mix modelling, customer lifetime value and customer choice models | Apache 2.0 | 2026-12-13 | Intermediate. Fix release 1.5.0; try it on its own example data | https://github.com/pymc-labs/pymc-marketing |
| 9 | Meridian (Google) | Marketing mix modelling: measures the impact of marketing campaigns | Apache 2.0 | 2026-12-11 | Intermediate. No release marked latest: fix release v2.2.2 from its releases page; its Getting Started Colab runs on Google's machines, so public or invented data only there | https://github.com/google/meridian |
| 10 | CausalML (Uber) | Uplift modelling and causal inference: who changed because of a campaign | Apache 2.0 | 2026-12-13 | Intermediate. Fix release v0.18.0; try it on its own benchmark datasets | https://github.com/uber/causalml |

## The mistake to avoid
Don't paste a research report into your slides as findings. Every claim in it rests on a web page, and the tool may have found the wrong one or read it wrongly. Open each cited source before you trust it, or limit the report to sources you already trust.

## Also worth knowing
- Two more live, well-kept projects that did not fit the ten: Scrapy (BSD 3-Clause), the classic web scraping framework, with no AI inside, and the SurveyJS Form Library (MIT) for JSON-based forms and surveys (SurveyJS Creator, the drag-and-drop builder, is a paid product).

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its LICENSE or README, 2026-12-13.
```
