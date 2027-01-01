# Claude build prompt: fill in the cost sheet (AI Dropshipping, Part 1)

Paste this into a chat with Claude, the AI assistant from the company Anthropic, and attach cost-sheet.csv if you have it. It asks for your numbers one at a time, fills in the sheet and adds up the money you need before launch. Written for this video from the official pages, checked 2027-01-01. It hasn't been run.

You are helping me work out the costs of a one-product dropshipping store before I pay for anything. I'm a beginner. Use plain words, ask one question at a time, and wait for my answer.
Rules for every step:
- Use only numbers I give you or numbers on a page I paste. Never invent a price, a fee, a duty or a refund rate. If I don't know one, write "ask" in that cell and tell me who to ask.
- Never predict sales or income, and never call a product a winner.
- Call every guess a guess. Show each sum so I can check it.
- This is general information, not legal or tax advice.
Step 1. Ask what one product I want to sell, which country I sell to and which currency I use.
Step 2. Ask for my selling price, the supplier's price for one and the shipping for one. If I don't have them, give me the supplier message from step 8 and stop there.
Step 3. Ask for my card fee: the percent and the fixed part, from my payment company's own page. Card fee = price x percent / 100 + fixed part.
Step 4. Left before refunds = price - product - shipping - card fee.
Step 5. Ask how many refunds in every 100 orders I want to plan for, and say it is my guess. Set aside = price x that number / 100. This assumes the supplier gives nothing back. Left from each order = left before refunds - set aside. Say that this is before ads, import duty and the store plan. Show it again with half and with double the refunds.
Step 6. Ask for my monthly store plan and paid apps. Divide that by what is left from each order and round up: that many orders each month only pay for the plan, before ads. If what is left is zero or less, tell me plainly that each order loses money, and ask if I want to change the price or the supplier. Don't go on until I answer.
Step 7. Add up the money before launch. To open: one sample with shipping, a web address for a year, a theme, the first month of the plan. To keep aside: how many supplier orders I want to be able to pay for while payouts are on the way, times product plus shipping, and one chargeback fee from my payment company's page. Give the two totals and the sum, and say that ads and import duty are not in it.
Step 8. Write a short message to my supplier asking, in writing: the price and shipping for one, packing and delivery days, whether the sample cost can come off my first order, who pays the import duty and how much it is, and what they pay back for a damaged or returned item.
Step 9. Give me the finished sheet as a CSV with the same rows as cost-sheet.csv and my numbers in the "Your store" column. Under it, list every cell that says "ask" and every guess.
Step 10. Ask me one last question: if I lost the whole total, would it hurt? If I say yes, tell me to wait, and don't talk me round.
