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
