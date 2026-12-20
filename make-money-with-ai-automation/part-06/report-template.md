# True take-home per app: {{restaurant}}, {{month}}

Template from "How to Make Money with AI Automation: Restaurants and Delivery App Fees (Part 6)", 2026-12-20. Made-up data until the owner approves.
Fill each {{ }} part from the files in the out folder (take-home.sql writes them). In Evidence, which builds reports from SQL and markdown, add one sql block per table (per_app, fee_lines, losing_dishes, by_size) where the {{ }} table goes, as today's Evidence docs show; or fill it by hand for a plain page.

Prepared {{date}} from each app's payout file and the till's sales file. The sums come from the query, not the AI. This report shows the fees; it doesn't lower them.

## What each app left from every $100 of sales

{{per_app_table: app, orders, sales, fees, paid, food_and_box, kept, kept_per_100}}

Kept = what the app paid, minus food and box. Staff, rent and card fees are not taken out here.

## The fee lines, in plain words

{{fee_lines_table: app, fee_name, total, orders, plain words from the AI step, the app's note it came from}}

Flagged for the owner (not explained in the app's notes): {{flagged_fees}}

## What loses money

Dishes: {{losing_dishes_table: app, item, sold, kept_each}}

Order sizes: {{by_size_table: app, order_size, orders, avg_kept, losing_orders}}

## Checks before anything changes

- Payouts with no till sale: {{unmatched_count}} (suggested matches for the owner to confirm: {{suggested_matches}})
- Dishes with no cost on the list: {{missing_costs}}
- Payouts that don't equal subtotal minus fees: {{payout_check_count}}
- App subtotals that differ from the till: {{subtotal_check_count}}

## Draft offer for regulars (for the owner to approve)

{{draft_offer}}

For the counter, the menu and the restaurant's own website or phone line only. It never uses any app's customer details. Check each app's terms before using it. This isn't legal advice.

Nothing changes by itself: the owner approves every price, menu or offer change.
