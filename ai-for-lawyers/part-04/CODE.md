# Full code: AI for Lawyers: Top 10 Open-Source Repos

The one file for this video, written from the projects' own READMEs and the GitHub API (checked 2026-12-12). It was written from the docs, not run for this video.

### 1. top-10-legal-repos.md
```
# Top 10 free, open-source repos for lawyers (checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as top-10-legal-repos.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

This is not legal advice. Check your firm's rules first, and put real client information only into a tool your firm has approved and secured. Every example in this series is invented.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest".
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder.
- Use invented documents only. No client files.
- Keep it reachable only from your own computer: nothing open to the internet.

## Licences in plain words
- MIT, BSD 2-Clause, Apache 2.0: you can use and change the code freely; keep the licence notice.
- GPL v3 and AGPL v3: you can use and change the code freely, but changes you share must stay open too. AGPL also counts offering the changed tool to others over a network as sharing.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-12) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | CourtListener (Free Law Project) | A free search of over 10 million court opinions, run by a nonprofit | AGPL v3 | 2026-12-12 | Use the website; no install needed. Check every citation and quote against the opinion itself | https://github.com/freelawproject/courtlistener |
| 2 | eyecite (Free Law Project) | Pulls every legal citation out of a block of text | BSD 2-Clause | 2026-12-01 | A code library: try it in a test folder on invented text | https://github.com/freelawproject/eyecite |
| 3 | RECAP (Free Law Project) | A browser add-on that copies the federal court filings you pay for into CourtListener's free archive, and shows you filings someone else already bought | GPL v3 | 2026-12-10 | Filings you buy with it are shared publicly: don't use it for anything that must stay private | https://github.com/freelawproject/recap-chrome |
| 4 | x-ray (Free Law Project) | Finds bad redactions in PDF documents: blacked-out text that isn't really hidden | BSD 2-Clause | 2026-11-20 | Try it in a test folder on an invented PDF | https://github.com/freelawproject/x-ray |
| 5 | docassemble | Guided interviews, one question per screen, that fill in a document | MIT | 2026-12-12 | Self-hosted (Intermediate). Pin a release tag; invented answers only | https://github.com/jhpyle/docassemble |
| 6 | Document Assembly Line (Suffolk LIT Lab) | A free add-on for docassemble with ready-made questions for court forms, to turn a paper court form into a guided, step-by-step web interview | MIT | 2026-12-11 | Self-hosted, inside docassemble (Intermediate). Pin release v4.10.0; invented answers only, and a person checks every filled-in form | https://github.com/SuffolkLITLab/docassemble-AssemblyLine |
| 7 | Paperless-ngx | Turns scanned paper into a searchable archive | GPL v3 | 2026-12-13 (UTC) | Self-hosted (Intermediate). The build prompt pins release 3.6.0, invented documents, this computer only | https://github.com/paperless-ngx/paperless-ngx |
| 8 | OpenContracts | A self-hosted platform to mark up documents and pull out the facts you need | MIT | 2026-12-11 | Self-hosted (Intermediate) and heavy for a first try. Pin release v3.1.1; invented agreements only | https://github.com/Open-Source-Legal/OpenContracts |
| 9 | Accord Project templates (template-archive) | Clause and agreement templates tied to data, so names, dates and amounts fill in from one place | Apache 2.0 | 2026-10-20 | A template library: try the templates on invented parties | https://github.com/accordproject/template-archive |
| 10 | Legal plugin for Claude (Anthropic, in knowledge-work-plugins) | An add-on for Claude that checks agreements against your team's own positions (its README calls them a playbook) | Apache 2.0 | 2026-12-11 | Its own README: "does not provide legal advice". Invented agreements only until your firm approves Claude for client data | https://github.com/anthropics/knowledge-work-plugins/tree/main/legal |

## Why every citation gets checked
Mata v. Avianca, Inc., No. 22-cv-1461 (PKC), a federal court in New York (S.D.N.Y.), opinion and order on sanctions, June 22, 2023: "A penalty of $5,000 is jointly and severally imposed on Respondents", over "non-existent judicial opinions with fake quotes and citations created by the artificial intelligence tool ChatGPT". https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_1.pdf

No statistics (stars, forks, downloads) on purpose. Last pushes and licences from the GitHub API, 2026-12-12.
```
