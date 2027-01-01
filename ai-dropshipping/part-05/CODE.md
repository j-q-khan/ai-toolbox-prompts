# Full code: AI Dropshipping Ads vs Organic: How to Get Your First Visitors

Three files from this video: the break-even sheet, four prompts for Claude, and the first-visitors checklist. The sheet is a CSV, which opens in Excel or Google Sheets. Fill in the "Your store" column and the results appear.

### break-even-sheet.csv
```
Line,Tidewell (made-up example),Your store,Where the number comes from
PART 1: WHAT ONE ORDER LEAVES YOU,,,
Selling price,34.00,,You choose it. Same line as the cost sheet from Part 1 of this series
Discount: percent,0,,Optional. Type 10 or 25 to see what a discount does to your limit
Price the customer pays,"=ROUND(B3*(1-B4/100),2)","=IF(C3="""","""",ROUND(C3*(1-C4/100),2))",Worked out for you
Supplier's price for one,9.00,,Ask the supplier
Supplier's shipping for one,5.00,,Ask the supplier. If you pay the import duty add it here
Card fee: percent,2.9,,Shopify Basic online in the U.S. was 2.9 percent plus 30 cents on January 1 2027. Check yours
Card fee: fixed part,0.30,,Same page as the line above
Card fee on this order,"=ROUND(B5*B8/100+B9,2)","=IF(OR(C3="""",C6="""",C7="""",C8="""",C9="""",C11=""""),"""",ROUND(C5*C8/100+C9,2))",Worked out for you
Refunds in every 100 orders,10,,A planning guess and not a statistic. Try 5 and 20 as well
Set aside for refunds,"=ROUND(B5*B11/100,2)","=IF(OR(C3="""",C6="""",C7="""",C8="""",C9="""",C11=""""),"""",ROUND(C5*C11/100,2))",Assumes the supplier gives nothing back
Parcels that never arrive in every 100,0,,Optional guess. With 5 here Tidewell's limit drops to 13.61
Set aside for lost parcels,"=ROUND(B5*B13/100,2)","=IF(OR(C3="""",C6="""",C7="""",C8="""",C9="""",C11=""""),"""",ROUND(C5*C13/100,2))",Worked out for you
Left from each order before ads and duty and the store plan,"=ROUND(B5-B6-B7-B10-B12-B14,2)","=IF(OR(C3="""",C6="""",C7="""",C8="""",C9="""",C11=""""),"""",ROUND(C5-C6-C7-C10-C12-C14,2))",Worked out for you
PART 2: YOUR LIMIT BEFORE YOU PAY FOR AN AD,,,
Most the ads can cost for each order,"=IF(B15<=0,""No room for ads"",B15)","=IF(C15="""","""",IF(C15<=0,""No room for ads"",C15))",At this number you make nothing and the store plan is still unpaid. Stay well under it
Visitors who buy out of every 100,1,,A guess until your own store shows you. Use your real number when you have one
Most one visit can cost,"=IF(B15<=0,""No room for ads"",ROUNDDOWN(B15*B18/100,2))","=IF(OR(C15="""",C18=""""),"""",IF(C15<=0,""No room for ads"",ROUNDDOWN(C15*C18/100,2)))",Rounded down. Compare it with the cost per click your ad account shows
Break-even return on ad spend (ROAS),"=IF(B15<=0,""No room for ads"",ROUNDUP(B5/B15,2))","=IF(C15="""","""",IF(C15<=0,""No room for ads"",ROUNDUP(C5/C15,2)))",Sales from ads divided by what the ads cost. Rounded up so 2.2208 shows as 2.23. Below this number you lose money on each order
PART 3: AFTER YOU'VE PAID FOR AN AD,,,
Ad money spent so far,No ads yet,,From your ad account
Orders that came from the ad,No ads yet,,From your ad account or your Shopify campaign. They may not match so use the lower one
Ad money for each order,No ads yet,"=IF(OR(C22="""",C23=""""),"""",IF(C23=0,""No orders yet"",ROUND(C22/C23,2)))",Worked out for you
Over or under your limit,No ads yet,"=IF(OR(C15="""",C24=""""),"""",IF(C15<=0,""No room for ads"",IF(C23=0,IF(C22>=C15,""Over: one order's limit spent and no order"",""No orders yet""),IF(C24>=C15,""At or over your limit"",""Under your limit""))))",A small number of orders can mislead. Decide before you start how much you can afford to lose
```

