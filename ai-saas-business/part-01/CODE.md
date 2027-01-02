# Full code: AI SaaS Business: How to Pick What to Build and Skip What Won't Sell

Two files from this video: the price ladder sheet and the prompts.

### price-ladder.md
```
PRICE LADDER: IS IT TAKEN? CHECK BEFORE YOU BUILD
One job, one page, two searches. Example prices checked January 2, 2027.
A price shows somebody sells it, not that it sells well.

The job: ______________________   Who does it: ______________________

[ ] 1. List every way they do it now, cheapest first, and what each leaves out
       for this buyer. Take that from its own page, not from memory.

| Step             | Name | Price | Link | Date checked | What it leaves out |
|------------------|------|-------|------|--------------|--------------------|
| By hand          |      |       |      |              |                    |
| Paid spreadsheet |      |       |      |              |                    |
| Free or cheap app|      |       |      |              |                    |
| Mid-priced app   |      |       |      |              |                    |
| Big app          |      |       |      |              |                    |

   Spreadsheet: search Etsy for the job plus "spreadsheet". Apps: search the web.
   By hand needs no price or link. Looked and found nothing? Write "none found".

[ ] 2. Search 1, in my words: ______________________
[ ] 3. Ask one buyer to finish this, and write it down word for word:
       "I wish something would tell me when ______________________"
       Nobody to ask yet? Write what they'd say on a bad day, and mark it GUESS.
[ ] 4. Search 2, in the buyer's words: ______________________
       You can add "app" and the kind of buyer. Nothing about AI, tools or analysis.
[ ] 5. Add what turned up to the table.

[ ] 6. Decide:
       SKIP    nobody charges for anything, at any step
       NARROW  one already does the whole job for this buyer: pick a narrower buyer,
               and start again on a fresh copy of this page
       BUILD   people pay, and they all leave out a piece a narrow buyer needs
       None fits?  they leave out different things: pick a smaller job and check again
       The missing piece: ______________________

[ ] 7. If the big app added it, I'd still offer: ______________________
       Nothing? Narrow it again.
[ ] 8. Nearest three price pages, compared with two years ago at https://web.archive.org/
       Paste the page's address, press Browse History, pick the year, then a day
       with a blue dot. Some pages were never saved.
       What moved to a pricier plan: ______________________
[ ] 9. Date to check those three pages again: ______________________

Early sign you stopped too soon: every word you searched was yours, not the buyer's.

MADE-UP EXAMPLE (Hannah is invented; the apps are real, prices from their own pages)
First buyer: small cafes. Job: spot when a supplier's price goes up.
  By hand          checks each invoice against the last one
  Paid spreadsheet search Etsy yourself   we give no price: its pages didn't open for us
  Cheap app        SparkReceipt          $5.75 a month billed yearly: says it spots price rises
  Free, then paid  VendorWatch (iPhone)  10 free scans, then $9.99 a month
  Mid-priced app   Stockcount            $49 a month per location
  Big app          MarketMan Starter     $249 a month, 50 invoice scans
  Search 1: "AI invoice analysis tool for coffee shops". Mostly restaurant systems.
  SparkReceipt was further down the same results, so look past the first few.
  One owner's words: "tell me when my supplier puts their prices up, from a photo
  of the invoice".
  Search 2: "app that tells me when my supplier puts their prices up, photo of the
  invoice, small cafe". VendorWatch was near the top.
  What it leaves out for a small cafe with an iPhone: nothing we saw. Result: NARROW.
Second buyer: small bakeries that sell to cafes. When flour goes up, a cafe may need a new price.
  Free app         Tako      free for one bakery: invoice photo, price alerts
                   leaves out: which cafe to tell, and a note to it (none seen on its page)
  Mid-priced app   BakeOnyx  $66 a month billed yearly (Growth): which accounts are profitable
                   leaves out: a price note to each cafe (none seen on its pages)
  By hand, paid spreadsheet, big app: not filled in here. Fill in all of yours.
  Search 1: "app for a small bakery that scans a supplier invoice and writes a price
  increase note to each cafe customer". We didn't find one.
  A baker's words (GUESS, nobody asked yet): "tell me which cafes to put prices up for,
  from a photo of my flour invoice, and write the message".
  Search 2: "bakery app photo of flour invoice tells me which cafes to put prices up for
  and writes the message". We didn't find one.
  Missing piece: from the invoice photo to a note for each cafe that needs a new price.
  There may be one we missed. Result: BUILD, but it isn't safe yet: ask a real baker first.
  If the big app added it, she'd still offer: a simpler tool, under $66 a month, for a baker
  with a few cafes. If bakers won't pay for that, she narrows again.
  Price pages compared with two years ago: not done yet. Check again: February 1, 2027.
```

### prompts.md
```
1. CHECK MY LADDER (paste the filled-in sheet)
Here is my price ladder for one job: [paste the filled-in sheet].
Ignore the made-up example at the bottom. If I pasted no ladder, ask me for it first.
Use only what's in it, and never guess. Where a price, link, date, search or
"what it leaves out" is blank, write MISSING and ask me for it.
"By hand" needs no price or link, and "none found" is an answer, not a blank.
Then suggest one of three, even if something is MISSING, and tell me what could change it.
If nobody charges at any step, suggest skip. A MISSING price doesn't mean nobody charges.
If an option already does the whole job for my buyer, suggest a narrower buyer
or a smaller job, and give me three to check.
If people pay but every option leaves out the same piece
a narrow buyer needs, suggest build, name the piece, and tell me what would prove you wrong.
Never say nobody does it. Say we didn't find one.

2. TURN MY WORDS INTO THE BUYER'S
Here is how I'd describe my idea: [one sentence].
Here is what one buyer told me, word for word: [paste it, no names].
Underline the words in my sentence that the buyer never used.
Write five searches in the buyer's words. You may add "app" and the kind of buyer.
Don't add any words of your own about AI, tools or analysis.
If I marked it GUESS, remind me to ask a real buyer.

OPTIONAL: WATCH A RIVAL'S PRICE PAGE (changedetection.io)
From the project's own guide, checked January 2, 2027. We haven't run it.
Skip this if you've never used Docker, a program that runs other programs
in a sealed box. A calendar reminder each month does the same job by hand.
First install Docker Desktop and open it: https://docs.docker.com/get-started/get-docker/
Then paste this one line, from the project's guide, into PowerShell on Windows
or Terminal on a Mac. It keeps the tool on your own computer:

docker run -d --restart always -p "127.0.0.1:5000:5000" -v datastore-volume:/datastore --name changedetection.io docker.io/dgtlmoon/changedetection.io

Then open http://127.0.0.1:5000 in your browser.
1. Open Settings. On the General tab, set a password and save. It starts without one.
2. Back on the first page, paste the web address of one rival's price page
   into the box and press Watch.
3. Open this page again each month to see what changed.
It can only check while your computer is on and Docker Desktop is running.
Rather not install it? The project's own hosted plan was $8.99 a month when checked.
If it says port 5000 is in use (common on a Mac, where AirPlay uses it), paste the
removal line below, change the first 5000 in the long line to 5050, paste that,
and open http://127.0.0.1:5050 instead.
To remove it: docker rm -f changedetection.io
Your saved pages stay. Pasting the long line again brings it back.
Keep the 127.0.0.1 part, and never put it on the open internet.
Use 0.71.5 or newer. Older versions have published security flaws. To update: docker pull docker.io/dgtlmoon/changedetection.io, then the removal line, then the long line.
https://github.com/dgtlmoon/changedetection.io
```
