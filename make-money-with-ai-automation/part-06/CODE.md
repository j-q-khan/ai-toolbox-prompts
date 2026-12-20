# Full code: How to Make Money with AI Automation: Restaurants and Delivery App Fees (Part 6)



### sample-csv-files.md
```
# Sample CSV files for the true take-home report (2026-12-20)

From "How to Make Money with AI Automation: Restaurants and Delivery App Fees (Part 6)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the restaurant (Marigold Noodle Bar), the apps (App A, App B), the rates, the fees, the orders and the dishes. Save each block as its own file, with the file name shown, in one test folder. Real exports have more lines and their own column names; keep the original files untouched and work on copies.

## app_a_payouts_2026-11.csv (App A, made-up 25% cut and a made-up $1.00 small-order fee)

order_id,order_date,item_subtotal,commission,marketing_fee,small_order_fee,adjustment,payout,adjustment_note
51207,2026-11-03,14.00,3.50,0.00,1.00,6.40,3.10,item marked missing
51219,2026-11-03,12.00,3.00,0.00,1.00,0.00,8.00,
51288,2026-11-05,42.00,10.50,2.00,0.00,0.00,29.50,
51301,2026-11-06,28.00,7.00,0.00,0.00,0.00,21.00,

## app_b_payouts_2026-11.csv (App B, made-up 30% service fee)

"Order Number","Date","Subtotal","Service Fee","Promotion","Error Charge","Net Payout"
77302,2026-11-02,42.00,12.60,0.00,0.00,29.40
7731O,2026-11-04,26.00,7.80,2.00,0.00,16.20
77344,2026-11-09,18.00,5.40,0.00,3.00,9.60

(7731O has a letter O instead of a zero: the typo the matching step has to catch.)

## till_sales_2026-11.csv (the till's sales file)

ticket_no,opened_at,channel,app_order_ref,item,qty,price
8812,2026-11-03 18:42,App A,51207,Chili noodles,1,14.00
8820,2026-11-03 19:05,App A,51219,Spring rolls,1,12.00
8871,2026-11-05 18:10,App A,51288,Family tray,1,42.00
8890,2026-11-06 12:31,App A,51301,Chili noodles,2,14.00
8790,2026-11-02 18:15,App B,77302,Family tray,1,42.00
9020,2026-11-04 19:22,App B,77310,Chili noodles,1,14.00
9020,2026-11-04 19:22,App B,77310,Spring rolls,1,12.00
9133,2026-11-09 20:02,App B,77344,Spring rolls,1,12.00
9133,2026-11-09 20:02,App B,77344,Iced tea,2,3.00
9140,2026-11-09 20:15,Counter,,Chili noodles,1,14.00

## dish_costs.csv (filled in once by the owner: food and box per dish)

item,food_cost,box_cost
Chili noodles,4.10,0.60
Spring rolls,7.80,0.60
Family tray,29.20,1.30
Iced tea,0.40,0.20

## Before you trust a file

- csvstat app_b_payouts_2026-11.csv shows each column's type and, for dates, the smallest and largest value, so a file that starts late or stops short stands out.
- csvcut -n app_a_payouts_2026-11.csv lists the column names with their numbers.
- Drop any column with customer names, phone numbers or delivery details before the file goes anywhere: csvcut -C customer_name,delivery_note in.csv (the column names differ per app).
```

