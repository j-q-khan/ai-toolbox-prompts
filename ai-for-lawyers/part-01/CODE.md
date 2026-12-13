# Full code: AI for Lawyers: Legal Research and Drafting Without Fake Cases

The two files for this video, written from the courts' orders, the State Bar of California's guidance and Free Law Project's own pages (checked 2026-12-12). They were written from the docs, not run for this video.

### 1. citation-check-routine.md
```
# Citation check routine for AI-assisted research and drafts (facts checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as citation-check-routine.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

This is not legal advice. Check your firm's rules first, and put real client information only into a tool your firm has approved.

## The steps, for every citation, before anything is filed
1. List every citation in the draft, with the exact words it quotes.
2. Look each one up in the source: your research service, or CourtListener (https://www.courtlistener.com), a free archive from Free Law Project, a nonprofit.
3. For many citations at once, CourtListener's Citation Lookup API marks each as found (200), not found (404) or ambiguous (300). Free Law Project: "This can be useful as a guardrail to help prevent hallucinated citations." It does not check statutes, law journals, id. or supra, and it needs an API token. https://wiki.free.law/c/courtlistener/help/api/rest/v4/citation-lookup
4. Found only means the case exists. Open the case itself and find the quoted words in it. Check the pin cite and that the case says what the draft says it says.
5. Check statutes, rules and articles by hand in an official source.
6. Remove anything you can't find. Never file a citation you haven't checked yourself.
7. Note who checked what, and when.

## Why: two court orders
- Mata v. Avianca, Inc., No. 22-cv-1461 (PKC), a federal court in New York (S.D.N.Y.), opinion and order on sanctions, June 22, 2023, Judge Castel: sanctions for "non-existent judicial opinions with fake quotes and citations created by the artificial intelligence tool ChatGPT", after the lawyers "continued to stand by the fake opinions after judicial orders called their existence into question." "A penalty of $5,000 is jointly and severally imposed on Respondents". The court also wrote: "Technological advances are commonplace and there is nothing inherently improper about using a reliable artificial intelligence tool for assistance. But existing rules impose a gatekeeping role on attorneys to ensure the accuracy of their filings." https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_1.pdf
- Noland v. Land of the Free, L.P., No. B331918, California Court of Appeal, Second Appellate District, filed September 12, 2025: "appellant's opening brief contains 23 case quotations, 21 of which are fabrications." $10,000 in sanctions. "no brief, pleading, motion, or any other paper filed in any court should contain any citations--whether provided by generative AI or any other source--that the attorney responsible for submitting the pleading has not personally read and verified." https://www4.courts.ca.gov/opinions/archive/B331918.PDF

## What the State Bar of California says (Practical Guidance, approved May 14, 2026)
- "The attorney's duty of candor to the tribunal cannot be delegated to AI."
- "an attorney must review all outputs produced using AI tools for accuracy, including, but not limited to analysis and citations to authority before submission to the court"
- "an attorney must not input any confidential information of the client into a generative AI solution that may present material risks to confidentiality or security, absent informed client consent"
- "Reasonable efforts require more than reliance on generalized marketing assurances."
https://www.calbar.ca.gov/Portals/0/documents/ethics/Generative-AI-Practical-Guidance.pdf

## Free tools for the check (checked 2026-12-12)
- eyecite (Free Law Project, BSD 2-Clause): "an open source tool for extracting legal citations from text." https://github.com/freelawproject/eyecite
- CourtListener and its API (Free Law Project, AGPL 3.0): https://github.com/freelawproject/courtlistener
- CourtListener MCP server (Free Law Project, BSD 2-Clause), new: its README says "Documentation is coming soon." https://github.com/freelawproject/courtlistener-mcp
- CiteWarden (community, one author, MIT, no release yet): "catches AI-hallucinated case citations before you file". https://github.com/umar418/citewarden
- us-eli-mcp (community, Apache 2.0): "MCP server for US law with verifiable citations", including statutes and regulations. https://github.com/matematicsolutions/us-eli-mcp
- CourtListener alerts can watch a citation for new mentions: https://free.law/projects/courtlistener
```

### 2. legal-drafting-prompts.md
```
# Legal research and drafting prompts, with invented facts (facts checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as legal-drafting-prompts.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

The facts are invented. The bakery and the supplier don't exist. Put real client information only into a tool your firm has approved, and check your firm's rules first. None of this is legal advice: every output is a draft a qualified lawyer checks, and every citation is checked in the source before anything is filed (see citation-check-routine.md).

## What the makers say about your data (checked 2026-12-12)
- OpenAI, business plans: "We don't train our models on your organization's data by default." https://openai.com/business-data/
- Anthropic, commercial products: "By default, we will not use your inputs or outputs from our commercial products ... to train our models." https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training
- Thomson Reuters, CoCounsel Legal: "Data remains secure and private, and we never use it to train underlying models." https://legal.thomsonreuters.com/en/products/cocounsel-legal
- LexisNexis, Protégé: "We never use customer data to train AI models and maintain robust data retention and deletion policies." https://www.lexisnexis.com/en-us/products/protege.page
Prices: CoCounsel Legal and Protégé showed no price when checked on 2026-12-12 (price on request).

## 1. A research question (no client details)
What are the elements of a claim for late delivery under a sale-of-goods contract in [your state]? List every case you rely on with its full citation and the exact sentence you quote from it, so I can check each one in the source.

## 2. A first draft (invented facts only)
Draft a firm, polite demand letter from an invented bakery to an invented supplier whose flour arrived nine days late twice in one month. Cite a case only if you're sure it exists; for each, give the full citation and the exact quoted words. Mark the letter "Draft for a qualified lawyer to check".

## 3. The self-check
List every citation in the draft above, one per line, with the quoted words. Say which you're unsure of. I will check every one in the source before using it.

## Before anything is filed
- [ ] Every citation looked up in the source, and every quote found in the case.
- [ ] Statutes and articles checked by hand.
- [ ] Real client information went only into a tool the firm has approved.
- [ ] A qualified lawyer reviewed and signed it. This is not legal advice.
```
