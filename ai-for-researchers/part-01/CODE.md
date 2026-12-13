# Full code: AI for Researchers: Find and Read Papers Faster (Literature Review Tools)

The two files for this video, written from the makers' own pages and READMEs (checked 2026-12-13). They were written from the docs, not run for this video.

### 1. literature-search-routine.md
```
# Literature search routine with AI tools (facts checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as literature-search-routine.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check your institution's rules first. Unpublished data, participants' personal data and anything under an ethics or data agreement go only into tools your institution has approved.

## The routine
1. Write your question in one sentence, with the years and study types you'll include and exclude.
2. Search tools built on paper databases, not a chatbot's memory: Semantic Scholar, Elicit, OpenAlex (links below).
3. Never take a reference from a chatbot without finding the paper itself. A hallucination is an answer that sounds right but is made up, and that includes references.
4. Use each paper's DOI (a permanent ID that opens the real paper at https://doi.org/) to open it.
5. Screen titles and abstracts against your criteria. Use summaries to sort, never to cite.
6. For papers you keep: check whether later studies support or contradict the claim (scite), and look for related papers you missed (ResearchRabbit, starting from a few seed papers).
7. Go through the abstract and the methods yourself before anything goes in your review (see paper-check-list.md).
8. Check your target journal's own policy on AI before you write. Springer Nature, for example, asks authors to make sure "references are real and have been checked".
9. Set alerts on key papers so new work finds you (Semantic Scholar, with a free account: Create Alert under a paper's abstract).

## The tools, in their makers' words (checked 2026-12-13; prices were these when checked, on 2026-12-13)
- Semantic Scholar (Ai2, the Allen Institute for AI): "Semantic Scholar is a free, AI-powered research tool for scientific literature, based at Ai2." Free website and public API. Alerts: "Paper Alerts : New citations for a specific paper". https://www.semanticscholar.org/about , https://www.semanticscholar.org/faq
- Elicit: "The AI Research Assistant". Basic was free: "Unlimited search across more than 138 million papers", "Unlimited summaries across as many papers as you want". Pro was $49 per user a month, "billed as $588 annually". Data: "For Enterprise customers: uploaded papers, prompts, and outputs are never used to train models" (the help article says nothing about other plans). https://elicit.com/pricing , https://support.elicit.com/en/articles/11423233
- scite (Research Solutions): Smart Citations, "showing whether studies support or contradict a claim". No free plan: a 7-day free trial; Basic was $12 a month and Pro $40 a month, billed yearly. https://scite.ai/pricing
- ResearchRabbit: Free was "$0, Forever!", search "across 320+ million articles", "Search from multiple Seeds", "Zotero and reference manager imports". RR+ was $10 a month on the yearly plan. https://www.researchrabbit.ai/pricing
- OpenAlex (OurResearch, a nonprofit): "OpenAlex is a free and open catalog of the world's scholarly research, built by a small nonprofit team." "All OpenAlex data is free." Casual use of the API needs no key; a free account gets an API key with $1 of usage a day. https://openalex.org , https://help.openalex.org/access/pricing/

## Open-source tools (checked 2026-12-13)
- PaperQA2 (FutureHouse, Apache-2.0): questions answered from your own PDFs with citations; needs an API key from a model provider. https://github.com/Future-House/paper-qa
- OpenAlex MCP server (official, OurResearch, MIT): in Claude, go to Customize, Connectors, then + Add, Add custom connector, and paste https://mcp.openalex.org/mcp ; the README says "No login needed." Anthropic: custom connectors are on every plan, and "Free users are limited to one custom connector." https://support.claude.com/en/articles/11175166 MCP is a standard way for assistants to connect to apps. https://github.com/ourresearch/openalex-mcp-server
- arxiv-mcp-server (community, one maintainer, not arXiv's own, Apache-2.0): arXiv preprints, BibTeX and topic watches. A preprint is a paper shared before peer review. https://github.com/blazickjp/arxiv-mcp-server
- GROBID (Apache-2.0): pulls the title, authors, abstract and references out of a paper's PDF into structured text; it runs as a server. https://github.com/grobidOrg/grobid
- Ai2 Scholar QA (the Allen Institute, Apache-2.0): literature questions answered in a free online demo at https://scholarqa.allen.ai/ ; hosting it yourself needs several API keys. https://github.com/allenai/ai2-scholarqa-lib
```

### 2. paper-check-list.md
```
# Check every paper before you cite it (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as paper-check-list.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

An AI summary helps you sort papers. It is never the thing you cite. Tick every box for every paper that goes in your review.

## The paper exists
- [ ] I opened the paper itself through its DOI (https://doi.org/ followed by the DOI) or the publisher's page, not a summary.
- [ ] The title, authors, year and journal match my reference list exactly.
- [ ] If an AI tool suggested it, I found it in a paper database myself (Semantic Scholar, OpenAlex or my library's search).

## It says what I cite it for
- [ ] I went through the abstract myself.
- [ ] I went through the methods: who or what was studied, how many, and how.
- [ ] The finding I cite is in the paper, in its own words, with the page or section noted.
- [ ] I noted the limitations the authors give.
- [ ] I checked whether later studies support or contradict it (for example with scite's Smart Citations).
- [ ] If it's a preprint (shared before peer review), I say so, and I checked for a published version.
- [ ] I checked for a retraction or correction notice on the publisher's page.

## My own data and rules
- [ ] Unpublished data and participants' personal data went only into tools my institution has approved.
- [ ] I checked my target journal's own AI policy, and noted its link and the date I checked it.

Journal policies to start from (check your own journal's):
- Springer Nature: https://www.springernature.com/gp/policies/editorial-policies/ai-manuscript-preparation
- Elsevier: https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals
- Taylor and Francis: https://taylorandfrancis.com/our-policies/ai-policy/
```
