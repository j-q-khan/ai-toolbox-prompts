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
