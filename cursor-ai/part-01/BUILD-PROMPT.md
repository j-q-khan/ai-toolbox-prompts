Paste this into Claude Code in an empty folder on your computer. It builds one local web page, a printable Cursor setup checklist for beginners, from the dated facts below, with a link to every source. It uses only the facts written below, downloads nothing, signs in nowhere and runs no third-party code. Written from cursor.com, checked 2026-11-28. Nothing here was run for the video.

Goal: build a single file called cursor-setup-sheet.html: a one-page, printable checklist that walks a beginner from downloading Cursor to the first small edit by its Agent, plus what the plan Cursor calls Free gets them.
Steps, in order:
1. Create cursor-setup-sheet.html in this folder, plain HTML and CSS only, no JavaScript, no external scripts, fonts or images, and nothing fetched from the internet. Make it fit on one printed A4 or Letter page, with a print style that hides nothing important.
2. At the top, a title "Cursor setup checklist" and a line "Facts checked 2026-11-28 on cursor.com. Cursor changes often: open each source link before you rely on a line."
3. Add a checklist with a printed tick box before each item, in this order:
   - Download Cursor from https://cursor.com/download (the latest version there was 3.32 when checked). Cursor's quickstart says: macOS 12 (Monterey) and later; Windows 10 and later; Linux through apt or dnf, or an AppImage, with the steps at https://cursor.com/docs/get-started/quickstart
   - Install it. Cursor's install page says: on a Mac, "Drag Cursor into your Applications folder"; on Windows, "Run the installer and follow the prompts".
   - Have a Cursor account. Cursor's help page says: "Sign up free at cursor.com if you don't have one." Then sign in when the app asks.
   - Make a new, empty practice folder (for example cursor-practice in Documents), because Cursor's security page says "Agents can modify workspace files without approval, except for configuration files. Changes save immediately to disk."
   - In Cursor, open it with File, then Open Folder.
   - If Cursor shows the Agents Window, open the command palette (Ctrl+Shift+P on Windows or Linux, Cmd+Shift+P on a Mac) and choose Open IDE to get back to the editor.
   - Open the Agent side pane: Ctrl + I on Windows or Linux, Cmd + I on a Mac.
   - Send this first prompt: "Create a file called menu.txt for a made-up bakery called Test Bakery. List three items with prices in US dollars, one item per line. Don't change anything else in this folder."
   - Watch the diff view. Cursor's help page says "Agent's edits are applied as it works. Review them in the diff view and reject anything you don't want."
   - Check it worked: menu.txt is in the folder with three items and prices.
   - Try Tab, Cursor's autocomplete: press Tab to accept a grayed-out suggestion, Escape or keep typing to reject it, Ctrl + Right Arrow (Cmd + Right Arrow on a Mac) to take one word.
   - Try Ask mode: press Shift + Tab in the Agent pane to cycle modes until Ask. Cursor's help page says the Agent "answers questions and explores code without making any edits."
4. Below the checklist, a small table titled "Cursor plans, as cursor.com/pricing showed them on 2026-11-28 (US dollars a month, before taxes)": Free $0, "Limited agent requests" and "Limited Chat requests", no number given; Plus $8; Premium $30; Super $100; Ultra $200; Teams from $30 a user; Enterprise Custom. Under it: "Free runs Cursor's own models (Grok and Composer). Other companies' models, like Claude, aren't on Free or Plus; from Premium up they're billed separately by usage. Usage comes from one pool that refreshes weekly. The plans are part of The X Subscription." Then the source links https://cursor.com/pricing and https://cursor.com/help/account-and-billing/pricing
5. At the bottom, a "Sources" list with these links: https://cursor.com/download, https://cursor.com/docs/get-started/quickstart, https://cursor.com/help/getting-started/install, https://cursor.com/help/getting-started/first-project, https://cursor.com/docs/agent/security, https://cursor.com/help/ai-features/tab, https://cursor.com/help/ai-features/ask-mode, https://cursor.com/pricing
6. Open nothing automatically. When you're done, tell me the file's full path and how to open it by double-clicking it, and how to print it from the browser.
Safety: use only the facts above; don't invent prices, versions, limits or features. Don't download, install or run anything, and don't fetch any web page. Don't add any names, email addresses or account details; if you need an example, use Test Bakery or test@example.com.
Output: the path of cursor-setup-sheet.html and a two-line summary of what's in it.
