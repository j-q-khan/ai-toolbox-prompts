# 10 open-source repos for a small website
# From each repo's own page, checked January 1, 2027. Nothing was installed or run. Open the page again on the day.
# "Last change" is the newest commit on the main branch. License notes are general information, not legal advice.
# All ten are MIT: business use is allowed. Keep the license notice if you pass the code on.
# Use these on your own website only. None of them can promise a place in Google or a mention in an AI answer.
# Swap https://yoursite.com for your own address in every line.
# New to this? How to Install GitHub Repos in Claude: https://youtu.be/pjmjhnMOQOk

## Start here: 1 to 4, no typed commands

1. avoid-ai-writing  https://github.com/conorbronsdon/avoid-ai-writing
   Job: marks stock phrases in your writing and suggests what to do about each one.
   For: anyone with an old page they never look at.
   First action: open https://chainofthought.show/ai-writing/, choose Check my own draft, paste in your oldest page,
     press Copy draft and notes, and paste that into Claude with prompt 2.
   Saves: going through an old page word by word.
   Catch: English only. People write this way too, so a match never proves AI wrote it. The page says your text stays in the
     browser; it does count visits with Google Analytics.
   License: MIT. Latest release: v3.44.3, 2026-12-31. Last change: 2027-01-01.
     One published security problem, fixed in v3.44.3.

2. OpenGEO  https://github.com/dcefferty/OpenGEO
   Job: shows, by experiment, which page changes got a page named as a source by AI models.
   For: anyone about to pay for longer articles or "AI visibility" work.
   First action: open https://dcefferty.github.io/OpenGEO/findings.html, copy it into a Claude chat with your own page, and use prompt 3.
   Also useful: it says trackers that ask the AI companies' developer service may count fewer mentions than the real apps show.
     Before you pay for a tracker, ask the seller which one it checks.
   Saves: paying for padding. In this one test, longer pages did next to nothing on average.
   Catch: one project's test on the models, not the ChatGPT or Google you use. It doesn't show whether they'd find your page.
     Skip its own page test for now: it needs a paid key and typed commands.
   License: MIT (the findings are CC BY 4.0). Latest release: 1.1, 2026-10-17. Last change: 2026-12-28.

3. marketingskills  https://github.com/coreyhaines31/marketingskills
   Job: sets of instructions for Claude. The one here is free-tools: plan a small calculator or checker for your website.
   For: a site with good pages but nothing people would send to a friend.
   First action: on https://github.com/coreyhaines31/marketingskills/releases/latest download free-tools-claude-web.zip. Keep it zipped.
     In Claude: turn on Code execution and file creation in Settings, Capabilities, then open https://claude.ai/plugins,
     Add, Upload plugin. Older layout: Customize, Skills, +, Create skill, Upload a skill. Then use prompt 4.
   Saves: building something nobody needs. It scores an idea before you build it.
   Catch: it can suggest collecting email addresses. Leave that out unless you want to look after people's details.
     Its ai-seo skill also suggests an llms.txt file, which Google Search ignores.
   License: MIT. Latest release: v2.14.66, 2026-12-29. Last change: 2026-12-29.

4. Caesium, browser version  https://github.com/Lymphatus/caesium-app-web
   Job: makes photo files smaller. It doesn't use AI.
   For: anyone with customers' photos to shrink.
   First action: open https://caesium.app, let it load, switch off your internet, then add the photos.
     Untick Keep metadata (hidden details, which can include the place), press Compress, and check they look right.
   Saves: paying for a tool that shrinks photos.
   Catch: when you're online it reports photo sizes and your settings to its maker, not the pictures. We don't know whether
     it sends that later if you were offline. JPG, PNG and WebP only, 10 at a time, 20 MB each. Ask before you publish a customer's photo.
   License: MIT. Latest release: v2.2.3, 2025-12-02. Last change: 2026-04-17.

## Next: 5 to 8, one typed line each

