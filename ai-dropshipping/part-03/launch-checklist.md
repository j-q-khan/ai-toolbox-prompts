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