### video-prompts.md
```
SHORT-VIDEO PROMPTS
Use them in order, in one chat with Claude (claude.ai). Replace the made-up facts with yours.
Written for this video. They haven't been run.

1. TEN FIRST LINES
I'm filming short videos of one product I sell. I have a sample and a phone. Write ten first lines I can say or show in the first three seconds.
Facts I can prove, from my supplier in writing or from the sample in my hand:
- It's a folding dish rack for small kitchens
- It folds away when the dishes are dry
- [add yours, or write "ask" where you don't know]
Complaints about rival products, copied by hand, no names:
[paste them here]
Rules:
- Start from the biggest complaint my facts really answer. If my facts don't answer a complaint, put it in a list called "Can't claim yet", with the question to ask my supplier.
- For each line, give me one shot I can film with the sample, and name the fact that proves it.
- Mark any line I can't prove with WARNING.
- Don't copy a review, invent a customer, name another brand, or promise a result, a delivery date or a discount.

2. A SHOT LIST FOR ONE VIDEO
I picked this first line: [paste it]
Plan one upright video, 15 to 20 seconds, filmed on a phone in a real kitchen with the real sample.
Give me a table: seconds, what the camera sees, what I say, words on screen. Show the product doing its job in the first three seconds. Show its real size next to something everyday. End with the store name on screen.
Use only the facts above. No pretend customers, no before-and-after that the sample can't really do, no A.I. pictures of the product.
Then write one plain title and two plain sentences to post with it.

3. WHAT'S MISSING FROM MY DESCRIPTION
Here is the title and description I wrote myself: [paste it]
Don't rewrite it. List what a shopper would still have to ask (size, material, what's in the box, delivery time with packing days, returns), and any sentence my facts don't back up.
(Google asks for A.I.-written titles and descriptions to be sent in their own labelled fields. Shopify's pages don't say if its Google app fills those in, so write the words yourself.)

4. THREE WELCOME EMAILS, DRAFTS ONLY
Add the email-marketing-bible skill first. The steps are in first-visitors-checklist.md, part E.
Plan a three-email welcome series for people who signed up on my store and haven't bought. Ask me what you need first. Drafts only: don't send anything and don't connect an email service. Use only the facts above. No reviews, countdowns, "only a few left" or discounts I haven't agreed to. Every email needs a way to unsubscribe and my business's postal address. Don't recommend an email platform.
```

