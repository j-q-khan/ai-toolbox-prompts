# Sources: AI SEO for ChatGPT and AI Overviews: What Works and What to Skip

Part 5 of the AI SEO series. Checked January 1, 2027.

- Google, optimizing for generative AI features (updated 2026-12-02): https://developers.google.com/search/docs/fundamentals/ai-optimization-guide "Here are a few things you can ignore for Google Search"; "Google Search ignores them" (llms.txt and similar files); "there's no special schema.org markup you need to add"; structured data still "helps with being eligible for rich results"
- OpenAI Help, ChatGPT search: https://help.openai.com/en/articles/9237897 "allow OAI-Searchbot to crawl the site"; "confirm that the website host or content delivery network allows traffic from OpenAI's published searchbot IP addresses"; "Placement is not guaranteed."
- OpenAI, bots: https://developers.openai.com/api/docs/bots OAI-SearchBot is for search, GPTBot for training; "Each setting is independent."; about 24 hours for a robots.txt change
- OpenAI Help, how ChatGPT search ranks (opened January 1, 2027; the page shows only "Updated" minutes ago): https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization names relevance, recency and intent, gives no weights. Background, not spoken
- Anthropic, its bots: https://support.claude.com/en/articles/8896518 Claude-SearchBot for search, ClaudeBot for training; publishes its bots' addresses
- Perplexity, its bots: https://docs.perplexity.ai/docs/resources/perplexity-crawlers "you may need to explicitly allow Perplexity's bots"; "If Bot Fight Mode is enabled, it can still challenge Perplexity bots that match this rule."
- Cloudflare, AI Crawler and Agent access policies (modified 2026-11-02): https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/ Security, Settings, Bot traffic; where to find the setting. Its default for new sites isn't used: this page and Cloudflare's July 2026 changelog differ
- Cloudflare, Bot Fight Mode: https://developers.cloudflare.com/bots/get-started/bot-fight-mode/ where to turn it on or off
- GeoReady, AI crawler checker: https://geoready.dev/tools/ai-crawler-robots-checker/ checks robots.txt for 27 bots, then "requests your page as 6 AI user agents"; the page itself shows no score, "the full score is on the audit page"; "A robots.txt that allows a bot does not help if a CDN or firewall refuses that bot's user agent"; "Does a pass guarantee my pages will be cited? No."
- GeoReady, privacy (updated 2026-12-31): https://geoready.dev/privacy/ run by Juan Camilo Auriti, trading as Auriti Labs; anonymous report kept 24 hours
- geo-optimizer-skill, v4.34.1, MIT: https://github.com/Auriti-Labs/geo-optimizer-skill up to 6 points for llms.txt, "ignored by Google Search". Read as text, not run
- Bing, AI Performance (public preview, February 2026): https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ grounding queries are "the key phrases the AI used when retrieving content that was referenced in AI-generated answers"; a sample; Microsoft Copilot, AI summaries in Bing, select partners
- Bing, import from Search Console (updated June 2025): https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools My Sites, Import, Allow
- OpenGEO findings (October 2026), CC BY 4.0: https://dcefferty.github.io/OpenGEO/findings.html specific figures in place of vague words; no figure from it is quoted
- Google, Search generative AI control: https://support.google.com/webmasters/answer/16908024 included by default (checklist only)
