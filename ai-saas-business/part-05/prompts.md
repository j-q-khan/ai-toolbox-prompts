```text
1. FILL IN THE PRICE SHEET (thin notes are fine: leave a bracket blank if you don't know)
Fill in a price sheet for my app.
What it does, who pays: [one sentence]. One use is: [one photo, page or report].
Uses a month, ordinary customer: [number]. Heaviest: [number].
My price: [$ a month or year].
What the problem costs them now: [hours, hourly worth, tools paid for].
Rivals and prices: [list]. My model and token counts: [paste].
My notes: [paste].
App or use blank? Ask me first. Number missing? Use the guesses below, mark it GUESS and carry on. Show every sum.
Rates, January 2, 2027: Stripe, U.S. cards: price x 0.036 + $0.30.
Per million tokens, in and out: Claude Haiku 5.5 $0.10 and $0.50, Sonnet 5.6 $2 and $10,
Opus 5.6 $4 and $20.
Guesses: a photo or page is 7,000 tokens in, 1,500 out (worst 15,000, 4,000).
A short text job is 1,000 in, 300 out (worst 1,500, 400).
Ordinary use 60 a month, heaviest 15 times ordinary. Model: Haiku 5.5.
Outside the U.S., or another model? Use these as GUESS and ask me for the real rate.
No price? Suggest half or less of what the problem costs. Cost unknown? Use $19 as my price, and tell me
what to ask customers.
Yearly price? Divide it and its fee by 12. Free plan: no card fee; cap what I can lose.
No AI: skip models and cap.
Cost of one use: (tokens in x price in + tokens out x price out) / 1,000,000.
Two jobs, like a photo and a note? Add up each one's month.
Give me: price, card fee, uses, AI cost of one use; what an ordinary customer costs on each
model, and whether the card fee or the AI is bigger; what my heaviest costs; whether my price
is half or less of the problem's cost; and a cap in my customer's own unit, at least twice
ordinary use, where my price, less the card fee, still covers the next model up (or mine, if
it's the largest), even at the worst counts.
None passes? Say what to change, price still half or less. Warn at 80% of the cap.
List what's left out: hosting, support, tax, retries.
Don't say the small model is good enough: remind me to check it on 20 of my own files.

2. ASK YOUR CODING TOOL TO COUNT WHAT EACH CUSTOMER USES
My app calls an AI model. For every call, save these in my database: the date, the
customer's ID, which job it was, the model's name, and the input and output token counts
from the "usage" part of the reply. Don't save the file, the prompt or the answer in this log.
One use is [one photo]: count those, not every call. A retry isn't a new use, but save its tokens.
Then make one private page for me that lists, for this month, each customer's uses and tokens,
heaviest first. At the top, show whether the first customer used more than the next ten together.
Fewer than eleven customers? Write "too few to tell" there instead.
If I left the bracket as it is, ask me what one use is before you start.
Explain what you changed in plain words, and ask me before you change anything else.

3. THE MESSAGE BEFORE THE CAP
Write the message my app sends when a customer reaches 80% of their monthly cap.
The app: [name]. The cap: [200 photos]. They've used: [160]. It starts again on: [date].
What happens at the cap: [it stops until then / they can ask for more].
To ask for more: [reply to this message].
The brackets hold examples. If I left one as it is, ask me whether it's right before you write.
Under 50 words, friendly, no pressure. Say how much is left, what happens at the cap, and how
to ask for more.

ALREADY USING STRIPE?
Stripe can send your app an alert when a customer passes a number you choose. It was a public
preview when checked, and your builder has to send Stripe each use first. Its one-time alert
goes off once for each customer, ever, so it isn't a monthly warning.
https://docs.stripe.com/billing/subscriptions/usage-based/alerts
```
