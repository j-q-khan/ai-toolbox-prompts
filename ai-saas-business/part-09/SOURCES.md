# Sources: AI Startup: When to Kill It, When to Build Further, and How to Close It Cleanly

Part 9 of the AI SaaS Business series. Checked January 2, 2027.

- Churnkey, failed payments: https://churnkey.co/guides/reduce-involuntary-churn "For SaaS companies, involuntary churn is 22% of all churn"; "Stripe and Churnkey analysis of 25M+ subscriptions"; Churnkey sells payment recovery
- Stripe, emails to customers: https://docs.stripe.com/billing/revenue-recovery/customer-emails "Send emails when card payments fail", on the revenue recovery settings page; an email after each failed payment, and the customer can update their card
- Stripe, cancelling subscriptions: https://docs.stripe.com/billing/subscriptions/cancel immediately, at the end of the period or on a custom date; a prorated refund, a full one or none; "You can't cancel multiple live subscriptions at the same time in the Dashboard"; no refund with a custom date; cancelled automatically after up to eight failed attempts
- Stripe, refunds: https://docs.stripe.com/refunds checked for the files
- Stripe, moving saved cards: https://docs.stripe.com/get-started/data-migrations/pan-export only to a payment company that meets the top card security level; payment history, subscriptions and cards saved with Link aren't included; account data stays viewable unless the account is deleted
- Churnkey SDK, the repo: https://github.com/churnkey/sdk MIT license; the sample asks "Why are you leaving?" and has a 20% discount and a pause offer; last commit December 22, 2026; no published security advisories when checked
- Churnkey SDK, its guide: https://github.com/churnkey/sdk/tree/main/packages/react React 18 and 19; @churnkey/react 0.12.0, December 2, 2026
- Churnkey, prices: https://churnkey.co/pricing "SDK and MCP server: free on every plan"; cancel screens can run without a Churnkey account
- Truffle Security, January 13, 2025: https://trufflesecurity.com/blog/millions-at-risk-due-to-google-s-oauth-flaw one defunct domain bought; old employee accounts on ChatGPT, Slack, Notion, Zoom and HR systems; Google reopened the report on December 19, 2024, and said it was working on a fix
- Google, for app makers: https://developers.google.com/identity/openid-connect/openid-connect tells them to recognize a person by a permanent ID, not the email
- Google, linked apps: https://support.google.com/accounts/answer/13533235 the linked apps page shows apps you use Sign in with Google for; removing a link "doesn't delete your data on the app"
- 5WPR, November 21, 2026: https://www.5wpr.com/research/software-shutdown-notice-study/ 30 closures from 2023 to October 2026; median 90.5 days' notice; 16 gave 90 days or more; 24 gave export steps; 10 gave refund terms or a way to ask; some of the services were free
- A Smart Bear, July 27, 2025: https://longform.asmartbear.com/max-mrr/ the same ceiling sum, with money in place of customers
