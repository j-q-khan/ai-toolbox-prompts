# Sources: AI Prototype and Landing Page: Test a SaaS Idea Before You Build It

Part 4 of the AI SaaS Business series. Checked January 2, 2027.

- Penpot, prototypes: https://help.penpot.app/user-guide/prototyping-testing/prototyping/ open the Prototype tab, drag a connection from a layer to the next board, press the play button at the top right; it can be "shared through a link"; the Board tool: https://help.penpot.app/user-guide/designing/layers/ ; Share, then Get link: https://help.penpot.app/user-guide/prototyping-testing/testing-view-mode/
- Penpot, prices: https://penpot.app/pricing Professional was $0 a user a month
- Penpot, the repo: https://github.com/penpot/penpot MPL-2.0 licence; newest stable versions 2.20.2 and 2.19.6, December 29, 2026; it has published security advisories, two of the newest rated critical and fixed by 2.20.2, so use the hosted version and no real customer details
- Tally, file uploads: https://tally.so/help/file-uploads type /file; the upload can be required or optional; people don't sign in; up to 10 MB a file on the free plan
- Tally, deleted answers: https://tally.so/help/submissions-data-retention they stay in Trash for 90 days "before permanent deletion, unless you remove them earlier"
- Stripe, payment links: https://docs.stripe.com/payment-links/customize "Limit the number of payments", "Change deactivation message", "Include a free trial", "Let customers start trial without payment method"; at the limit the link "automatically deactivates"; a link counts as paid for "when a Checkout Session is complete"
- Stripe, a checkout with nothing to pay today: https://docs.stripe.com/api/checkout/sessions/object with a free trial, "paid" means "the $0 trial invoice has been successfully processed", so a trial sign-up completes the checkout and uses a place
- Stripe, creating a link: https://docs.stripe.com/payment-links/create "You can't use a payment link to set a billing date"; with a free trial, billing starts when the trial ends
- Stripe, free trials: https://docs.stripe.com/payments/checkout/free-trials asks for a payment method by default, "to use after the trial ends"; 730 days at most
- Stripe, trial reminders: https://docs.stripe.com/billing/subscriptions/trials/manage-trial-compliance once switched on, an email goes out 7 days before a trial ends, with a cancel link
- Stripe, refunds: https://docs.stripe.com/refunds "Stripe's processing fees from the original transaction aren't returned"; a very early refund can go through as a reversal, with no fee kept
- Stripe, cancelling: https://docs.stripe.com/billing/subscriptions/cancel on the Subscriptions page, the three-dot menu, "Cancel subscription", then immediately or later; "You can't cancel multiple live subscriptions at the same time in the Dashboard"
- Stripe, switching a payment link off: https://docs.stripe.com/payment-links/share the three-dot menu, then "Deactivate"
- AstroWind: https://github.com/arthelokyo/astrowind MIT licence; v1.0.0-beta.65, September 5, 2026; needs Node.js 22.22.3 or later; ships instructions for A.I. coding tools
- PostHog, fake door tests: https://posthog.com/tutorials/fake-door-test "Make sure to be honest and transparent with users about what you are doing"
- Lenny's Newsletter, waiting lists, 2022: https://www.lennysnewsletter.com/p/what-is-good-waitlist-conversion one writer's figures: about 20% pay if let in within a month, under 10% after three months
