# Full code: SaaS Pricing: What to Charge, and What Each User Costs You

Two files from this video: the price sheet and the prompts.

### price-sheet.md
```
PRICE SHEET: WHAT TO CHARGE, AND WHAT EACH CUSTOMER COSTS YOU
One page, four boxes. Works for any app people pay for every month.
Prices checked January 2, 2027. Check them again before you launch.

THE FOUR BOXES                                         Yours        Hannah (made up)
1. Your price, a month                                 $ _______    $19
2. Card fee on that price                              $ _______    $0.98
3. Uses a month, for an ordinary customer              _______      60 photos
4. AI cost of one use                                  $ _______    $0.0015

A. CARD FEE (box 2)
   Price x percent + fixed fee.
   Stripe, U.S. cards: 2.9% + $0.30, plus 0.7% for subscriptions. So price x 0.036 + 0.30.
   $9: $0.62 (6.9%)   $19: $0.98 (5.2%)   $29: $1.34 (4.6%)
   Outside the U.S. it's different: open https://stripe.com/pricing for your country.

B. AI COST OF ONE USE (box 4)
   You pay per token, a small piece of text or picture. Prices are per million tokens.
   (tokens in x price in + tokens out x price out) / 1,000,000
   Does one use set off two jobs, like a photo and then a note? Work out each and add them.
   Get your own counts: run one real file, and look for "usage" in the reply your app gets.
   Claude's reply shows input_tokens and output_tokens. Ask your builder to save both.
   No counts yet? Start with 7,000 in and 1,500 out for a photo job. It's our guess.

   Per million tokens      In       Out      One photo at 7,000 in, 1,500 out
   Claude Haiku 5.5        $0.10    $0.50    $0.00145   (small)
   Claude Sonnet 5.6       $2.00    $10.00   $0.029     (mid-sized)
   Claude Opus 5.6         $4.00    $20.00   $0.058     (large)

   Look up another model in LiteLLM's price list. Open the page and search for the name
   with its quotation marks and colon, like "claude-haiku-5-5":
   https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json
   It's a very long page, so use a computer. Find the lines named exactly
   "input_cost_per_token" and "output_cost_per_token". Skip the longer names around them,
   such as the ones ending in "batches": those are other prices. Multiply by 1,000,000.
   1e-07 means 0.0000001, so $0.10 per million. The list isn't the maker's own, so check
   the maker's page too. Only look at the page. Don't install LiteLLM for this.

C. WHAT ONE CUSTOMER COSTS
   Box 2 + (box 3 x box 4) = $ _______ a month
   Hannah, small model: $0.98 + $0.09 = $1.07. Mid-sized model: $0.98 + $1.79 = $2.77.
   (Her app also writes about 10 short notes a month, so her AI figures include those.)
   Her heaviest, 900 photos and 200 notes: $1.36 small, $27.10 mid-sized, $54.20 large.
   Left out: hosting, support time, tax, and retries, when the AI does a job again.
   When does the AI cost more than the card fee? Box 2 / box 4 = about _______ uses a month.

D. WHICH MODEL? Check before you trust the small one
   Put 20 of your own files through it. Compare each answer with the right one by hand.
   Wrong answers: ____ of 20. Too many for your customers? Put the next model up in box 4.

E. WHAT TO CHARGE (our rules of thumb)
   What the problem costs them: hours a month ____ x what an hour is worth $____ = $ _______
   plus anything they pay for it now $ _______
   Stay well under that. Half or less is a good place to start.
   Rival 1: ______________ $ ____   leaves out: ______________________
   Rival 2: ______________ $ ____   leaves out: ______________________
   Near a rival's price? Say in one sentence what you do that it leaves out.
   Your price: $ _______
   Nobody hesitates? Offer the next ten people a higher price, and keep your word to the first.

F. THE CAP: HOW MUCH ONE CUSTOMER CAN USE
   Your heaviest user: _______ uses a month. Your ordinary one: _______
   Cap: _______ (in something they count, like photos or pages, never tokens)
   [ ] It's at least twice an ordinary customer.
   [ ] Price - card fee - (cap x box 4 on the NEXT model up) is still above zero: $ _______
   Hannah: cap 200 photos, with about 40 notes, on the mid-sized model.
   $19 - $0.98 - $6.00 = $12.02. Passes.
   Her worst guess, longer bills and longer answers: $6.00 becomes $14.28. Still passes.
   On the large model it's $12.00, which passes, but her worst guess is $28.56. That fails.
   So if she ever needs the large model, she has to lower the cap or raise the price.
   Above the cap: a deal of its own, priced with this sheet.
   Warn people at 80% of the cap. Hannah: 160 of 200 photos.
   Show the cap next to the price before anyone pays. Already sold some without one?
   Keep your word to those people.
   Early sign of trouble: one customer uses more than the next ten together.

G. YEARLY BILLING
   Twelve payments of $19: $228, fees $11.81, leaves $216.19
   One payment of $190:    $190, fees  $7.14, leaves $182.86
   So it's cash up front, and one charge that can fail instead of twelve. It isn't extra money:
   $190 is ten months' price, and it leaves $33.33 less than twelve monthly payments.
   You still owe a year of service, so keep enough back for twelve months of AI and hosting.
   Decide what you'll refund if someone leaves early, and say so before they pay.

H. SALES TAX
   The card fee in box 2 doesn't cover it. You may have to add it, collect it and pay it in,
   and the rules depend on where you and your customers are. Ask an accountant or tax office.
   Or use a "merchant of record", a company that becomes the legal seller and handles it.
   Paddle is one. It was 5% + $0.50, so $1.45 on $19, in place of the $0.98, not on top.

EACH MONTH: check the model's price and your heaviest user. Date: __________

Hannah, her app Breadflag and her figures are made up. They aren't typical.
AI costs are our own sums from published prices, not a bill.
```