### take-home.sql
```
-- True take-home per app (DuckDB), 2026-12-20.
-- From "How to Make Money with AI Automation: Restaurants and Delivery App Fees (Part 6)".
-- Made-up files only until the owner approves. All sums are here, never in the AI step.
-- In the folder with the four CSV files, make a folder named out, then run:
--   duckdb -c ".read take-home.sql" month.duckdb

-- 1. Each app's payout file, in one shape (fees are amounts taken, as positive numbers)
CREATE OR REPLACE TABLE payouts AS
SELECT 'App A' AS app, CAST(order_id AS VARCHAR) AS order_ref, CAST(order_date AS DATE) AS order_date,
       item_subtotal AS sales,
       commission + marketing_fee + small_order_fee + adjustment AS fees,
       payout
FROM read_csv('app_a_payouts_2026-11.csv')
UNION ALL
SELECT 'App B', CAST("Order Number" AS VARCHAR), CAST("Date" AS DATE),
       "Subtotal",
       "Service Fee" + "Promotion" + "Error Charge",
       "Net Payout"
FROM read_csv('app_b_payouts_2026-11.csv', types = {'Order Number': 'VARCHAR'});

-- 2. Every fee line, by app, for the AI step (names and totals only, no customers)
CREATE OR REPLACE TABLE fee_lines AS
SELECT 'App A' AS app, fee_name, round(sum(amount), 2) AS total, count(*) FILTER (WHERE amount != 0) AS orders
FROM (UNPIVOT (SELECT commission, marketing_fee, small_order_fee, adjustment FROM read_csv('app_a_payouts_2026-11.csv'))
      ON commission, marketing_fee, small_order_fee, adjustment INTO NAME fee_name VALUE amount)
GROUP BY fee_name
UNION ALL
SELECT 'App B', fee_name, round(sum(amount), 2), count(*) FILTER (WHERE amount != 0)
FROM (UNPIVOT (SELECT "Service Fee", "Promotion", "Error Charge" FROM read_csv('app_b_payouts_2026-11.csv'))
      ON "Service Fee", "Promotion", "Error Charge" INTO NAME fee_name VALUE amount)
GROUP BY fee_name;

-- 3. App orders from the till, with what each line costs to make
CREATE OR REPLACE TABLE app_items AS
SELECT t.channel AS app, CAST(t.app_order_ref AS VARCHAR) AS order_ref, t.item, t.qty, t.price,
       t.qty * t.price AS line_sales,
       t.qty * (d.food_cost + d.box_cost) AS make_cost
FROM read_csv('till_sales_2026-11.csv', types = {'app_order_ref': 'VARCHAR'}) t
LEFT JOIN read_csv('dish_costs.csv') d USING (item)
WHERE t.channel IN ('App A', 'App B');

-- 4. Checks for the owner
CREATE OR REPLACE TABLE unmatched AS          -- payouts with no till sale (the AI may suggest a match; the owner confirms)
SELECT p.* FROM payouts p
ANTI JOIN (SELECT DISTINCT app, order_ref FROM app_items) i USING (app, order_ref);

CREATE OR REPLACE TABLE missing_costs AS      -- dishes with no line in dish_costs.csv
SELECT DISTINCT item FROM app_items WHERE make_cost IS NULL;

CREATE OR REPLACE TABLE payout_check AS       -- payouts that don't equal subtotal minus fees
SELECT * FROM payouts WHERE round(sales - fees - payout, 2) != 0;

CREATE OR REPLACE TABLE subtotal_check AS     -- app subtotal differs from the till's lines
SELECT p.app, p.order_ref, p.sales, sum(i.line_sales) AS till_sales
FROM payouts p JOIN app_items i ON i.app = p.app AND i.order_ref = p.order_ref
GROUP BY ALL
HAVING round(p.sales - sum(i.line_sales), 2) != 0;

-- 5. Per order, then per app
CREATE OR REPLACE TABLE orders AS
SELECT p.app, p.order_ref, p.sales, p.fees, p.payout,
       sum(i.make_cost) AS make_cost,
       p.payout - sum(i.make_cost) AS kept
FROM payouts p JOIN app_items i ON i.app = p.app AND i.order_ref = p.order_ref
GROUP BY ALL;

CREATE OR REPLACE TABLE per_app AS
SELECT app, count(*) AS orders,
       round(sum(sales), 2) AS sales, round(sum(fees), 2) AS fees, round(sum(payout), 2) AS paid,
       round(sum(make_cost), 2) AS food_and_box, round(sum(kept), 2) AS kept,
       round(100 * sum(kept) / sum(sales), 2) AS kept_per_100
FROM orders GROUP BY app ORDER BY app;

-- 6. Order sizes and dishes that lose money
CREATE OR REPLACE TABLE by_size AS
SELECT app,
       CASE WHEN sales BETWEEN 0 AND 14.99 THEN 'under $15'
            WHEN sales BETWEEN 15 AND 29.99 THEN '$15 to $30'
            ELSE '$30 and over' END AS order_size,
       count(*) AS orders, round(avg(kept), 2) AS avg_kept,
       count(*) FILTER (WHERE sign(kept) = -1) AS losing_orders
FROM orders GROUP BY ALL ORDER BY app, order_size;

CREATE OR REPLACE TABLE by_dish AS
SELECT i.app, i.item, sum(i.qty) AS sold,
       round(sum(i.line_sales - p.fees * i.line_sales / p.sales - i.make_cost) / sum(i.qty), 2) AS kept_each
FROM app_items i JOIN payouts p ON p.app = i.app AND p.order_ref = i.order_ref
GROUP BY i.app, i.item ORDER BY kept_each;

CREATE OR REPLACE TABLE losing_dishes AS SELECT * FROM by_dish WHERE sign(kept_each) = -1;

-- 7. Results for the report (Evidence, or a plain page)
COPY per_app TO 'out/per_app.csv' (HEADER);
COPY fee_lines TO 'out/fee_lines.csv' (HEADER);
COPY by_size TO 'out/by_size.csv' (HEADER);
COPY losing_dishes TO 'out/losing_dishes.csv' (HEADER);
COPY unmatched TO 'out/unmatched.csv' (HEADER);
COPY missing_costs TO 'out/missing_costs.csv' (HEADER);
COPY payout_check TO 'out/payout_check.csv' (HEADER);
COPY subtotal_check TO 'out/subtotal_check.csv' (HEADER);
```

