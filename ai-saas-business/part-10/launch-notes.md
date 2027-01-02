```text
NOTES FOR THE LAUNCH CHECK. Open a part only when you need it: the numbers match the check's.
Hannah and her numbers are made up. The rules of thumb are ours.

A1. THE NAME ON THE CARD STATEMENT
Two boxes in Stripe   "Shortened descriptor" is the name for card payments. "Statement descriptor" is the
                 longer one, for other payments. With the short box empty, Stripe uses the longer one for
                 cards too, and cuts it to 10 characters: THE KILN DIARY becomes THE KILN D.
What Stripe refuses   Any of these:  < > \ ' " *   Letters outside the Latin alphabet. No letter at all. One
                 everyday word alone. So JO'S KILN becomes JOS KILN, and TIDY becomes TIDY APP.
Under 5 characters?   The longer box needs 5. Add a word: LOOP, then LOOP APP.
One long word?   Pick a short form your customers would know. Don't leave it to be cut.
Still refused?   It has to be a name you trade under. In the U.S., Stripe compares it with your business
                 name, web address or legal name. Use whole words from one of those, not dropped letters.
Can't find it?   Try this address too: https://dashboard.stripe.com/settings/business-details
                 Or search Stripe's settings for "descriptor". Not there? You may not have permission to
                 see it: ask the person who owns the account. Or ask Stripe: https://support.stripe.com/
Product with its own name   For subscriptions, Stripe uses the product's name before your account's. Look
                 at More, Product catalog, your product, the three dots, Edit product, "Statement
                 descriptor". Empty is fine. Wrong? Fix it there. Selling two apps? Set one on each.
Support email    Use one you read. Stripe can show it on receipts.
Banks            Some show a friendlier name of their own. You can't change that from Stripe, so ask a
                 real customer what theirs says.
Don't buy your own plan with your own card to check. Stripe's agreement doesn't allow testing with real
cards.
Name right, and somebody still asked?   Answer with prompt 2, and put its last line on your receipt page.

An app builder set up Stripe, and you have no sign-in? Send this to its support, or to the person who
built your app. Rows 1 and 2 are DON'T KNOW until they answer:
  "Whose Stripe account takes my customers' money, and how do I sign in to it myself?
  What is its shortened descriptor, and does my product have its own statement descriptor?
  Is 'Send emails when card payments fail' switched on?
  If I can't sign in, please tell me what both are now, then set the shortened descriptor to [my app's
  name, 10 characters at most] and switch that email on."
The money goes into their account, not yours? Ask how to move to an account in your own name.

No payment company yet? Rows 1 and 2 are DON'T KNOW. Next look: the day you open the account, before your
first sale.

A2. THE EMAIL WHEN A CARD FAILS
Right account?   Make sure you're in your real account, not a practice one (a "sandbox").
Nobody to write to?   Each customer needs an email address saved in Stripe.
Can't find the switch?   Search Stripe's settings for "failed".
Who got one      Stripe's Customers page keeps a record of emails from the last 60 days, a day behind.
                 "Past due" is Stripe's word for a payment that failed or is late.
Recovery services   Try this first: it comes with Stripe's billing. Stripe also tries failed cards again by
                 itself, up to 8 times in 2 weeks on a new account, and updates many replaced cards, mostly
                 in the U.S. Some cards still need the customer.
The "expiring cards" email   We leave it off. Churnkey, which sells card recovery, says it can make people
                 think again about staying. Your choice.

NOT ON STRIPE?
Paddle           Statements show PADDLE.NET* and then your name, 2 to 10 characters. Tell customers that on
                 your receipt page. Its failed-payment emails are on by default: Paddle, Retain, Payment
                 Recovery.
Others           Search their help for "statement descriptor" and "failed payment email". Can't find one?
                 Ask their support both questions, and write DON'T KNOW until they answer.

A5. YOUR DOMAIN
Not found in the lookup?   Use your domain company's page. Don't know which company? Search your email for
                 your domain's name.
Two reminders    Domain sellers have to send two, about a month and a week before.
Renews by itself?   That only works while the card saved there works. Check it when you look.
Shutting down?   Never delete the account that holds the domain. Close the others, and keep renewing the
                 domain with a card you'll still have. Part 9's closing checklist has the order.

B2. TWO OF FIVE
It's only Hannah's result. You don't need anybody to have left: the email being off is a sign by itself. Once
it's on, people whose cards failed before that don't count again.

B3. WHO HAS THE PROBLEM?
Ten sign-ups: 6 don't have it. SIGN. Ten sign-ups: 5 or more do. FINE. Ten sign-ups: 4 do, 4 don't and 2 you
aren't sure about. DON'T KNOW: those two could make it six. Ask them: "How do you do this job today?"

B4. SETTING A LIMIT
At least twice what an ordinary customer uses is where to start. It also has to leave you money when
somebody uses all of it, and Part 5's price sheet, part F, has that sum:
https://github.com/j-q-khan/ai-toolbox-prompts/tree/main/ai-saas-business/part-05
No customers yet? That sheet gives a guess to start from. Once the limit is on your price page, this row is
NOT MINE. Some people joined before it? Look at their use now and then too, as Hannah does.
Somebody already over it? Offer a deal of its own, with Part 5's sheet, and keep your word until they agree.

B5. THE WAITING LIST
Only one email sent, and the month is up? Judge by whether anybody's in.
Why a month?     One newsletter writer's 2022 estimate: about 20% pay when they're let in within a month,
                 and under 10% after three. That's one person's estimate.

B6. ADS INTO A LEAK
Full month       The first day to the last. Leave out the month you're in.
Where to look    Your payment company's list of subscriptions, with the start and end dates.
Most pay yearly?   Count only those. Too early until ten people have reached their first renewal. The sign is
                 five or more of the last ten not renewing.
                 Row 2 matters more for you: one failed card can lose a year.
                 Stripe can also "Send emails about upcoming renewals":
                 https://dashboard.stripe.com/settings/billing/automatic

B7. WATCH ONE PAGE
Find it          Search the web for the tool's name and "release notes", then its name and "feature request".
By hand, free    On the first of each month, open the page, press Ctrl+F (Command+F on a Mac) and search for
                 your words.
Or let changedetection.io watch it. It's open source, and runs on your own computer, which has to be on.
This isn't part of the 20 minutes.
1. Install it from its own guide, version 0.71.5 or later: https://github.com/dgtlmoon/changedetection.io
   Use its "Docker standalone" command as written. It needs Docker, a program that runs other apps. The
   127.0.0.1 in the command keeps this one on your own computer.
2. Set a password in Settings before anything else. It starts without one. Never put it on the open
   internet.
3. Paste the page's address into the box, and click Watch.
4. Click Edit, then Filters & Triggers. Under Keyword triggers, type your words, one on each line.
5. Under Text filtering, untick "Removed lines". Otherwise, once your word is on the page, every later
   change sets off an alert.
6. Save, then choose where alerts go in the Notifications tab.
Its guide:       https://changedetection.io/tutorial/how-monitor-keywords-any-website
Page comes back empty?   Open the Request tab and pick the Chrome option. Doesn't work, or too much? Do it
                 by hand.
Hosted           $8.99 a month on January 2, 2027.

READ ONE FAILURE AT YOUR OWN STEP (free)
Failory's article sorts what went wrong at 83 failed startups by kind: https://www.failory.com/blog/startup-mistakes
Search it for "marketing", "team" or "money", whichever you're working on this month.

Stripe's steps are from its public help pages. We didn't sign in to Stripe, and its screens change: search its
settings for the words in quotes. Checked January 2, 2027.
```
