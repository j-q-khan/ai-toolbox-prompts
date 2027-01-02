```text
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
