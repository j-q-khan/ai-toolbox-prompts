```text
PRICE SHEET: WHAT TO CHARGE, AND WHAT EACH CUSTOMER COSTS YOU
Four boxes, then one cap. Works for any app people pay for every month.
First sitting: the four boxes, then C, E and F. Do D before you trust the small model.
G is only for yearly billing. Read H before you take a payment.
Prices checked January 2, 2027. Check them again before you launch.
No price yet? Do E first. No customers yet? Guess 60 uses a month for
an ordinary one and 15 times yours for the heaviest. Write GUESS beside each guess.

THE FOUR BOXES                                         Yours        Hannah (made up)
1. Your price, a month                                 $ _______    $19
2. Card fee on that price                              $ _______    $0.98
3. Uses a month, for an ordinary customer              _______      60 photos
4. AI cost of one use                                  $ _______    $0.00145, small model

A. CARD FEE (box 2)
   Price x percent + fixed fee.
   Stripe, U.S. cards: 2.9% + $0.30, plus 0.7% for subscriptions. So price x 0.036 + 0.30.
   $9: $0.62 (6.9%)   $19: $0.98 (5.2%)   $29: $1.34 (4.6%)
   Outside the U.S. it's different: open https://stripe.com/pricing for your country.
   Only sell by the year? Work out the fee on the yearly price, then divide both by 12.
   $190 a year: $15.83 in box 1, and $7.14 / 12 = $0.60 in box 2.
   Free plan or free trial? No payment, so no card fee. The AI still costs you.

B. AI COST OF ONE USE (box 4)
   You pay per token, a small piece of text or picture. Prices are per million tokens.
   (tokens in x price in + tokens out x price out) / 1,000,000
   Your app makes no AI calls? Box 4 is $0. Skip the rest of B, D and the cap sums in F.
   Two jobs, like reading a photo and writing a note? Work out the cost of each. Put the one
   your customer counts in box 4, and add the other in C.
   Get your own counts: run one real file, and look for "usage" in the reply your app gets.
   Claude's reply shows input_tokens and output_tokens. Ask your builder to save both.
   No counts yet? Our guesses: 7,000 in and 1,500 out for a photo or page,
   1,000 in and 300 out for a short text job, like a message or a note.

   Per million tokens                 In       Out      One photo   One short note
   Claude Haiku 5.5 (small)           $0.10    $0.50    $0.00145    $0.00025
   Claude Sonnet 5.6 (mid-sized)      $2.00    $10.00   $0.029      $0.005
   Claude Opus 5.6 (large)            $4.00    $20.00   $0.058      $0.01

   Look up another model in LiteLLM's price list. Open the page and search for the name
   with its quotation marks and colon, like "claude-haiku-5-5":
   https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json
   It's a very long page, so use a computer. Find the lines named exactly
   "input_cost_per_token" and "output_cost_per_token". Skip the longer names around them,
   such as the ones ending in "batches": those are other prices. Multiply by 1,000,000.
   1e-07 means 0.0000001, so $0.10 per million. The list isn't the maker's own, so check
   the maker's page too. Only look at the page. Don't install LiteLLM for this.

C. WHAT ONE CUSTOMER COSTS
   AI for a month: box 3 x box 4 = $ _______
   A second job? Add how many a month ____ x its cost $ ____ = $ _______
   Box 2 + all the AI = $ _______ a month
   Hannah, an ordinary bakery, 60 photos and 10 notes:
     small model      60 x $0.00145 + 10 x $0.00025 = $0.09. With the card fee: $1.07.
     mid-sized model  60 x $0.029 + 10 x $0.005 = $1.79. With the card fee: $2.77.
   Her heaviest, 900 photos and 200 notes, AI alone: $1.36 small, $27.10 mid-sized,
   $54.20 large. Add the $0.98 to each.
   An ordinary customer costs more than your price? Raise it, if it's still half or less in E.
   Or use a smaller model that passes D. Only your heaviest does? Set a cap in F.
   Left out: hosting, support time, tax, and retries, when the AI does a job again.

D. WHICH MODEL? Check before you trust the small one
   Put 20 of your own files through it. Compare each answer with the right one by hand.
   Wrong answers: ____ of 20. Too many for your customers? Put the next model up in box 4,
   then do C and F again.
   Hannah hasn't done this yet, so she plans for both: $1.07 and $2.77.

E. WHAT TO CHARGE (our rules of thumb)
   What the problem costs them: hours a month ____ x what an hour is worth $____ = $ _______
   plus anything they pay for it now $ _______
   Stay well under that. Half or less is a good place to start.
   Example sum, not a real bakery's cost: 2 hours x $20 = $40. Half is $20, so $19 fits.
   Hannah still has to put her own bakers' hours in here before she trusts her $19.
   Half of it won't cover what a customer costs you in C? Pick another buyer or problem.
   Rival 1: ______________ $ ____   leaves out: ______________________
   Rival 2: ______________ $ ____   leaves out: ______________________
   Hannah's: Tako, free for one bakery, and Ratatool, $29. Both scan bills. She didn't find
   a note to each cafe on either one's pages.
   Near a rival's price? Say in one sentence what you do that it leaves out.
   Your price: $ _______
   Nobody hesitates? Offer the next ten people a higher price, and keep your word to the first.

F. THE CAP: HOW MUCH ONE CUSTOMER CAN USE
   Your heaviest user: _______ uses a month. Your ordinary one: _______
   Cap: _______ (in something they count, like photos or pages, never tokens)
   Start at twice your ordinary customer. Go higher only while all three ticks hold.
   Work out the AI at the cap on the NEXT model up from yours, as in C. A second job goes up
   with the cap. Already on the largest? Use its own cost. The cap needs all three ticks:
   [ ] 1. It's at least twice an ordinary customer.
   [ ] 2. Price - card fee - AI at the cap is above zero: $ _______
   [ ] 3. It's still above zero on your worst guess: $ _______
          Use the counts from your longest file. None yet? 15,000 in and 4,000 out for a
          photo or page, 1,500 in and 400 out for a short text job. By the sum in B, a photo
          is then $0.0035 small, $0.07 mid-sized, $0.14 large; a note $0.00035, $0.007, $0.014.
   One fails? Lower the cap, but not below twice an ordinary customer. Still fails? In order:
     a. Raise the price, if it's still half or less of what the problem costs them (E).
     b. Your own model passed D? Do ticks 2 and 3 on your own model instead. Write down that
        moving to the next model will need a new price or a lower cap.
     c. Neither works? Use a smaller model that passes D, or pick another buyer or problem.
   Hannah: cap 200 photos. She allows one note for every five photos, so 40. She's on the small
   model, so the next one up is the mid-sized one.
     1. Twice 60 is 120, and 200 is more. Tick.
     2. 200 x $0.029 + 40 x $0.005 = $6.00. $19 - $0.98 - $6.00 = $12.02. Tick.
     3. Worst guess: 200 x $0.07 + 40 x $0.007 = $14.28. $19 - $0.98 - $14.28 = $3.74. Tick.
   If the small model fails her check in D, she moves to the mid-sized one, and the cap comes
   down: 200 photos on the large one would be $28.56 on the worst guess. She'd start again
   from 120.
   Free plan? There's no price to cover it, so set the cap by what you can afford to lose.
   Above the cap: a deal of its own, priced with this sheet.
   Warn people at 80% of the cap. Hannah: 160 of 200 photos.
   Show the cap next to the price before anyone pays. Already sold some without one?
   Keep your word to those people. Hannah's first ten joined before her cap, so it doesn't
   apply to them. None of the ten sends more than 200 photos.
   Early sign of trouble: one customer uses more than the next ten together.

G. YEARLY BILLING
   After fees, twelve payments of $19 leave $216.19, and one of $190 leaves $182.86.
   So it's cash up front, and one charge that can fail instead of twelve. It isn't extra money.
   You still owe a year of service, so keep enough back for twelve months of AI and hosting.
   Does the cap still hold? $182.86 / 12 = $15.24 a month. Hannah's $6.00 fits, and so does
   her worst guess of $14.28, with only $0.96 left.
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
