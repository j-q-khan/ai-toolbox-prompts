# Full code: Micro SaaS Ideas: Where to Find Ones People Already Pay For

Two files from this video: the idea log and the prompts.

### idea-log.md
```
IDEA LOG: WHAT DO PEOPLE ALREADY PAY FOR?
One row per idea. No proof of money, no build. Example checked January 2, 2027.
A price shows somebody sells it, not that it sells well.

| Idea (one job) | Where I found it (link, date) | Who asked, how long | What they use now | What they pay now | Just added? (link, date) | Who still can't do it | Next: keep, park or drop |
|---|---|---|---|---|---|---|---|
| 1. | | | | | | | |
| 2. | | | | | | | |
| 3. | | | | | | | |

A. OLD REQUEST BOARD
[ ] 1. Open a company's public request board. Square's: https://community.squareup.com/ideas
       Under "Filter by product" pick an area, such as "Restaurant & Kitchen Operations",
       then sort by "Most replies". The recipe request in Example 1 was first in that list.
       Few old requests have an area yet, so then try "All products" and look a few pages in.
       The whole list, sorted: https://community.squareup.com/ideas?sort=replycount
       Another trade? Search its software's name plus "feature requests".
[ ] 2. Open one request and expand every hidden reply ("Show more replies").
[ ] 3. Press Ctrl+F (Command+F on a Mac) and look for: spreadsheet, I use, switched, paying, merged
[ ] 4. Write down what they use now. Don't write down names.
[ ] 5. Look for a price: the company's own price page, then the tools people mention.
Early sign it's only a wish: nobody names a tool, a workaround or a price.

B. WAS IT JUST ADDED?
[ ] 6. Open the company's release notes (the page listing what it just added).
       Square's: https://squareup.com/us/en/release-notes
       Search it for the main word, then open the newest few and search each one.
       Don't trust the board's label.
[ ] 7. Added? Open its help page and look for "limitations" and which plans get it.
[ ] 8. Who still can't do it, and already pays for something? That's who to talk to.
       People on a free plan may not pay you either.

C. A TOOL THAT CLOSED
[ ] 9. Open https://killedbygoogle.com/ and pick a tool people used for work.
[ ] 10. Confirm the closure on the maker's own page. Was it ever paid for?
[ ] 11. Search "alternative to" plus its name. Write down what each alternative charges.
[ ] 12. Why did it close? If its maker moved it into another app, that app is a rival.

EACH MONTH: open the release notes again. Your gap can be filled too. Date: __________
NEXT: put your best idea on the price ladder from Part 1 of this series.

EXAMPLE 1 (real pages, checked January 2, 2027)
  Idea            Track ingredients by recipe, for cafes and restaurants
  Found           https://community.squareup.com/ideas/square-for-restaurants-recipe-ingredient-management-67095
  Who asked       89 replies, some dated 2021
  Use now         A spreadsheet one person made for a friend; other inventory tools
  Pay now         Square's price page listed an ingredient-tracking add-on by MarketMan
                  at $99 a month per location, for customers new to MarketMan.
                  (MarketMan's own Starter plan, in Part 1 of this series, was $249)
  Just added?     Yes, December 17, 2026, on the Plus and Premium plans.
                  The board still labelled the request "New" on January 2, 2027
  Still can't     Anyone who needs a recipe inside a recipe, such as one dough in ten products
  Next            Keep only the piece that's left, and ask those people first

EXAMPLE 2 (real pages, checked January 2, 2027)
  Idea            Track a team's work, after Google closed Tables on December 16, 2025
  Pay then        Nothing: Google's help page says Tables was free whatever the plan
  Pay now         Airtable, a similar tool: Team plan, $20 a person a month, billed yearly
  Why it closed   Google says its features are now in AppSheet, so AppSheet is a rival
  Next            Park it until you find one narrow job these tools do badly

EXAMPLE 3 (made-up founder, real pages)
  Hannah's idea   Tell a small bakery which cafes need a new price, and draft the note
  Square's pages  Cost and margin for each item. We found no note to each cafe there
  Pay now         BakeOnyx says it shows which customers are profitable:
                  https://www.bakeonyx.ai/for/wholesale-bakeries
                  It was $66 a month, billed yearly: https://www.bakeonyx.ai/pricing
                  So something close is already on sale to bakeries. Nobody has agreed
                  to pay for the note yet: that's the next video in this series
  Next            Keep, and ask ten bakers
```

### prompts.md
```
1. SORT A REQUEST THREAD (take the names out first)
Here is one request thread from [company]'s public board, with names removed: [paste it].
Today's date: [date]. The link: [link].
Use only what's in the text, and never guess.
List, each with a short quote of 15 words or fewer and its date if shown:
every spreadsheet or workaround somebody built, every other tool they say they use,
and every price they mention.
Then tell me how far back the dated posts go, and what job they're trying to do, in their words.
Don't count votes or "me too" replies as buyers.
If nobody mentions a tool, a workaround or a price, say "a wish so far" and give me
two things to look for next. If the thread is short, work with what's there and say it's thin.

2. CHECK WHETHER IT WAS JUST ADDED
Here is what people asked for: [one sentence].
Here are the company's newest release notes: [paste, with link and date].
Here is its help page for the feature: [paste, or write "didn't find one"].
Here are its plans and prices: [paste, or write "didn't find them"].
Use only these. Tell me whether it was added, when, and on which plans.
If the notes don't mention it, say "not in the notes you pasted".
Then list who still can't do the job, using only the limits the pages state.
Split them into people who already pay this company and people on a free plan.
If I didn't find a page, still answer from the rest, write MISSING beside what you can't tell,
and name the page to open.

OPTIONAL: FIND OLD PLUGINS PEOPLE STILL COMPLAIN ABOUT
WordPress is software for building websites. Its free add-ons are called plugins.
Each plugin's page shows when it was last updated and its reviews, with no sign-up.
1. Open https://wordpress.org/plugins/ and search for a trade, such as restaurant menu.
2. Go a few pages in. The first results are often recently updated.
3. Look for one with at least 8 ratings that hasn't been updated for a year.
4. Open its 1-star and 2-star reviews. Look for people who paid for its paid version.
The plugins are free, so without those it's no proof that anybody pays.
```