### prompts.md
```
1. FILL IN THE PRICE SHEET (thin notes are fine: leave a bracket blank if you don't know)
Fill in a price sheet for my app.
What it does and who pays: [one sentence]. One use is: [one photo, page or report].
Uses a month, ordinary customer: [number]. Heaviest customer: [number].
Price I'm thinking of: [$].
What the problem costs them now: [hours, what an hour is worth, tools they pay for].
Rivals and prices: [list]. My model and token counts, if I know them: [paste].
Use my numbers only. Where one is missing, use the guesses below, mark it GUESS and carry on.
Show every sum.
Rates, January 2, 2027: Stripe, U.S. cards: price x 0.036 + $0.30.
Per million tokens, in and out: Claude Haiku 5.5 $0.10 and $0.50, Sonnet 5.6 $2 and $10,
Opus 5.6 $4 and $20. Guess for one photo job: 7,000 tokens in, 1,500 out.
Short text job: 1,000 in, 300 out. No usage yet? Show 20, 60 and 900 uses a month.
Outside the U.S., or another model? Use these, mark them GUESS, and ask me for the real rate.
No price? Suggest half or less of what the problem costs. If I don't know that cost,
tell me what to ask my customers.
Cost of one use: (tokens in x price in + tokens out x price out) / 1,000,000.
Give me: what an ordinary customer costs on each model; whether the card fee or the AI is
bigger; what my heaviest customer costs; whether my price is half or less of what the
problem costs; and a cap in my customer's own unit, at least twice ordinary use, where my
price, less the card fee, still covers the next model up (or mine, if it's the largest).
If no cap passes, say so and what to change. Warn at 80% of the cap.
List what's left out: hosting, support time, tax and retries.
Don't tell me the small model is good enough: remind me to check it on 20 of my own files.

2. ASK YOUR CODING TOOL TO COUNT WHAT EACH CUSTOMER USES
My app calls an AI model. For every call, save these in my database: the date, the
customer's ID, which job it was, the model's name, and the input and output token counts
from the "usage" part of the reply. Don't save the file, the prompt or the answer in this log.
Then make one private page for me that lists, for this month, each customer's uses and tokens,
heaviest first. At the top, show whether the first customer used more than the next ten together.
Explain what you changed in plain words, and ask me before you change anything else.

3. THE MESSAGE BEFORE THE CAP
Write the message my app sends when a customer reaches 80% of their monthly cap.
The app: [name]. The cap: [200 photos]. They've used: [160]. It starts again on: [date].
What happens at the cap: [it stops until then / they can ask for more].
Under 50 words, friendly, no pressure. Say how much is left, and how to reach me.

ALREADY USING STRIPE?
Stripe can send your app an alert when a customer passes a number you choose. It was a public
preview when checked, and your builder has to send Stripe each use first. Its one-time alert
goes off once for each customer, ever, so it isn't a monthly warning.
https://docs.stripe.com/billing/subscriptions/usage-based/alerts
```
