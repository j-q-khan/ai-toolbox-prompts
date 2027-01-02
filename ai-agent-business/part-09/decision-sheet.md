```text
KILL, NARROW OR BUILD: ONE-PAGE DECISION SHEET
Fill in the targets before a trial starts and the results when it ends.
Sources checked January 1, 2027. Nothing here promises income.
On GitHub, use "Download raw file" and open it in a text editor, or copy
this sheet from CODE.md. On the formatted page, lines can run together.

The agent's job, in one sentence: ________________________________________
Client: ____________________   Trial: ____ weeks, about ____ requests

1. AFTER LAUNCH: THE NUMBER THAT STOPS NEW FEATURES (agree it early)
What counts as a mistake: ________________________________________________
Mistakes we accept in any four weeks: ____
  Not sure? Ask the client what one mistake costs them.
  No client yet? Write your own guess, mark it GUESS, and agree the real
  number before you launch.
  To count: once a week, add up the mistakes in the last 28 days.
One more than that: no new features until we're back inside the number.
Still allowed: urgent fixes, security fixes, finding out what went wrong.
Who counts: ____________________   Counted every: ____________________
Agreed with the client on: ____________________
(The idea is called an error budget. Google's engineers publish an example:
https://sre.google/workbook/error-budget-policy/ )

2. THE TRIAL (same three measures as the exit sheet from Part 4)
| Measure                      | Target      | Result | Met? |
|------------------------------|-------------|--------|------|
| Finished without their staff | __ or more  |        |      |
| Mistakes                     | __ or fewer |        |      |
| My checking time, average    | __ or less  |        |      |
All three met: build.  One missed: narrow.  Two or three missed: stop.
No trial yet? Fill in the targets only. Practice runs don't count as results.
Keep a list of what went wrong: the date, what was asked, what the agent
did, what was right. No names. You'll need it for sections 3 and 4.

3. NARROW (once)
What did the misses have in common? ______________________________________
That kind of request now goes to: ________________________________________
How: ask your builder to make the agent check for that kind first, and pass
it to a person instead. Try made-up requests of both kinds before you rerun.
Nothing in common? Ask your builder for the cause before a second trial.
Missed on checking time? Look at what the slowest chats have in common.
Second trial, same targets: ____ / ____ / ____
All three met: build. Anything missed: stop. No third trial (our advice).

4. STOP
[ ] Told the client, with the numbers, on: ____________
[ ] Took the agent off their website and told them where requests go now.
[ ] Switched off its keys and its access to their calendar or email.
[ ] Gave back or deleted their customers' details, as we agreed.
Then offer one of these, if they want it:
[ ] I do the job by hand, for $____ a month, up to ____ requests.
[ ] A fix from the list of what went wrong, names removed: the one
    question, form or page that would prevent the most problems. $____
[ ] The files, plus a page on what works, what doesn't and what it costs
    to run. $____

5. BUILD FURTHER (one job at a time)
Next job: the request staff get most often that a person can check quickly.
____________________________   Its own switch: ____________________________
If the switch can't be reached, this job stays off and a person answers.
Run every request in your log through it again before it goes on.

6. IS IT A REAL YES? (ask in month two)
[ ] A small yearly commitment, in writing, with a price and a start date.
[ ] The person who agreed is allowed to agree.
[ ] They know how to stop.
Praise, or "let's see", isn't a yes yet.

Early sign of trouble: I'm describing the trend, not reading out the count.

---------------------------------------------------------------------------
MADE-UP EXAMPLE (Nora and Lamplatch, a tax office; written by us; not typical)
Trial: 4 weeks, 48 requests. Then narrowed, and 4 more weeks with 48 requests,
at no extra charge, as her proposal said.
| Measure                   | Target          | First      | Second     |
|---------------------------|-----------------|------------|------------|
| Booked without staff      | 38 or more      | 41, met    | 39, met    |
| Wrong bookings            | 2 or fewer      | 3, MISSED  | 1, met     |
| Her checking time, average| 30 sec. or less | 28, met    | 26, met    |
"Booked without staff" counts every booking the agent made, right or
wrong. So the 41 includes the 3 wrong ones, and wrong bookings get their
own target.
What counts as a mistake: a wrong booking. Nora counts, as she checks every
chat.
What the three misses had in common: joint returns, which need a longer
appointment. Those now go to the receptionist.
Decision after the first trial: narrow. After the second: build.
Number that stops new features: 2 wrong bookings in any four weeks.
A third one freezes them.
One wrong in 48 doesn't prove the next 48 will be fine, so the number stays.
If her checks had also run over 30 seconds: two misses, so stop.
```
