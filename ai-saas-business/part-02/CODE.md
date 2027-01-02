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
       No public board? Read its community forum or its reviews the same way.
       Don't know what software a trade uses? Search the trade's name plus "software".
       In reviews, read the 2-star and 3-star ones: they say what's missing.
[ ] 2. Open one request and expand every hidden reply ("Show more replies").
[ ] 3. Press Ctrl+F (Command+F on a Mac) and look for: spreadsheet, I use, switched, paying, merged
[ ] 4. Write down what they use now. Don't write down names.
[ ] 5. Look for a price: the company's own price page, then the tools people mention.
       On Square's price page, press Ctrl+F and type MarketMan. Nothing? Open the
       "Inventory & catalog management" section and search again.
Early sign it's only a wish: nobody names a tool, a workaround or a price.

B. WAS IT JUST ADDED?
[ ] 6. Open the company's release notes (the page listing what it just added).
       Square's: https://squareup.com/us/en/release-notes
       Search it for the main word, then open the newest few and search each one.
       Don't trust the board's label.
[ ] 7. Added? Open its help page and look for "limitations" and which plans get it.
[ ] 8. Who still can't do it, and already pays for something? That's who to talk to.
       People on a free plan may not pay you either.
       Check the paid tool from step 5 too: if it does the piece that's left, that's a rival.

C. A TOOL THAT CLOSED
[ ] 9. Open https://killedbygoogle.com/ and pick a tool people used for work.
[ ] 10. Confirm the closure on the maker's own page. Was it ever paid for?
[ ] 11. Search "alternative to" plus its name. Write down what each alternative charges.
[ ] 12. Why did it close? If its maker moved it into another app, that app is a rival.

D. DECIDE (our rules of thumb)
[ ] 13. KEEP  there's a price, and people who already pay still can't do the job
        PARK  nobody charges yet, or you can't even guess who's left out,
              or only people on a free plan are
        DROP  it was added for everyone who asked, or there's no proof after two sources
        A box you can't fill? Write "not known yet", or your guess marked GUESS.
        A guess can still be a keep, but write "not safe yet" beside it.

EACH MONTH: open the release notes again. Your gap can be filled too. Date: __________
NEXT: put your best idea on the price ladder from Part 1 of this series.

EXAMPLE 1 (real pages, checked January 2, 2027)
  Idea            Track ingredients by recipe, for cafes and restaurants
  Found           https://community.squareup.com/ideas/square-for-restaurants-recipe-ingredient-management-67095
  Who asked       89 replies, some dated 2021
  Use now         A spreadsheet one person made for a friend; other inventory tools
  Pay now         Square's price page listed an ingredient-tracking add-on by MarketMan
                  at $99 a month per location, for customers new to MarketMan:
                  https://squareup.com/us/en/pricing
                  (MarketMan's own Starter plan, in Part 1 of this series, was $249 a month)
  Just added?     Yes, December 17, 2026, on the Plus and Premium plans:
                  https://squareup.com/us/en/release-notes/release-notes-2026-12-17
                  The board still labelled the request "New" on January 2, 2027
  Still can't     People paying for Plus or Premium who need a recipe inside a recipe,
                  such as one dough in ten products:
                  https://squareup.com/help/us/en/article/8629-beta-track-ingredient-costs-with-square-recipes
                  Not checked: whether the $99 add-on can do that
                  This help page is older than the release note, so check it again
  Next            Keep only the piece that's left. Not safe yet: check the add-on,
                  then ask those people

EXAMPLE 2 (real pages, checked January 2, 2027)
  Idea            Track a team's work, after Google closed Tables on December 16, 2025
  Found           https://killedbygoogle.com/ and Google's own page:
                  https://support.google.com/area120-tables/answer/10831919
                  (listed there as "Tables by A120", not Google Fusion Tables)
  Who asked       Not known yet: we didn't look for a request thread
  Use now         Not known yet
  Paid then       Nothing: Google's help page says Tables was free whatever the plan:
                  https://support.google.com/area120-tables/answer/10011560
  Pay now         Airtable, a similar tool: Team plan, $20 a person a month, billed yearly:
                  https://www.airtable.com/pricing
                  Only one alternative priced so far. Price every one you find
  Where it went   Google says its features are now in AppSheet, so AppSheet is a rival
  Just added?     Not checked yet: Airtable's and AppSheet's newest release notes
  Still can't     Not known yet
  Next            Park it: we don't know who's left out. Look for one narrow job
                  these tools do badly

EXAMPLE 3 (made-up founder, real pages, checked January 2, 2027)
  Hannah's idea   Tell a small bakery which cafes need a new price, and draft the note
  Found           Her own idea, from Part 1 of this series, not from a request board
  Who asked       Nobody yet
  Use now         GUESS: by hand, or a spreadsheet
  Pay now         BakeOnyx, a bakery app, says it shows which customers are profitable:
                  https://www.bakeonyx.ai/for/wholesale-bakeries
                  It was $66 a month, billed yearly: https://www.bakeonyx.ai/pricing
                  So something close is already on sale to bakeries
  Just added?     Not by Square, on the release note and help page in Example 1:
                  they give what each item costs, and no note to each cafe.
                  BakeOnyx's newest changes: not checked yet
  Still can't     GUESS: small bakeries that want the note written for each cafe.
                  We didn't find that on Square's or BakeOnyx's pages. We may have missed it
  Next            Keep, but it isn't safe yet: nobody has agreed to pay for the note.
                  Ask ten bakers, in the next video in this series
```

### prompts.md
```
1. SORT A REQUEST THREAD (take the names out first)
Here is one request thread from [company]'s public board, with names removed: [paste it].
Today's date: [date]. The link: [link].
If I forgot to paste it, ask me first. A blank date or link is fine.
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
If I forgot the release notes, ask me first.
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