5. SiteOne Crawler  https://github.com/janreges/siteone-crawler
   Job: visits the pages on your site and can save all the words in one text file, with each page's address above its words.
   For: a site with more pages than you can remember.
   Get it: https://github.com/janreges/siteone-crawler/releases/tag/v2.5.1
     Windows: win-x64.zip. Newer Mac (Apple chip): macos-arm64.tar.gz. Older Mac (Intel): macos-x64.tar.gz.
     v2.6.0 and v2.6.1 had no files to download when checked.
   Extract it, open a terminal in that folder, and paste one line (ours, built from its guide, not run):
     Windows PowerShell:
       .\siteone-crawler.exe --url=https://yoursite.com --markdown-export-dir=tmp/site --markdown-export-single-file=tmp/site.md
     Mac:
       ./siteone-crawler --url=https://yoursite.com --markdown-export-dir=tmp/site --markdown-export-single-file=tmp/site.md
   Then: give Claude the file tmp/site.md with prompt 5. Keep the file, with the date in its name, for next month.
   Saves: opening every page yourself. Do this before you pay for a site audit.
   Catch: if a Mac refuses to start it, its guide says to move the whole folder with the terminal, for example to your home folder.
     Our lines for that, not run, if you extracted it in Downloads. Then paste the Mac line above:
       mv ~/Downloads/siteone-crawler ~/
       cd ~/siteone-crawler
     It can't see a page that nothing links to, or one your robots.txt shuts out, so open forgotten pages yourself.
     Repeated headers and footers are trimmed in the single file, so check those by eye.
     In its menu, never pick Stress Test. Don't add --upload, which puts your report on the maker's server.
   License: MIT. Latest version with files: v2.5.1, 2026-06-27. Last change: 2026-09-27.

6. linkinator  https://github.com/JustinBeckwith/linkinator
   Job: finds broken links, and links that now forward people to a different address.
   For: a site that's a few years old.
   Needs: Node.js 22 or later, https://nodejs.org/en/download
   Type (our line, built from its guide, not run):
     npx linkinator@8.1.0 https://yoursite.com --recurse --concurrency 5 --redirects warn
   Look for: lines marked [REDIRECT]. The address after the arrow is where people end up. A name you don't know? Click it and see.
     A small change, such as http to https, is fine.
     If somebody new owns the old address itself, nothing is listed, so click your oldest links yourself.
   Saves: clicking every link. Do this before you pay for a link checker.
   Catch: it can get stuck. There's an open report about Facebook links. Hold Ctrl and press C to stop it, then add this to the line:
     --skip facebook.com
     Some bigger sites stop with no report at all. Lines already printed still count.
     A site that blocks robots can look broken when it isn't, so click a link before you remove it.
     Two security fixes are waiting for version 8.1.1. They concern checking folders on your own computer, so give it web addresses
     only. If 8.1.1 is out, use that number in the line instead.
   License: MIT. Latest release: v8.1.0, 2026-08-29. Last change: 2026-12-30.

7. schema-markup-validator  https://github.com/CrawlCove/schema-markup-validator
   Job: checks schema, the hidden labels that tell Google things like your price.
   For: a page that sells something or names a place.
   Needs: Node.js 18 or later. It may also need Git.
   First action: have Claude write the labels with prompt 6, save them as labels.json, then type:
     npx "github:CrawlCove/schema-markup-validator#v1.3.9" --file labels.json
     For a page that's already online, use its address instead of --file labels.json.
   No terminal? Google's own check is free, with nothing to install: https://search.google.com/test/rich-results
     Choose Code and paste the labels, or give it the page's address once it's online.
   Saves: finding a mistake after it's on your website.
   Catch: it can't see labels that a page adds with JavaScript. It still lists needed parts for FAQ and How-to labels, which
     Google no longer shows specially. Google decides, and passing is never a promise.
   License: MIT. Latest release: v1.3.9, 2026-12-28. Last change: 2026-12-28.

