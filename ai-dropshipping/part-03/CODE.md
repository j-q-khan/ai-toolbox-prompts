# Full code: AI Dropshipping Store: Build a Shopify Store with AI, Step by Step

Three files from this video: the store brief, four prompts for Claude, and the before-launch checklist.

### store-brief.md
```
STORE BRIEF
Fill in the right side. Write "ask" where you don't know yet. Paste the whole page into Claude at the start of the chat, and again if you start a new chat.
The left answers are a made-up example. Replace them with yours.

THE STORE
Store name: Tidewell
What it sells: one product, a folding dish rack
Who it's for: people with a small kitchen
The problem it solves: there's nowhere for the dishes to dry
Country I sell to: ask
Contact email for customers: ask

THE PRODUCT (only what the supplier or the sample confirms)
Selling price: 34.00
Size open and folded: ask
Weight: ask
Material: ask
Colors I can really get: ask
What's in the box: ask
How to clean it: ask
What it does NOT do: ask

DELIVERY (from the supplier's own message)
Supplier: Norvane Supply (for me only, don't print the name)
Ships from, country: ask
Packing: 2 days
Delivery after that: 8 to 14 days
Total to tell customers: 10 to 16 days
Are those business days or calendar days? ask
Who pays import duty: ask

RETURNS (from the supplier's own message)
Takes back damaged items: ask
Takes back items a customer doesn't want: ask
Who pays return shipping: ask
How long a customer has to ask for a return: my choice
Where returns are sent: ask

HOW IT SHOULD LOOK
Colors: two, my choice
Tone: plain and friendly

RULES FOR CLAUDE
Use only the facts on this page. If a line says "ask", leave a gap marked [ASK] and list it for me. Never guess.
No star ratings, reviews, customer names or sales counts. I have none yet.
No crossed-out "was" price, countdown or "only a few left" message.
No "as seen in" logos, awards or certificates.
Say the full delivery time, packing days included, wherever delivery is mentioned.
```

### page-prompts.md
```
PAGE PROMPTS
Use them in order, in the same Claude chat, after you've pasted your store brief.
Claude needs the Shopify connector, connected again after you saved the store, with permission to edit.
Written for this video from Shopify's help pages. They haven't been run.

1. WORK ON A COPY
Make a copy of my current theme and name it "Launch copy". Make every design change on the copy only. Don't publish anything until I say "publish". Before each change, tell me in one line what you're about to change.

2. THE PRODUCT PAGE
Using only my store brief, set up the page for my one product. Change the layout on the copy only. Product text and photos belong to the whole store, not to the copy, so show me the text and wait for my yes before you save it. Order: the problem in one sentence, what the product does about it, size and material, what's in the box, delivery time with packing days included, who pays for a return, then five short questions and answers. Under 200 words before the questions. Plain words. Where the brief says "ask", write [ASK]. At the end, list every [ASK] and every sentence you weren't sure about. Then list the sample products and the filler text on the home page, and remove them only after I say yes.

3. SHIPPING AND RETURNS POLICY
Here is what my supplier wrote to me:
[paste the supplier's message, without names, phone numbers or addresses]
Write two policies for my store from it, in plain words.
Shipping policy: packing days, delivery days and the total, the country it ships from, that a supplier ships it, who pays import duty, and what happens if it's late.
Return and refund policy: how long a customer has, where to send it, who pays for the return, what happens with a damaged item, when the money goes back, and how to contact me.
Don't promise anything the supplier hasn't confirmed unless I say I'll pay for it myself. Mark gaps [ASK]. This is a draft for me to check, not legal advice. Then list every promise that would cost me money if the supplier says no.
(Paste each policy yourself: Settings, Policies, Written policies. If "Use automated policy" is on, turn it off first.)

4. CHECK IT LIKE A STRANGER
Look at the copy as someone who has never heard of this store. Tell me where you'd look for the delivery time, the return terms and a way to contact us, and whether all three say the same thing on every page. List each sentence that isn't in my store brief. Don't fix anything yet.
```

