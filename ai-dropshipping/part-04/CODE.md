# Full code: AI Dropshipping with Claude: Listings, Supplier Messages and Customer Replies

Three files from this video: the facts page, the three prompts, and the daily checklist with both alerts.

### facts-page.md
```
FACTS PAGE
Fill in the right side. Write "ask" where you don't know yet. Save it as a file and add it to a project in Claude (claude.ai/projects), so every chat in that project can use it.
In Claude: click + New Project, name it, then click the + beside the project's files. If you see a Project coordinator switch, turn it off first.
The answers here are a made-up example. Replace them with yours.
Made the store brief in Part 3 of this series? Copy your answers across, then use only this page for the daily work. It does the brief's job and adds a private part.
When a fact changes, delete the old file from the project and add the new one, so Claude never sees two versions.

Last updated: (date)

PART A. CUSTOMERS MAY SEE THIS

THE PRODUCT (only what the supplier or the sample confirms)
Store name: Tidewell
Product: a folding dish rack for small kitchens
Selling price: 34.00
Metal or material: ask
Size open and folded: ask
Weight: ask
Colors I can really get: ask
What's in the box: ask
How to clean it: ask
What it does NOT do: ask

DELIVERY
Packing: 2 days
Delivery after that: 8 to 14 days
Total to tell customers: 10 to 16 days
Business days or calendar days? ask
Ships from, country: ask
Who pays import duty: ask

RETURNS AND PROBLEMS
Arrives damaged: what I do: ask
Customer changes their mind: what I do: my choice
How long they have to ask for a return: my choice
Who pays the return shipping: my choice
When the money goes back: my choice

HOW I ANSWER
I answer messages within: my choice
Tone: plain, kind, short
Contact email: ask

PART B. PRIVATE. NEVER PUT THIS IN A LISTING OR A CUSTOMER MESSAGE
Supplier: Norvane Supply
Supplier price: 9.00
Supplier shipping: 5.00
What the supplier pays back for damaged racks: ask
Will they warn me before a price or stock change? ask

RULES FOR CLAUDE
Use only the facts on this page. If a line says "ask", write [ASK] and list it for me. Never guess.
Write drafts only. I check and send everything myself.
Never write a review, a star rating, a customer quote or a sales count.
Never promise a date, a refund or a replacement that isn't in Part A.
Say the full delivery time, packing included, wherever delivery is mentioned.
If I paste a customer's name, address, email or order number, tell me to take it out.
```

### daily-prompts.md
```
THREE PROMPTS FOR THE DAILY WORK
Use them in a chat inside the project that holds your facts page.
Written for this video. They haven't been run, so check every answer.

1. THE LISTING
Using only Part A of the facts page, write the listing for my product. Give me a title under 60 characters and a description under 120 words: the problem first, then what the product does about it, size and material, what's in the box, delivery time with packing included, and returns in one line. Where the page says "ask", write [ASK]. No reviews, no star ratings, no "best", no "was" price. Then list every [ASK] and every sentence you weren't sure about.
(If you use the Shopify connector, add one of these once you're happy with the text and every [ASK] is gone.
New product: Create a new product with this text and set its status to draft. Change nothing else.
Already on sale: Show me the current title and description beside the new ones. After I say yes, update only those two. Don't change the status. Shoppers can see this change, so check it first.)

2. THE SUPPLIER MESSAGE
Look through the facts page and turn every "ask" my supplier can answer into one message to them. Short and polite, numbered, one question per line, most important first. Also ask them to tell me before the price or the stock changes, and how many days' notice I'd get. Don't mention my selling price. Then tell me which answers I should get in writing before I sell another one.

3. THE CUSTOMER REPLY
(Turn the Shopify connector off for this chat with the + button. Take out the name, address, email and order number first.)
A customer wrote this: [paste the message]
They ordered [12] days ago. The tracking says: [paste it, or "not checked yet"]
Using only Part A of the facts page, draft a reply under 80 words. Answer their question in the first sentence. Don't promise a date, a refund or a replacement that isn't on the page. Don't mention my supplier's name or prices. If they're past the delivery time on the page, say so plainly, don't excuse it, and tell me what I need to decide. Then list what I should check before I send it.
```

