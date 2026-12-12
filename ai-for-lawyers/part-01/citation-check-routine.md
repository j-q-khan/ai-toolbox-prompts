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