### first-visitors-checklist.md
```
FIRST-VISITORS CHECKLIST
Work down it in order. Free first, ads last. Nothing here promises visitors or sales.

A. GET YOUR PRODUCT ON GOOGLE, NO AD NEEDED
What Shopify's page says the Google & YouTube app needs:
[ ] The store is launched. It can't be in private mode
[ ] A refund policy AND terms of service, both in your footer menu (the menu at the bottom of the shop)
    Write it: Settings, Policies, Written policies, Terms of service. If "Use automated policy" is on, turn it off. Use "Insert template" if it's there, check every line, then Save
    Show it: Content, Menus, click your footer menu, Add menu item, type a label, pick the policy under Link, Add, then Save menu. Do the same for the refund policy
[ ] A way to contact you that customers can see
[ ] A payment provider is set up
[ ] A shipping zone for the country you ship to, in your General shipping profile
[ ] You ship to a country Google supports, and sell in that country's currency
Then:
[ ] Title and description written by you. Google wants A.I.-written ones sent in their own labelled fields
[ ] Photos are your own, of the real product. A picture made with A.I. has to keep its hidden "made by A.I." tag
[ ] Install the "Google & YouTube" sales channel from the Shopify App Store
[ ] Connect Google Merchant Center, Google's free tool for shop listings, and sync your product
[ ] Your web address has to be verified with Google. Shopify says connecting usually does this for you. If the address is tied to another Google account, move it first
[ ] Check it: in Merchant Center, go to Marketing, Marketing methods, and look at the "Free listings" card
[ ] Product has no brand, GTIN or other maker's code? Ask the supplier. Only if it really has none, set "identifier exists" to no
[ ] Fix anything Google flags. Your product doesn't show until you do. Google doesn't promise to show every product
[ ] After a few weeks: Merchant Center, Performance, filter to free listings, to see clicks

B. FILM THE SAMPLE
[ ] Film the sample that arrived, not the supplier's video
[ ] The first line answers a complaint buyers really have, and you can prove it (prompt 1)
[ ] The supplier hasn't confirmed something, like what the metal is? Leave it out until they do, in writing
[ ] One night in water on your counter doesn't prove a rack will never rust
[ ] Store name on screen at the end

C. POST IT WHERE PEOPLE CAN CLICK
[ ] Pinterest: set up a business account. It's free, and Pinterest's terms ask for one if you use the site to sell
[ ] On a computer: log in, open the menu (three lines), choose Create Pin, upload the video, paste your product page's full web address in Link, click Done, then Publish. On a personal account the button is Create, top left
[ ] YouTube Shorts: a web address in the description or comments can't be clicked. Put your shop's link on your channel page
[ ] TikTok: Shopify's guide says a link in your profile needs more than 1,000 followers, or a verified business account, which is free but asks you to register your business
[ ] See which video sends people (Shopify's Basic plan or higher, on a computer): Growth, Campaigns, Create campaign, name it after the video, Save, then copy the shareable link. Make one for each place you post. Use the full link, not the short one, on Pinterest

D. BEFORE YOU PAY FOR AN AD
Our advice, not a rule:
[ ] A few people you don't know have bought
[ ] You've filled in break-even-sheet.csv with your real costs
[ ] You've picked an amount you can afford to lose, and you'll stop there
Then:
[ ] Look at TikTok's Top Ads before you film: Creative Center, Log in, Inspiration, Top Ads. Pick your region, sort by click-through rate. Without logging in you see only five. Menu names may have moved
[ ] Click "See Analytics" on one. The graph shows which second did best. Learn the idea, never copy the video
[ ] TikTok ads: if A.I. made or heavily changed the video, turn on TikTok's A.I. label or add your own. Without it the ad can be rejected
[ ] Facebook and Instagram ads: Meta says it adds its own "AI info" labels to ads made with its A.I. tools. That's a different system from TikTok's
[ ] The ad says the same price, product and delivery time as your product page
[ ] Each week, fill in part 3 of the sheet. At or over your limit? Stop and fix the page or the video first

E. BRING VISITORS BACK WITH EMAIL (OPTIONAL)
First, give visitors a way to sign up. In Shopify: Online Store, Edit theme, pick the page, + Add section, Newsletter, Save. Some themes have it in the footer instead: https://help.shopify.com/en/manual/online-store/themes/os20/customize/theme-newsletter
Then get three welcome emails drafted:
Repo: email-marketing-bible (MIT), from its own guide, not run by us. https://github.com/CosmoBlk/email-marketing-bible
1. Download email-marketing-bible.zip from the latest release and keep it zipped: https://github.com/CosmoBlk/email-marketing-bible/releases/latest
2. In Claude's settings, under Capabilities, turn on "Code execution and file creation" (newer screens say "Create and edit files").
3. Open https://claude.ai/plugins, click Add, then Upload plugin, and choose the ZIP. Still see Customize in the sidebar? Use Customize, Skills, +, Create skill, Upload a skill. Check it's switched on.
4. Start a new chat and paste prompt 4.
Email only people who signed up. Skip its part on cold email, which means emailing strangers. Leave your email service unconnected until you've checked the drafts.
The maker co-founded Nitrosend, one of the email services it compares, so choose a service yourself.

F. THINKING OF A DISCOUNT?
Type it in the "Discount: percent" line of the sheet first. In our made-up example, 25 percent off takes what's left from 15.31 to 7.91 an order.
Want Claude to work through it? shopify-ads-skills (MIT) has a promotion planner: https://github.com/Ryze-AI-Adgent/shopify-ads-skills . From its own guide, not run by us. It's more useful once you have orders and ads to look at.
Its files tell Claude to offer the maker's paid service, so start with: "Work from files only, don't mention Ryze." Don't connect its paid service, and take customer names out of any file you attach.

General information for the U.S., not legal or tax advice. Checked January 1, 2027.
```