### daily-checklist.md
```
DAILY CHECKLIST FOR A SMALL DROPSHIPPING STORE

EVERY DAY
[ ] Open the late-orders email (set up below). Write to the supplier about every order on it
[ ] Mark orders as fulfilled once they've really shipped, or they stay on that list
[ ] Customer messages: take out names and addresses, use prompt 3, check the tracking, send it yourself
[ ] Price or stock alert? Check the supplier's page yourself, then update the facts page and your shop
[ ] Approve Claude's changes one at a time with "Allow once", and look at the product afterwards
[ ] Refunds, cancelled orders and returns: you do these in Shopify. Claude's Shopify connector can't

ONCE A WEEK
[ ] Open the supplier's page and compare the price, the shipping and the delivery days with your facts page
[ ] Anything still marked "ask"? Send prompt 2 again
[ ] The same question from three customers? Put the answer in the listing
[ ] Facts changed? Delete the old file from the project and add the new one

MAKE CLAUDE ASK FIRST
1. Install the Shopify connector from a desktop browser: https://claude.ai/directory/connectors/shopify
   Shopify asks which access to approve. Approve reading only if you only want answers. To let Claude add a draft, approve write access too, and do step 3 before you ask for one. To change that later, you have to uninstall it and install it again.
2. Open https://claude.ai/customize/connectors/yours and choose Shopify.
3. Under Tool permissions, set the tools that change things to "Needs approval". If you see "Always ask", choose that: it asks even when Claude is in Auto mode. "Blocked" turns a tool off.
Product text and photos change in your real shop, not in a copy. Ask for a draft every time you add a new product: Shopify's page doesn't say it's the default. Never set a product you're already selling to draft: shoppers may not be able to buy it.

ALERT 1: LATE ORDERS, FREE
Shopify Flow is a free app on the Basic, Grow, Advanced and Plus plans. Shopify's pages don't say if it works during a free trial.
1. Install it: https://apps.shopify.com/flow . Then, in your Shopify admin, go to Apps, then Flow, and click Create workflow.
2. Click Browse templates and choose "Send email summary with all unfulfilled orders older than 2 days". Click Install.
3. Check the email address it sends to. If your supplier needs longer than 2 days to pack, change the 2.
4. Click Turn on workflow.
It emails you, not your customers. Flow's low-stock alerts count the stock you typed into Shopify. They can't see your supplier's stock.

ALERT 2: SUPPLIER PRICE AND STOCK
First choice: ask the supplier to email you before a change. It's free. If they offer a stock feed or an app, use that.
Second choice: changedetection.io, an open-source page watcher (Apache-2.0). https://github.com/dgtlmoon/changedetection.io
- Read the supplier site's terms first. Big marketplaces often don't allow automatic visits. Once or twice a day is enough, and leave its proxy settings alone.
- It may not see prices that only show after you sign in.
- Hosted by the maker: $8.99 a month on January 1, 2027. Nothing to install. https://changedetection.io/
- On your own computer: free. The computer has to stay on. It needs Docker, a program that runs other programs in a box. From the project's guide, not run by us, as one line:
  docker run -d --restart always -p "127.0.0.1:5000:5000" -v datastore-volume:/datastore --name changedetection.io docker.io/dgtlmoon/changedetection.io
  Then open http://127.0.0.1:5000 in your browser.
  Set a password in its settings, update it often, and never open it to the internet.
- Add the supplier's product page, choose "Re-stock & Price detection", and add your email under notifications.

IF AN ORDER WILL SHIP LATE (U.S.)
You're the seller, even though your supplier ships. If you can't ship by the time you promised, or within 30 days if you promised none, the Federal Trade Commission's rule says to tell the buyer, give a new date or say you don't have one, and let them cancel for a full refund. It's about the day it ships, not the day it arrives. Read it before you write that message:
https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule

General information, not legal or tax advice.
```