### launch-checklist.md
```
BEFORE-LAUNCH CHECKLIST
Do part A while you're on the trial. Choosing a paid plan ends the trial, so leave it for part B.

A. BEFORE YOU CHOOSE A PLAN
[ ] The store is saved to your own Shopify account, and Claude is connected to it again
[ ] Sample products and filler text are gone
[ ] No star ratings, reviews, "was" prices or logos you didn't earn
[ ] Every [ASK] is answered or taken out
[ ] The photos are of the sample you received, and show what arrives
[ ] The product page, the shipping policy and the returns policy give the same delivery time, packing days included
[ ] The country it ships from is stated
[ ] The return terms say who pays, and you can afford every return the supplier won't take
[ ] Store address filled in: Settings, General, Business details
[ ] A friend has opened the preview link and found the delivery time in ten seconds
    Online Store, the menu beside your copied theme, Preview, then the link button. The link works for 2 days and can't be used to buy.
    It has to be the copy: Shopify doesn't let you share a preview of the published theme.
    Send the shop password with it, from Online Store, Preferences. Shopify's page doesn't say whether the link asks for it.
    That's the password for visitors, never the one you sign in to Shopify with. Open the link yourself in a private browser window first.
[ ] No friend free? Prompt 4 in page-prompts.md has Claude check the copy like a stranger
[ ] You've looked at it on a phone
[ ] Optional: theme files checked (see C)

B. AFTER YOU CHOOSE A PLAN
[ ] The copied theme is published
[ ] Payments are set up in Settings, Payments
[ ] Test mode is ON before you place a test order, or you'd be paying for a real one
    With Shopify Payments, once its setup is finished: Settings, Payments, Manage, Test mode, Enable test mode, Save.
[ ] One test order placed with Shopify's test card, never your own card
    Number 4242 4242 4242 4242, any name of two words, any future date, any 3 digits. Shopify doesn't charge for these.
[ ] Test mode is OFF again, or real customers can't pay
[ ] The store is launched: Online Store, the menu that says Private, choose Public, then Launch store. That takes the password off

C. OPTIONAL: CHECK THE THEME FILES
Repo: https://github.com/tanujrajputdev/shopify-theme-audit-skill (MIT). For people who already use Claude Code. Needs Git and Node 18 or later too. Not run by us.
It looks for things like slow-loading images and scripts, missing picture descriptions and leftovers from old apps.
1. Online Store, the menu beside your copied theme, Download theme file. Shopify emails you a zip. Extract it into its own folder and keep the zip as your backup.
2. Install, from the project's guide. Paste this into PowerShell on Windows, or Terminal on a Mac or Linux:
   git clone https://github.com/tanujrajputdev/shopify-theme-audit-skill.git "$HOME/.claude/skills/shopify-theme-audit"
3. Start a new Claude Code session in that theme folder and ask:
   Audit this theme and tell me what to fix first.
It checks theme files only. Your products, pages and policies aren't in the zip. Its web address check stops at the password page, so use the folder. The maker also sells paid audits; you don't need one to use this.

D. OPTIONAL: SHOW A DELIVERY DATE AT CHECKOUT
1. Settings, Shipping and delivery: edit your flat rate and set Transit time to Custom.
2. Same page, Delivery estimates: choose Manual, set Fulfillment time to your packing days, then Save.
Two catches. Shopify counts business days, so ask your supplier which kind they mean. And the dates only show if the product's stock is above 0, so enter the number your supplier confirms.
Transit time is offered for locations in a short list of countries, the U.S. included.

E. OPTIONAL: A WHITE BACKGROUND ON EVERY PHOTO
In Shopify: open the photo, click its thumbnail, Color background, choose white, Save as new. Shopify lists this for its paid plans and doesn't mention the trial.
On your own computer, with Python: rembg, https://github.com/danielgatis/rembg (MIT)
   pip install "rembg[cpu,cli]"
   rembg p -m u2net photos-in photos-out
Keep "-m u2net" in the command. Without it, rembg picks a model that needs a paid agreement for business use. Work on copies, and check the cut-out still shows the real product.

F. FOR PEOPLE WHO ALREADY USE CLAUDE CODE
Shopify AI Toolkit, https://github.com/Shopify/Shopify-AI-Toolkit (MIT), is Shopify's own plugin.
Opt out of its usage reports BEFORE you install it: with them on, it can send Shopify your latest message word for word.
   Windows: make an empty file at %APPDATA%\shopify-ai-toolkit\opt-out
   Mac or Linux: mkdir -p ~/.config/shopify-ai-toolkit && touch ~/.config/shopify-ai-toolkit/opt-out
   Then: claude plugin install shopify-ai-toolkit@claude-plugins-official
Never put a customer's details or a password in a message.

General information, not legal or tax advice.
```
