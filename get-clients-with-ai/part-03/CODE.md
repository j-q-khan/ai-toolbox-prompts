# Full code: Portfolio Website with Claude Code: Show Work That Sells



### portfolio-checklist.md
```
# A portfolio that sells: checklist (2026-12-19)

From "Portfolio Website with Claude Code: Show Work That Sells" (How to Make Money with AI, Get Clients, Part 3).
Practise on a made-up business first (Test Bakery, test@example.com). Nothing here is a promise of clients or income.

## 1. Pick three pieces of work
- [ ] All three look like the job you want to be hired for
- [ ] Real work where you have it; otherwise samples for a made-up business
- [ ] Every sample is labelled "Sample" and never called a client job

## 2. Write each one as a case study
- [ ] The problem
- [ ] What you did
- [ ] What changed (in plain words if there's no real number)
- [ ] No invented numbers, customer quotes, testimonials or reviews (US FTC rule, in effect Oct 21, 2024)

## 3. Build it from a template with Claude Code
- [ ] Claude Code (Claude Pro, was $20 a month billed monthly, checked 2026-12-19); the free Claude plan still writes the case studies
- [ ] DevPortfolio in a test folder; your work goes into its settings file (src/config.ts)
- [ ] Replace or delete every example line: the template's example work history has made-up figures
- [ ] No work history yet? Delete the experience block, and the template hides that section
- [ ] No home location, no personal phone number
- [ ] Shrink every image before it goes in (Squoosh)
- [ ] Preview it in your browser, then build it into one folder
- [ ] Upload the folder with Cloudflare Pages' drag and drop (Free plan); open the link on your phone

## Five open-source tools (checked 2026-12-19)
| Tool | What it does here | Licence, in plain words | Safety |
|---|---|---|---|
| DevPortfolio https://github.com/RyanFitzgerald/devportfolio | a ready one-page portfolio, filled from one settings file | MIT: allows client work | replace the example lines; keep personal details off |
| Squoosh https://github.com/GoogleChromeLabs/squoosh | shrinks images in your browser (https://squoosh.app) | Apache-2.0: allows client work | images stay on your computer; the web app counts visits with Google Analytics |
| Astro https://github.com/withastro/astro | a page for each case study, written as Markdown | MIT: allows client work | finished pages are plain files; some themes on its themes page are paid |
| Hugo https://github.com/gohugoio/hugo | one program you download, with portfolio themes (https://themes.gohugo.io/tags/portfolio/) | Apache-2.0: allows client work | each theme has its own licence: check it |
| Umami https://github.com/umami-software/umami | which pages visitors open, with no cookies (its README) | MIT: allows client work | change the default admin password at first sign-in; test folder first |

Install any of them in a test folder, with made-up data, using the install request in the description.
Rules on testimonials, privacy and visitor tracking differ by country. This isn't legal advice.
```
