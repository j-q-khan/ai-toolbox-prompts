# Sources: 10 Open-Source Repos for AI SEO

Part 7 of the AI SEO series. Checked January 1, 2027. Read as text; nothing was run.

- OpenGEO: https://github.com/dcefferty/OpenGEO MIT; 1.1; "Stating the specific answer raised the share of answers citing the page", and it went up on all 8 models tested; "Padding a page to twice its length with filler did nothing on average"; "On 3 of 12 everyday questions, OpenAI's API cited nothing while chatgpt.com cited real sources. Most citation trackers query the API."; "It measures the synthesis stage ... not whether it finds your page in the first place"
- OpenGEO, findings: https://dcefferty.github.io/OpenGEO/findings.html "Where a page says "fast," "affordable" or "most teams," say how fast, how much, and how many."
- avoid-ai-writing: https://github.com/conorbronsdon/avoid-ai-writing MIT; v3.44.3; "Signals, not proof."; one advisory (a crafted text could hang it), fixed in 3.44.3
- AI Writing Checker, its web page: https://chainofthought.show/ai-writing/ "Your text stays in this browser"; "Copy draft and notes", "Paste into your AI assistant"; "People write this way too, so a match never proves AI wrote it."
- marketingskills: https://github.com/coreyhaines31/marketingskills MIT; v2.14.66; free-tools-claude-web.zip is on the release page
- marketingskills, the free tools skill: https://github.com/coreyhaines31/marketingskills/blob/v2.14.66/skills/free-tools/SKILL.md "calculators, graders, generators, and other interactive tools for leads, SEO, and links"; "Evaluation Scorecard"; "Basic lead capture—email collection"
- Caesium, browser version: https://github.com/Lymphatus/caesium-app-web MIT (LICENSE.md); "Try loading the app and then turn off your internet connection to see the magic."; NUXT_PUBLIC_SEND_USAGE_REPORT, default true
- Caesium, the website: https://caesium.app "Keep metadata"; "Max 10 files at time"; "Max 20 MB per single file"
- SiteOne Crawler: https://github.com/janreges/siteone-crawler/tree/v2.5.1 MIT; "--markdown-export-single-file ... Requires --markdown-export-dir"; "In case that Mac refuses to start the crawler from your Download folder, move the entire folder with the Crawler via the terminal"; "will respect the robots.txt file"; "Stress Test"
- SiteOne Crawler, downloads: https://github.com/janreges/siteone-crawler/releases v2.6.0 and v2.6.1 list source code only; v2.5.1 has Windows, Mac and Linux files
- SiteOne Crawler, the one-file code: https://github.com/janreges/siteone-crawler/blob/v2.5.1/src/export/utils/markdown_site_aggregator.rs each page starts with a line holding its URL
- linkinator: https://github.com/JustinBeckwith/linkinator MIT (LICENSE.md); v8.1.0; "--redirects ... 'warn' (follows but emits warnings)"; its code prints the old address, an arrow and the new one
- linkinator, the check that never ends: https://github.com/JustinBeckwith/linkinator/issues/906 open; the example links to Facebook, with --concurrency 5; some larger sites stop with no report
- linkinator, fixes waiting for 8.1.1: https://github.com/JustinBeckwith/linkinator/pull/929 holds two security fixes, GHSA-29fj-43q3-6xx9 (its local file server) and CVE-2026-118773 (medium, in the glob part); the code starts that server only when no web address is given
- schema-markup-validator: https://github.com/CrawlCove/schema-markup-validator MIT; v1.3.9; "validate a local HTML file or a bare JSON-LD document"
- Google, testing structured data: https://developers.google.com/search/docs/appearance/structured-data "start with the Rich Results Test to see what Google rich results can be generated for your page"
- Google, Rich Results Test help: https://support.google.com/webmasters/answer/7445569 takes a URL or pasted code
- geo-optimizer-skill: https://github.com/Auriti-Labs/geo-optimizer-skill MIT; v4.34.1; "geo logs --file access.log"; "There is no telemetry, no phone-home"
- geo-optimizer-skill, the log guide: https://github.com/Auriti-Labs/geo-optimizer-skill/blob/HEAD/docs/geo-logs.md "anyone can send GPTBot as a User-Agent"; "7 requests, no log data sent"; outside the ranges means "A spoofed name, or an address the vendor has not listed"; ClaudeBot and others are "unverifiable, not clean"
- claude-blog: https://github.com/AgriciDaniel/claude-blog MIT; v2.4.1; "/blog factcheck fetches every cited page to confirm the claim is there"
- claude-blog, the fact-check skill: https://github.com/AgriciDaniel/claude-blog/blob/HEAD/skills/blog-factcheck/SKILL.md "It does not establish that the source itself is correct"
- claude-seo: https://github.com/AgriciDaniel/claude-seo MIT; v3.0.1; seven advisories, all fixed in 2.6.1
- claude-seo, a fix still waiting: https://github.com/AgriciDaniel/claude-seo/pull/624 version 4.0.0, not released; its helpers "no longer load code from the project folder you have open"
- claude-seo, the snapshot skill: https://github.com/AgriciDaniel/claude-seo/blob/v3.0.1/skills/seo-drift/SKILL.md "Capture current SEO state as a "known good" snapshot"; flags a title or H1 that's been removed
- claude-seo, its hooks: https://github.com/AgriciDaniel/claude-seo/blob/v3.0.1/hooks/hooks.json run on reading, writing, editing and searching files
- claude-seo, its advert: https://github.com/AgriciDaniel/claude-seo/blob/v3.0.1/skills/seo/SKILL.md "After completing any major deliverable, append this footer"
- Claude Code, overview: https://code.claude.com/docs/en/overview "Most surfaces require a Claude subscription or Anthropic Console account."
- Anthropic, skills in Claude: https://support.claude.com/en/articles/12512180-use-skills-in-claude Plugins, Add, Upload plugin; free accounts included, code execution needed
- Google, AI search guide: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide Google Search ignores llms.txt files
- mcp-gsc, the waiting fix: https://github.com/AminForou/mcp-gsc/pull/40 open since 2026-07-22; "A fresh install pulls the latest SDK"
- LibreCrawl, the waiting fixes: https://github.com/PhialsBasement/LibreCrawl/pulls numbers 101 and 106, and issue 129