### matching-prompt.md
```
# Matching prompt for the AI step (2026-12-20)

From "How to Make Money with AI Automation: Restaurants and Delivery App Fees (Part 6)".
Use only with made-up files until the owner has approved, in writing, which AI tool may see real fee lines. Send fee names, amounts, the app's own fee notes and order numbers only: never customer names, phone numbers or delivery details.

You help a small restaurant understand its delivery app payouts. You explain; you don't work out amounts, and you never give legal, tax or accounting advice.

The fee lines this month (app, fee name, total, number of orders):
{{fee_lines_csv}}

The app's own fee notes, pasted by the owner from each app's help or statement pages:
{{fee_notes}}

Payouts with no till sale, and till tickets for the same app within two days:
{{unmatched_csv}}
{{nearby_tickets_csv}}

Return only this JSON, nothing else:
{
  "fees": [
    {"app": "", "fee_name": "", "plain_words": "one sentence a restaurant owner would understand", "from_notes": "the exact sentence from the app's notes, or blank", "flagged": false, "question_for_the_app": ""}
  ],
  "suggested_matches": [
    {"app": "", "payout_order": "", "till_ticket": "", "reason": "for example: letter O instead of zero, same date, same subtotal"}
  ],
  "unmatched_left": []
}

Rules:
- Explain a fee only from the app's own notes. If the notes don't explain it, set "flagged" to true, leave "plain_words" as "Not explained in the app's notes", and write the question the owner could ask the app.
- Never guess what a fee means and never fill in a usual meaning.
- Suggest a match only when the date and subtotal agree and the order numbers differ by a typing slip. Everything else goes in "unmatched_left".
- Don't add up, divide or change any amount. The query does the sums and the owner checks them.
- Don't say whether a fee is allowed, fair or wrong. The owner decides what to ask the app.
```

### report-template.md
```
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
```

### workflow-outline.md
```
# Workflow outline: true take-home per app (2026-12-20)

From "How to Make Money with AI Automation: Restaurants and Delivery App Fees (Part 6)".
Test with made-up files only. Every account is the restaurant's own. This isn't legal advice; the report shows fees, it doesn't lower them.

1. **Reminder (n8n Schedule Trigger, Months interval).** On the 2nd of each month, n8n emails the owner: save last month's payout file from each delivery app and the till's sales file into the month's folder on the restaurant's computer. The dish-cost list (dish_costs.csv) is filled in once and updated when prices or portions change.
2. **Tidy (csvkit, on the restaurant's computer).** A short script runs csvstat on each new file (a missing week shows in the date range), csvcut -n to list columns, and csvcut -C to drop any column with customer names, phone numbers or delivery details. Originals stay untouched; the script works on copies.
3. **Match and sum (DuckDB, on the restaurant's computer).** The same script runs take-home.sql: every match by app and order number and every sum happen here, and the results go to the out folder. Why a script and not n8n: n8n's Execute Command node is disabled by default from n8n 2.0, and with n8n in Docker a command runs inside the n8n container, which has no DuckDB. Run the script by hand or with the computer's own task scheduler. If n8n should pick up the results, save them where its Read/Write Files from Disk node may look (from n8n 2.0 that's ~/.n8n-files unless N8N_RESTRICT_FILE_ACCESS_TO says otherwise).
4. **Explain the fees (n8n → Claude).** n8n sends only out/fee_lines.csv, the app's own fee notes the owner pasted in once, and out/unmatched.csv with nearby ticket numbers, to Claude (a small model such as Claude Haiku, on the restaurant's own paid account; n8n has an Anthropic node) with matching-prompt.md. Only the owner's written OK lets real fee lines go to Claude. Flagged fees and suggested matches go to the owner.
5. **Confirm (the owner).** The owner confirms or rejects each suggested match. Confirmed matches go into a small fixes file, and the script runs DuckDB again, so the sums always come from the query.
6. **Report (Evidence, or a plain page).** report-template.md filled from the out folder: kept from every $100 of sales per app, the fee lines in plain words, losing dishes and order sizes, the checks, and a draft offer for regulars. Self-host it on the restaurant's own computer or send it as a file; never publish a restaurant's sales on a public page.
7. **Draft, never sent.** n8n emails the report to the owner as a draft (for example Gmail's Draft → Create). The offer to regulars is for the counter, the menu and the restaurant's own website or phone line; it never uses any app's customer details. The owner checks each app's terms first.
8. **The owner decides.** Any price, menu or offer change is the owner's call, approved in writing. Nothing changes by itself.
9. **Off switch.** Deactivate the n8n workflow and stop the script; the files stay on the restaurant's computer. Write this in the hand-over document.

Monthly (the retainer): run the report, check a sample of matches against the till, update the column names when an app changes its file, and fix the steps when the till, email or n8n changes.
```
