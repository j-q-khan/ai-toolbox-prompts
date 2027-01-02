```text
DECISION SHEET: STOP OR GROW?
One sitting, once every three months. Do the parts in order. Hannah and her numbers are made up.

1. YOUR LINE (write it before you work anything out)
The lowest ceiling I'd carry on for:  _______ customers      Date I wrote it: ____________
No line yet? One way to get one:
  (your bills for the app a month + what your own time has to bring in a month)
  / (price - cost per customer), rounded up.
  Example, not Hannah's: ($60 + $480) / ($30 - $3) = 540 / 27 = 20 customers.
Don't move it after you've seen part 5.       Hannah's line: 100. She wrote it in her plan, before these numbers.

What your plan said (from your one-page plan, or your best guess if you've never written one)
  Customers joining a month / share who leave a month = the most customers the plan can hold.
  Mine: _____ / _____ = _____                 Hannah: 6 / 0.05 (that's 5%) = 120.
  Haven't got three months of customers yet? This is all you can do today: part 4 says why.

2. WHO COUNTS
Customer      Pays you every month. Leave out free trials, pilots and people who pay yearly.
Joined        Their first payment was this month.
Left          Their subscription ended this month, for any reason.
Failed card   A kind of Left: the payment failed and the subscription ended because of it.
              The card failed but they paid in the end? They never left.
Don't know why they left? Count them as "chose to go".

3. THE LAST THREE FULL MONTHS
             Customers at    Joined    Left, for      Of those,      Customers at
             the start                 any reason     failed card    the end
Month ____   ____________    ______    __________     ___________    ____________
Month ____   ____________    ______    __________     ___________    ____________
Month ____   ____________    ______    __________     ___________    ____________
Add up       STARTS ____     JOINED __ LEFT ____      FAILED ____    (don't add these)
Check each line: start + joined - left = end.

Hannah
Month 4      21              6         1              0              26
Month 5      26              5         2              1              29
Month 6      29              6         2              1              33
Add up       STARTS 76       JOINED 17 LEFT 5         FAILED 2

4. IS THERE ENOUGH TO DECIDE? (take the first one that fits, and stop there)
A. You don't have three full months yet, or the first of them started with fewer than 10
   customers.
   Answer: TOO EARLY. Don't kill it or build on this. Look for customers, and fill in a new
   sheet three months from now.
   Did a sheet from at least three months ago say TOO EARLY as well, and do you have fewer than
   10 customers today? Then the answer is STOP BUILDING.
   The trouble is finding customers, and this sum can't fix that. Go to part 7.
B. JOINED is 0.
   Answer: STOP BUILDING. With nobody joining, your ceiling is 0, even if nobody leaves.
   Go to part 7.
C. LEFT is 0.
   Answer: NO CEILING YET. There's nothing to divide by. Carry on as you are, without any big
   new spending, and fill in a new sheet next month with the newest three months.
   (The 5% in your plan was a guess to make the sum work. Don't decide anything on it.)
D. None of these fit. Go to part 5.
Only ever sell to a handful of customers at a high price? This sheet won't suit you.

Hannah: A no, she started month 4 with 21. B no, 17 joined. C no, 5 left. So D.

5. YOUR CEILING, TWICE
Sum 1, everybody who left:
  JOINED x STARTS / LEFT / 3                         ____ x ____ / ____ / 3 = ______
Sum 2, only the people who chose to go (LEFT - FAILED):
  JOINED x STARTS / (LEFT - FAILED) / 3              ____ x ____ / ____ / 3 = ______
Round to the nearest whole number, and only at the end.
FAILED is 0?             Both sums are the same. Skip sum 2.
Every leaver was a failed card? Sum 2 can't be done. Write OVER in its box.

Hannah
  Sum 1:  17 x 76 / 5 / 3 = 86
  Sum 2:  17 x 76 / 3 / 3 = 144 (143.6)

It's the same sum as in the video: joined a month / share who leave a month.
  17 / 3 = about 5.7 a month.   5 / 76 = about 6.6% a month.   5.7 / 6.6% = about 86.
  For sum 2, rounding halfway (5.7 / 3.9%) gives 146. That's why you only round at the end.

6. THE RULE (one answer only)
Did my last sheet say FAILED CARDS FIRST? Then ignore sum 2 this time. If three full months
haven't ended since that sheet, wait until they have: the old months would count twice.
Sum 1 is on or over my line                        BUILD FURTHER
Only sum 2 is on or over it (or it says OVER)      BUILD FURTHER, FAILED CARDS FIRST
Anything else                                      STOP BUILDING. Go to part 7.

If it's FAILED CARDS FIRST
[ ] Turn on failed-card emails. In Stripe: https://dashboard.stripe.com/revenue_recovery/emails
    "Send emails when card payments fail".
[ ] Buy no advertising until the next sheet.
[ ] Next sheet on: ____________ (after three more full months). On that one, sum 1 only:
    on or over the line, BUILD FURTHER. Under it, STOP BUILDING.

My answer: ______________________________      Today: ____________

Hannah: sum 1 is 86, under 100. Sum 2 is 144, over 100. So BUILD FURTHER, FAILED CARDS FIRST.
  Her failed-card emails were off. She turns them on, buys no advertising, and fills in a new
  sheet at the end of month 9. If sum 1 is under 100 then, she stops.
  144 is her best case: it only happens if every failed card gets fixed.

How sure is it? With 5 leavers out of 76, the true share could be anywhere from about 2% to 15%
a month. So it's a hint, and that's why she counts again.

Why not one month? Hannah's months alone: month 4, 6 x 21 / 1 = 126. Month 5, 5 x 26 / 2 = 65.
Month 6, 6 x 29 / 2 = 87. (One month, so you don't divide by 3.)

7. FOUR EXITS (only if the answer is STOP BUILDING: take the first one that fits)
Does it pay its bills?  customers now x (price - cost per customer) = $ _______ a month.
                        Is that more than your monthly bills for the app?   yes / no
1. KEEP IT SMALL   It pays its bills, and I don't mind running it.
   First step: one day a week for support, and nothing new.
2. SELL IT         It pays its bills, and I don't want to run it.
   First step: ask your payment company whether saved cards can move to the buyer's company.
   Stripe can send them to an approved payment company. It doesn't send the subscriptions or
   payment history, and cards saved with its Link button are left out:
   https://docs.stripe.com/get-started/data-migrations/pan-export
   Give it an end date. No buyer by then? Look at 3, then 4.
3. OPEN-SOURCE IT  It can't pay its bills (or nobody bought it), people like it, and the code is
                   mine to share.
   First step: have your builder take out every password, key and customer file, in the old
   saved versions too, and change any key that was ever in there. Then pick a license.
   The copy you run still gets shut down, so use the closing checklist as well.
4. SHUT IT DOWN    None of those.
   First step: the list of services in closing-checklist.md.
Hannah isn't here. She didn't get STOP BUILDING.

8. WHO LEFT, AND WHY (the no-code way: one line for each person, no names)
Joined in    Left in      Failed card or chose to go    What they told me
_________    _________    __________________________    ________________________________
Ask one question by email or with a one-question form, such as Tally's (https://tally.so/):
"What made you leave?" Don't make anybody answer it before they can cancel.
Hannah's five from months 4 to 6. She asked the three who chose to go. Their answers are made up:
Month 1      Month 4      Chose to go                   "We stopped selling to cafes."
Month 1      Month 5      Failed card                   (didn't choose)
Month 2      Month 5      Chose to go                   "I only change prices twice a year."
Month 3      Month 6      Failed card                   (didn't choose)
Month 4      Month 6      Chose to go                   "Typing it in was quicker."

WHAT HAPPENED TO THE PLAN'S FIVE NUMBERS
                          Hannah planned       End of month 6
1. Price a month          $19                  $19
2. Cost per customer      $1.07, a guess       not rechecked here: it doesn't change the ceiling
3. New customers a month  6                    about 5.7
4. Share who leave        5%, a guess          about 6.6%
5. The day to check       end of month 6       done
Ceiling                   6 / 0.05 = 120       86
Her pilot with the five-shop group is left out. It's one big customer, counted on its own.

Stripe's screens change, so if a name has moved, search its settings for "failed".
Checked January 2, 2027.
```
