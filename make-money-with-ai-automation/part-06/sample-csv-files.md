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
