# Full code: AI Dropshipping for Beginners: How to Start Step by Step, and the Costs to Plan For

Three files from this video: the cost sheet, the message for your supplier, and what to type into the calculator. The sheet is a CSV, which opens in Excel or Google Sheets. Fill in the "Your store" column and the results appear.

### cost-sheet.csv
```
Line,Tidewell (made-up example),Your store,Where the number comes from
PART 1: ONE ORDER,,,
Selling price,34.00,,You choose it
Supplier's price for one,9.00,,Ask the supplier
Supplier's shipping for one,5.00,,Ask the supplier. If you pay the import duty add it here
Card fee: percent,2.9,,Shopify Basic online in the U.S. was 2.9 percent plus 30 cents on January 1 2027. Check yours
Card fee: fixed part,0.30,,Same page as the line above
Card fee on this order,"=ROUND(B3*B6/100+B7,2)","=IF(C3="""","""",ROUND(C3*C6/100+C7,2))",Worked out for you
Left before refunds,"=ROUND(B3-B4-B5-B8,2)","=IF(C3="""","""",ROUND(C3-C4-C5-C8,2))",Worked out for you
Refunds in every 100 orders,10,,A planning guess and not a statistic. Try 5 and 20 as well
Set aside for refunds,"=ROUND(B3*B10/100,2)","=IF(C3="""","""",ROUND(C3*C10/100,2))",The full price times your guess. Assumes the supplier gives nothing back
Left from each order before ads and duty and the store plan,"=ROUND(B9-B11,2)","=IF(C3="""","""",ROUND(C9-C11,2))",Worked out for you
PART 2: EACH MONTH,,,
Store plan for one month,39.00,,Shopify Basic billed monthly was 39 dollars on January 1 2027. Add any paid apps here
Orders that only pay for the plan,"=IF(MAX(B12,0)=0,""Loses money"",ROUNDUP(B14/B12,0))","=IF(C3="""","""",IF(MAX(C12,0)=0,""Loses money"",ROUNDUP(C14/C12,0)))",Before ads
PART 3: BEFORE THE FIRST ORDER,,,
One sample with shipping,14.00,,Ask for it to come off your first order
Web address for one year,16.00,,A .com was around 16 dollars a year in Shopify's guide. Renewal can differ
Theme,0.00,,Shopify's Theme Store has free ones
First month of the store plan,=B14,"=IF(C14="""","""",C14)",From the line above
Money to open,"=SUM(B17:B20)","=IF(C3="""","""",SUM(C17:C20))",Worked out for you
Supplier orders you can pay for while payouts are on the way,10,,Your choice
Cash for those orders,"=ROUND(B22*(B4+B5),2)","=IF(C3="""","""",ROUND(C22*(C4+C5),2))",Worked out for you
One chargeback fee,15.00,,Shopify's U.S. fee on January 1 2027. The disputed sale is taken back as well
Money to keep aside,"=ROUND(B23+B24,2)","=IF(C3="""","""",ROUND(C23+C24,2))",Worked out for you
Total before ads and duty,"=ROUND(B21+B25,2)","=IF(C3="""","""",ROUND(C21+C25,2))",Worked out for you
PART 4: GET AN ANSWER BEFORE YOU PAY,,,
Import duty and who pays it,Ask the supplier in writing,,Not in the total above
Money for ads,Your number,,Not in the total above
```

### supplier-message.md
```
Hello,

I'm opening a small online store and I'd like to sell your [product name]. Before I list it, could you answer these in writing?

1. What is the price for one unit, and the shipping cost for one unit to [country]?
2. How many days do you need to pack an order, and how many days is delivery after that?
3. Can I order one sample now, and would you take the cost of that sample off my first order?
4. Who pays the import duty on each parcel, you, me or the customer, and how much is it on this product?
5. If an item arrives damaged or the customer sends it back, what do you refund me, and who pays for the return shipping?
6. How will you tell me if it goes out of stock or the price changes?

Thank you,
[your name]
```

### calculator-entries.md
```
What to type into calculator.html from https://github.com/ecomhelpclub-byte/dropshipping-skills
Made-up Tidewell numbers. Swap in your own. Worked out from the calculator's published formula, not run.

Placed: 100
Shipped: 100
Delivered: 95 (five in every hundred never arrive; 100 if none go missing)
Returned: 10 (our planning guess)
Recovered: 0 (the supplier gives nothing back)
Selling price: 34
Landed unit cost: 9
Outbound / shipped: 5
Reverse / failed or returned: 0 (type a number if you pay return shipping)
Other fees (total): 129 (100 card fees of 1.29)
Ad spend (total): 0

Look at "Break-even CPA". It is what is left per order before any ads, so spending that much on ads per order leaves nothing.
Delivered 100 gives 15.31, the same as the cost sheet. Delivered 95 gives 13.61.
It leaves out your monthly store plan, setup costs and tax. The cost sheet covers the plan and setup costs.
```
