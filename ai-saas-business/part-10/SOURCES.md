# Sources: AI SaaS Mistakes: 8 to Avoid, and the Early Sign of Each

Part 10 of the AI SaaS Business series. Checked January 2, 2027.

- Stripe, the statement name: https://docs.stripe.com/get-started/account/statement-descriptors 5 to 22 characters; the prefix, "also called a shortened descriptor in the Dashboard", 2 to 10; "If you set the static statement descriptor but don't set a prefix, then Stripe uses the static statement descriptor as the prefix for card payments. If it's longer than 10 characters, we truncate it"; it must reflect your Doing Business As name; a product can have its own, used before the account's for subscriptions
- Stripe, where to change it: https://support.stripe.com/questions/what-is-a-statement-descriptor-and-how-do-i-update-it Settings, Business Settings, Public Details; "statement descriptor or shortened descriptor"; in the U.S. it checks the name against your business name, web address or legal name, and accepts "exact matches, most acronyms, most matching words, and most substrings"
- Stripe, when a bank shows another name: https://support.stripe.com/questions/why-do-customers-see-statement-descriptors-that-don-t-match-what-i-ve-set-in-stripe "Stripe has no control over the mapping systems banks and card issuers use"
- Stripe, what customers see: https://docs.stripe.com/get-started/account/set-up "If your customer can't recognize one of your payments, they might dispute it"; the support email can show on receipts
- Stripe, disputes: https://docs.stripe.com/disputes it takes back the payment amount and a dispute fee
- Stripe, testing: https://docs.stripe.com/testing its agreement "prohibits testing in live mode using real payment method details"
- Stripe, emails to customers: https://docs.stripe.com/billing/revenue-recovery/customer-emails "Send emails when card payments fail", after each failed payment; "Send emails about expiring cards", 1 month before; "Send emails about upcoming renewals"; the Customers page logs emails from the last 60 days, updated daily, without the current day
- Stripe, trying a card again: https://docs.stripe.com/billing/revenue-recovery/smart-retries on by default for new accounts, up to 8 times within 2 weeks; some declines can't be retried without a new payment method
- Stripe, replaced cards: https://docs.stripe.com/payments/cards/overview it "automatically attempts to update saved card details"; the card's bank has to take part; widely supported in the United States
- Stripe, past due: https://docs.stripe.com/billing/subscriptions/overview a failed renewal payment makes the subscription past_due
- Stripe, billing prices: https://stripe.com/billing/pricing retries and ready-made emails for missed or late payments are listed as included (the page opened in Dutch)
- Churnkey, on expiring-card emails: https://churnkey.co/guides/reduce-involuntary-churn "Skip the pre-expiration reminder emails"; Churnkey sells payment recovery
- Paddle, statement name: https://developer.paddle.com/api-reference/settings/get-statement-descriptor-settings 2 to 10 characters; its example shows as "PADDLE.NET* AEROEDIT"
- Paddle, failed payments: https://developer.paddle.com/changelog/2026/payment-recovery-default-setup Payment Recovery "is now on by default for Paddle Billing accounts", with emails; Paddle, Retain, Payment Recovery
- changedetection.io, the repo: https://github.com/dgtlmoon/changedetection.io Apache-2.0; 0.71.5, December 22, 2026; its command keeps it on 127.0.0.1, your own computer; 70 published security advisories, the newest fixed in 0.71.4
- changedetection.io, watching for words: https://changedetection.io/tutorial/how-monitor-keywords-any-website Edit, Filters & Triggers, Keyword triggers; one word or phrase per line; untick "Removed lines" under Text filtering
- changedetection.io, the password: https://github.com/dgtlmoon/changedetection.io/wiki/Password-protection a password field in the settings; https://github.com/dgtlmoon/changedetection.io/issues/2339 asks for one by default, still open
- changedetection.io, hosted: https://changedetection.io/ $8.99 a month; "Run the software on your own server for free"
- ICANN, domains running out: https://www.icann.org/resources/pages/domain-name-renewal-expiration-faqs-2018-12-07-en two reminders, about one month and one week before; keep your contact details up to date; most sellers offer automatic renewal
- ICANN, the lookup: https://www.icann.org/en/blogs/details/domain-registration-data-advanced-lookup-functionality-now-available-2-8-2021-en "a free public service"; the tool is at https://lookup.icann.org/
- Failory, failed startups: https://www.failory.com/blog/startup-mistakes one founder read the interviews with 83 failed startups; marketing problems, including no market for the product, were the most common, and technical ones "extremely rare"
- A newsletter writer on waiting lists, 2022: https://www.lennysnewsletter.com/p/what-is-good-waitlist-conversion about 20% pay if let in within a month, under 10% after three; one person's estimate