8. geo-optimizer-skill  https://github.com/Auriti-Labs/geo-optimizer-skill
   Job: counts visits from AI companies' bots in your website's access log.
   For: anyone who wonders whether AI bots come at all.
   Needs: uv, https://docs.astral.sh/uv/getting-started/installation/
   First action: ask your web host for the access log, in the "combined" format. Save it as access.log, then type:
     uvx --from geo-optimizer-skill==4.34.1 geo logs --file access.log --fetch-ip-ranges
     The last part downloads the lists of real addresses that OpenAI, Google, Perplexity and Microsoft publish. Your log isn't sent.
   Saves: guessing whether a bot is blocked. No log? Use the free web check: https://geoready.dev/tools/ai-crawler-robots-checker/
   Catch: some hosts and website builders don't offer the log. It holds visitors' details, so don't paste it into a chat.
     A visit isn't a mention. A bot outside a company's list may be faked, or its address isn't listed yet. Some bots, ClaudeBot for one, can't be checked against a list.
     Skip the score in its full audit: it gives points for llms.txt, which Google Search ignores.
   License: MIT. Latest release: v4.34.1, 2026-12-21. Last change: 2026-12-29.

## Later: 9 and 10, inside Claude Code (usually needs a paid Claude plan)

9. claude-blog  https://github.com/AgriciDaniel/claude-blog
   Job: writes and checks blog posts. Use it to check the posts you've already published.
   For: a blog with numbers and quotes from other websites.
   Needs: Claude Code, Python 3.11.5 or later.
   Install, one line at a time, then restart Claude Code:
     /plugin marketplace add AgriciDaniel/claude-blog
     /plugin install claude-blog@agricidaniel-blog
   First action: save one post, with its links, as my-post.md, then type: /blog factcheck my-post.md
   Saves: opening every source yourself.
   Catch: it checks that the source says what you said it says. Whether the source is right is for you to check.
     A whole post from one line is the kind of page Google calls commodity content, so don't use it that way.
     Don't install the v2.2.0 tag: its uninstaller deletes files you added.
   License: MIT. Latest release: v2.4.1, 2026-12-15. Last change: 2027-01-01.

10. claude-seo  https://github.com/AgriciDaniel/claude-seo
   Job: a big set of SEO checks for Claude Code. The one here saves a snapshot of a page and compares it later.
   For: anyone about to change their website's design.
   Needs: Claude Code, Python 3.11 to 3.14, Node.js. One user's report put its setup at about 1.3 GB.
   Install, one line at a time (pasting all three together fails):
     /plugin marketplace add AgriciDaniel/claude-seo
     /plugin install claude-seo@agricidaniel-claude-seo
     /seo setup
   Before the change: /seo drift baseline https://yoursite.com/your-best-page
   After the change:  /seo drift compare https://yoursite.com/your-best-page
     It saves the title, headings and labels, not a picture. Keep the page's address the same, or it has nothing to compare.
   Saves: hunting for what a new design broke.
   Catch: it adds an advert for its maker's community to its big reports, so delete that before you share one.
     Its own scripts run whenever Claude Code opens or changes a file, in any folder, while it's installed.
     It talks about ranking higher. Nobody can promise that.
   Remove it: /plugin uninstall claude-seo@agricidaniel-claude-seo
   License: MIT. Latest release: v3.0.1, 2026-12-24. Last change: 2027-01-01.
     Seven published security problems, all fixed in 2.6.1. A newer version, 4.0.0, is waiting. Its notes say the helpers will stop
     loading code from the folder you have open, so use it in a new, empty folder, never one with somebody else's code.

## Looked at and left out
- Suganthans-GSC-MCP: an open fix lists 12 known security holes in the parts it's built on.
- mcp-gsc: needs a Google Cloud project, and a fix for known security holes in one of its parts has been open since July 2026.
  A fresh install should get the newer part.
- LibreCrawl: two security fixes are still open, and one person is asking for a private way to report another problem.
