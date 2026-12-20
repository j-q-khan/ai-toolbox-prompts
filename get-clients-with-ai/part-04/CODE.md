# Full code: How to Find Leads with AI: Build a List of Businesses to Contact



### prospect-checklist.md
```
# A list of businesses to contact: checklist (2026-12-19)

From "How to Find Leads with AI: Build a List of Businesses to Contact" (How to Make Money with AI, Get Clients, Part 4).
Practise on a made-up business first (Test Bakery, test@example.com). Nothing here is a promise of clients or income.

## 1. Pick one service and one area
- [ ] One kind of business you understand (for example bakeries)
- [ ] One town or neighbourhood, not a whole city or country

## 2. Pull public business listings
- [ ] overpass turbo (https://overpass-turbo.eu): ask Claude for the query and an explanation of each line
- [ ] Credit "© OpenStreetMap contributors"; the data is under the Open Database License (ODbL); a list you share keeps that licence
- [ ] Public Overpass servers: small queries, one town at a time
- [ ] Overture places (optional): one small area; drop low-confidence entries; keep each provider's credit line and licence
- [ ] No website tag on the map? Check: it may still have a website

## 3. Check each website and sort
- [ ] Lighthouse in Chrome: developer tools, Lighthouse tab, Generate report
- [ ] One site at a time, at a normal pace
- [ ] Turn each report into three plain-English fixes you could offer
- [ ] A clear problem you can fix goes first; a great website goes last

## 4. Keep the list
- [ ] Tracker columns: Business, Where you found it, What you noticed, Status, Next step (Grist or any spreadsheet)
- [ ] Business details they published themselves only
- [ ] Said no? Delete it
- [ ] Optional: load the list as points in QGIS to plan a route

## Never
- [ ] No scraping LinkedIn, Instagram, Facebook or any site whose terms ban it
- [ ] No private people's details, no bought lists of people's emails
- [ ] No message sent to the whole list at once; a person writes and sends each one
- [ ] A platform or client bans automation? Follow their rule

## Five open-source tools (checked 2026-12-19)
| Tool | What it does here | Licence, in plain words | Safety |
|---|---|---|---|
| overpass turbo https://github.com/tyrasd/overpass-turbo | asks OpenStreetMap for public business listings in one area | MIT: allows client work (the map data itself is ODbL: credit OpenStreetMap; shared lists keep the licence) | small queries; public servers have daily limits |
| Overture Maps tool https://github.com/OvertureMaps/overturemaps-py | downloads open places data (names, categories, addresses) for a small area | tool MIT; places data per provider, most often CDLA Permissive 2.0 (use and share; include the licence text when you pass data on) | business-level data only; add no personal phone numbers or emails |
| Grist https://github.com/gristlabs/grist-core | the tracker: one line per business | Apache-2.0: allows client work | test folder first; public business details only; delete a no |
| QGIS https://github.com/qgis/QGIS | puts the list on a map to plan a route or pick an area | GPL-2.0 or later: allows client work | a desktop app: the data stays on your computer |
| Lighthouse https://github.com/GoogleChrome/lighthouse | checks a business's public website for speed, accessibility, good practice and search basics | Apache-2.0: allows client work | public pages only, one at a time, at a normal pace |

Install any of them in a test folder, with made-up data, using the install request in the description.
Rules on data and on contacting businesses differ by country. This isn't legal advice.
```
