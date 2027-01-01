# Full code: AI SEO for Beginners: How to Get Your Website Found, Step by Step

Two files from this video: the checklist to work through with your own page open, and the prompts.

### page-checklist.md
```
ONE PAGE, START TO FINISH
Checked against Google's own help pages on January 1, 2027. Nothing here promises a place in Google.

[ ] 1. In Google, type  site:yourwebsite.com word
       Swap in your address and a word your customers use. No space after the colon.
       Page that came up: ______________________
       Nothing came up? This search can miss pages. Go to step 3.
[ ] 2. Add your site to Search Console today: search.google.com/search-console
       Collecting starts when you add it. Look up "Search Console" in your website builder's help.
[ ] 3. Paste the page's full address into the bar at the top.
       "URL is on Google": it can show. That isn't a promise.
       "URL is not on Google": open Page indexing for the reason.
[ ] 4. After a few days, open Performance. Switch on Average CTR (your click rate) and Average position.
       My site's average CTR: ____   My site's average position: ____
[ ] 5. Find a search with a better CTR than my average and a bigger position number.
       Skip any search seen only a handful of times.
       My search: ______________________
[ ] 6. Click that search, then the Pages tab. That's the page to work on.
       No numbers yet? Use the page for the job customers ask about most.
[ ] 7. Write down the facts only I have:
       Price ____   Time ____   What's included ____   What I don't do ____
[ ] 8. Paste the page, the search and the facts into Claude with prompt 1.
[ ] 9. Check every fact myself, the title too. Then put it on the page.
[ ] 10. Paste the address into Search Console again. Choose Request indexing, once.
[ ] 11. Right-click the Performance chart, choose Add annotation, type what I changed.
       Anyone with access to the property can see it, so leave out private details.
[ ] 12. Look again in a few weeks. Date to check: ____________
```

### prompts.md
```
1. THE REWRITE
Rewrite my title and first paragraph for someone typing this search: [the search].
Use only the facts I gave you. Where one is missing, write ASK ME.
My page: [paste it]
My facts: [price, time, what's included, what you don't do]

2. WHAT'S STILL MISSING
Here is my page and the search I want it to answer.
List what a customer would still need to ask me after the first paragraph.
Don't guess search numbers.

3. WITH THE marketingskills AUDIT SKILL
Get seo-audit-claude-web.zip from github.com/coreyhaines31/marketingskills/releases/latest (not "Source code").
In Claude: Plugins, Add, Upload plugin. Older menu: Customize, Skills, +, Create skill, Upload a skill.
Code execution and file creation has to be on, under Settings, Capabilities.
The newer Settings layout calls it Create and edit files.
Then ask:
Why isn't this page showing up? My page: [address]. Search Console says: [paste what it says].
Start with whether Google can find it. Give me three fixes, easiest first.
```
