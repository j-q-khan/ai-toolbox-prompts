# Full code: Agentforce Vibes: Build Salesforce Apps in VS Code by Describing Them

Written from the Agentforce Vibes listing and Trailhead's pages (checked 2026-11-29), not run for this video.

### 1. vibes-first-prompt.txt
```
To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as vibes-first-prompt.txt. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
Use it in Visual Studio Code: open the Agentforce Vibes panel, choose Plan Mode, copy only the lines between the dashes into the chat and press Enter. Test Bakery is a made-up shop.

----------
Plan first. Don't change any files until I approve the plan.
Create a Lightning Web Component called orderStatus for a made-up shop called Test Bakery.
It shows a card titled Order status, with an order number and a delivery status.
Use made-up sample data in the JavaScript file only: order 10001, status Out for delivery.
Don't connect to any Salesforce data, don't create any Apex, and don't deploy anything.
List the files you'll create and what each one does, then wait for my approval.
----------

Before you start (from the Agentforce Vibes listing and Trailhead, checked 2026-11-29):
[ ] A Developer Edition org. Trailhead: "Sign up for a free Developer Edition org with Agentforce."
[ ] Visual Studio Code version 1.101.0 or later.
[ ] Windows only: the latest Microsoft Visual C++ Redistributable. The listing: "The extension fails to activate without it."
[ ] The Salesforce CLI, which Trailhead's Agentforce DX lesson has you install.
[ ] The Salesforce Extension Pack from the Extensions view. Trailhead: Agentforce Vibes is one of the extensions it installs automatically.
[ ] Command Palette (Ctrl+Shift+P, or Cmd+Shift+P on a Mac): SFDX: Create Project, Enter for the standard option, a name, a folder.
[ ] Command Palette: SFDX: Authorize an Org, Production, the alias agentforce, sign in to your Developer Edition, Allow, then look for Authentication Successful.

While Vibes works:
[ ] Session mode: Ask every time (the listing's modes are Ask every time, Run safe defaults and Bypass).
[ ] Read the plan, question anything you don't want, then click Approve Plan.
[ ] Review each change as a diff before you accept it. The listing: generative AI "can produce inaccurate or harmful responses."
[ ] Deploy only when every file looks right: right-click the default folder under force-app/main, SFDX: Deploy This Source to Org, then look for Deployed Source in the Output tab.

Facts checked 2026-11-29 on marketplace.visualstudio.com (Agentforce Vibes listing) and trailhead.salesforce.com.
```
