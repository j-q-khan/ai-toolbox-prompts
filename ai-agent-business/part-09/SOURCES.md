# Sources: AI Agent Business: When to Kill It and When to Build Further

Part 9 of the AI Agent Business series. Checked January 1, 2027.

- Google, example error budget policy: https://sre.google/workbook/error-budget-policy/ when a service "has exceeded its error budget for the preceding four-week window", changes and releases stop, other than the most urgent issues and security fixes, until it's back inside its target; the page is CC BY-NC-ND 4.0, so we explain it and don't copy it
- Flagsmith, project page: https://github.com/Flagsmith/flagsmith "feature management platform"; "The majority of our platform is open source under the BSD-3-Clause license"; newest release v2.304.0, December 31, 2026
- Flagsmith, security notices: https://github.com/Flagsmith/flagsmith/security/advisories two published, both high: GHSA-jv4c-85gc-jc65, fixed in 2.297.0, and GHSA-rp6r-q2p9-wwvh, fixed in 2.298.0
- Flagsmith, sample Docker file: https://raw.githubusercontent.com/Flagsmith/flagsmith/main/docker-compose.yml DJANGO_SECRET_KEY and WAREHOUSE_CREDENTIALS_SECRET are both set to "secret", marked "Change this in production"
- Flagsmith, open report about that key: https://github.com/Flagsmith/flagsmith/issues/9337 says the sample value allows forging an admin's login; still open when checked
- Flagsmith, pricing: https://www.flagsmith.com/pricing a Free plan at $0, up to 50,000 requests a month, 1 team member; "If you're on a free plan, you'll have 7 days to upgrade your plan" after going over
- Flagsmith, making a switch: https://docs.flagsmith.com/managing-flags/core-management Features, Create Feature, then the switch under View, one environment at a time
- Flagsmith, quick start: https://docs.flagsmith.com/getting-started/quick-start an organisation, then a project, which comes with Development and Production environments; keys are under Environment Settings
- Flagsmith, when it can't be reached: https://docs.flagsmith.com/integrating-with-flagsmith/sdks/server-side default flags are used when "the network request to the API fails"
- D.C. Courts, award 95C67826P0103: https://www.usaspending.gov/award/CONT_AWD_95C67826P0103_9534_-NONE-_-NONE- "ANNUAL RENEWAL" of a chat and chatbot license, $4,945.80, for October 9, 2025 to October 8, 2026, signed January 6, 2026
- D.C. Courts, award 95C67827P0038: https://www.usaspending.gov/award/CONT_AWD_95C67827P0038_9534_-NONE-_-NONE- "FY 27 ANNUAL RENEWAL", the same license, $4,945.80, for October 9, 2026 to October 8, 2027, signed November 2, 2026
- IRS Publication 501: https://www.irs.gov/publications/p501 on a joint return, "you and your spouse report your combined income"
- Metacto, a guide to agent pilots: https://www.metacto.com/blogs/ai-agent-pilot-requirements-scope-data-success-metrics-and-exit-criteria thresholds to ship, narrow, extend or stop, agreed before launch; partly met leads to a narrower scope; it warns against extending a pilot with no end
