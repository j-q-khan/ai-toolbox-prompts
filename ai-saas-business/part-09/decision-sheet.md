```text
DECISION SHEET: STOP OR GROW?
Fill in the boxes from top to bottom. The first answer that fits is yours: write it in part 9,
and skip the parts in between, unless it sends you to part 7. Stuck on a box? decision-notes.md has
the same part numbers. Hannah and her numbers are made up.

1. YOUR TWO NUMBERS AND YOUR LINE             Mine                 Hannah
Join each month:                              ________             6
Share who leave:                              ________ %           5%, a guess
Price a month                                 $ ______             $19
Cost per customer a month                     $ ______             $1.07
My bills for the app a month                  $ ______             $20, hosting
The lowest ceiling I'd carry on for:          ________ customers   100
Date I wrote it:                              ________             end of month 2, in her plan
Ceiling = join / share who leave              ___ / ___ = ____     6 / 0.05 = 120  (5% is 0.05)
All six come from your one-page plan, which calls the last one MY STOP LINE. Guesses are fine: part 3
replaces the top two.
No line yet? (bills + what your time has to bring in a month) / (price - cost), rounded up.
Is the price lower than the cost, or the same? Go straight to part 4, answer A.
Write your line before you start part 3, and don't move it afterwards.

2. WHO COUNTS
Customer      Pays you every month. Leave out free trials, pilots and people who pay yearly.
              Do most of your customers pay yearly? Stop here, and use the notes, part 2.
Joined        Their first payment was this month.
Left          Their subscription ended this month, for any reason.
Failed card   One of those who left, because the payment failed. Paid in the end? They never left.
Don't know why they left? They "chose to go".

3. THE LAST THREE FULL MONTHS
             Start      Joined     Left, for      Of those,       End
                                   any reason     failed card
Month ____   ______     ______     __________     ___________     ______
Month ____   ______     ______     __________     ___________     ______
Month ____   ______     ______     __________     ___________     ______
Add up       ______     ______     __________     ___________     (not this one)
             STARTS     JOINED     LEFT           FAILED
Her month 4  21         6          1              0               26
Her month 5  26         5          2              1               29
Her month 6  29         6          2              1               33
Add up       76         17         5              2
Check: start + joined - left = end, and that's the next month's start. Failed is never more than left.
Always use three months, even if your plan used one: a single month is too few people to stop on.
If the two disagree, follow this sheet.

4. BEFORE THE SUMS (take the first one that fits)
My last sheet's answer: ______________________   Its date: ____________   (first sheet? Write none)
A. My price isn't higher than my cost per customer.
   PRICE FIRST. Every customer loses you money. Raise the price or cut the cost before anything
   else. New sheet: after three full months at the new numbers.
   You can't do either? STOP BUILDING. Go to part 7.
B. My last sheet said FAILED CARDS FIRST or PRICE FIRST, and three full months haven't ended since.
   WAIT. New sheet: when they have. Keep that older sheet: this one doesn't count as your last.
C. I don't have three full months yet, or the first one started with fewer than 10 customers.
   TOO EARLY. Look for customers, and don't decide yet. New sheet: three months from now.
   My last sheet said TOO EARLY too, at least three months ago, and I have fewer than 10
   customers today? STOP BUILDING. Go to part 7.
D. JOINED is 0.
   STOP BUILDING. With nobody new, the app can only shrink. Go to part 7.
E. LEFT is 0.
   NO CEILING YET. Carry on, with no big new spending. New sheet: next month.
F. None of these. Go to part 5.
Hannah: A no, $19 is more than $1.07. B no, it's her first sheet. C no, she started with 21.
D no, 17 joined. E no, 5 left. So F.

5. YOUR CEILING, TWICE (round to a whole number, only at the end)
Sum 1, everybody who left:    JOINED x STARTS / LEFT / 3
   Mine:   ____ x ____ / ____ / 3 = ______          Hannah: 17 x 76 / 5 / 3 = 86
Sum 2, only those who chose to go:    JOINED x STARTS / (LEFT - FAILED) / 3
   Mine:   ____ x ____ / ____ / 3 = ______          Hannah: 5 - 2 = 3, and 17 x 76 / 3 / 3 = 144
FAILED is 0? Skip sum 2: it's the same.    Everybody who left had a failed card? Write OVER in sum 2.

6. THE RULE (compare the rounded numbers with your line, and take the first that fits)
My last sheet said FAILED CARDS FIRST? Cross out sum 2: it doesn't count this time.
Sum 1 is on or over my line                     BUILD FURTHER. Work on the reason part 8 shows most.
                                                New sheet: in three months.
Only sum 2 is on or over it, or it says OVER    BUILD FURTHER, FAILED CARDS FIRST
Anything else                                   STOP BUILDING. Go to part 7.
Hannah: sum 1 is 86, under 100. Sum 2 is 144, over it. So BUILD FURTHER, FAILED CARDS FIRST.

If it's FAILED CARDS FIRST:
[ ] Turn on "Send emails when card payments fail". In Stripe:
    https://dashboard.stripe.com/revenue_recovery/emails
[ ] Buy no advertising until the next sheet.
[ ] New sheet: after three more full months. Only sum 1 counts on that one.

7. FOUR EXITS (only for STOP BUILDING: take the first one that fits)
There's no shame in stopping, and two of these four keep the app running.
Does it pay its bills? Customers now x (price - cost) = more than my bills for the app?
   Mine:   ____ x ($____ - $____) = $______ a month.   My bills: $______   yes / no
   Hannah, for practice only:  33 x ($19 - $1.07) = $591.69 a month.  Her bills: $20.  Yes.
1. KEEP IT SMALL    It pays its bills, and I don't mind running it.
   First step: one day a week for support, and nothing new.
2. SELL IT          It pays its bills, and I don't want to run it.
   First step: ask your payment company if saved cards can move to the buyer's. Stripe's rules:
   https://docs.stripe.com/get-started/data-migrations/pan-export
   Before any customer data moves, tell customers who gets it.
   No buyer by ____________ (pick a date)? Look at 3, then 4.
3. OPEN-SOURCE IT   It can't pay its bills, or nobody bought it. People like it, and the code is mine.
   First step: your builder takes out every password, key and customer file.
   You still close the copy you run, so use closing-checklist.md too.
4. SHUT IT DOWN     None of those.
   First step: part 1 of closing-checklist.md, the list of services.

8. WHO LEFT, AND WHY (one line for each person, no names)
Joined in    Left in      Failed card or chose to go    What they told me
_________    _________    __________________________    ________________________________
_________    _________    __________________________    ________________________________
Ask one question, by email or a one-question form: "What made you leave?"
Hannah's five:
Month 1      Month 4      Chose to go                   "We stopped selling to cafes."
Month 1      Month 5      Failed card                   (didn't choose)
Month 2      Month 5      Chose to go                   "I only change prices twice a year."
Month 3      Month 6      Failed card                   (didn't choose)
Month 4      Month 6      Chose to go                   "Typing it in was quicker."

9. MY ANSWER (keep this page: your next sheet asks for it)
My answer: ______________________________   My exit, if I'm stopping: ____________________
Today: ____________                         New sheet on: ____________
Hannah: BUILD FURTHER, FAILED CARDS FIRST. No exit. Today: end of month 6. New sheet on: end of month 9.
If sum 1 is under 100 then, she stops.
[ ] Whatever the answer: fill in part 8, and part 1 of closing-checklist.md.

The rule is our advice, and the answer is a hint from small numbers. Checked January 2, 2027.
```
