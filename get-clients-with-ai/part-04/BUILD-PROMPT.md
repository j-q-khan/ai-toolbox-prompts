# Claude build prompt: a list of public businesses to contact, and what to check first

Use this in the Claude app or Claude Code. It writes one file (in the Claude app, a block you copy). It signs in to nothing, contacts no one, sends nothing, installs nothing and scrapes nothing.

Goal: plan a short list of public businesses to contact for one service in one area, and say what to check on each one's website.
Steps, in order:
1. Ask me three questions, one at a time, and wait for each answer: "What do you sell?", "Which town or area do you work in?", "What kind of business do you understand best?" If I've already pasted those details, use them instead.
2. Suggest one kind of business to start with (for example bakeries) and say in one line why it fits what I sell.
3. Write an Overpass query I can paste into overpass-turbo.eu for that kind of business in my town only, with a line-by-line explanation in plain words. Keep it to one town. Remind me to credit "© OpenStreetMap contributors" and that the data is under the Open Database License (ODbL).
4. List what to check on each business's own website, in this order: does it have one, does it work on a phone, is it slow (Lighthouse in Chrome's developer tools), is contact information easy to find. Turn each problem into one plain-English fix I could offer.
5. Give me a tracker layout with these columns: Business, Where I found it (map listing or its website), What I noticed, Status (New, Contacted, Said no, Talking), Next step. Add one example line for Test Bakery, a made-up shop, with test@example.com.
6. Give me the rule to sort it: a business with a clear problem I can fix goes first; a business with a great website goes last; a business that said no is deleted.
7. Rules for the list: businesses only, details they published themselves; no private people's names, personal phone numbers or personal emails; nothing copied from LinkedIn, Instagram, Facebook or any site whose terms ban scraping; no bought lists; I write and send every message myself, one at a time.
8. If you can save files (Claude Code), save it all as my-prospect-list-plan.md. Ask me which folder first, and ask before writing over a file that already exists. If you can't save files, show it as one block I can copy.
9. Put today's date at the top, and add one line saying rules on data and contacting businesses differ by country and this isn't legal advice.
Safety: read and write only that file; don't sign in to anything, don't search for, scrape or contact any real person or business, don't send anything, and don't run any other command.
Output: my-prospect-list-plan.md (or one block to copy), then a two-line summary.
