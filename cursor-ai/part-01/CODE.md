# Full code: Cursor AI Tutorial for Beginners: Download, Set Up and Make Your First Edit

The first-task prompt and the setup checklist, written for this video from cursor.com (checked 2026-11-28). Nothing was downloaded, installed or run for this video. To keep a copy of either file: paste it into Notepad and save it with the box called Save as type set to All files; on a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

### first-task-prompt.txt
```
Create a file called menu.txt for a made-up bakery called Test Bakery. List three items with prices in US dollars, one item per line. Don't change anything else in this folder.
```

### cursor-setup-checklist.md
```
# Cursor setup checklist (facts checked 2026-11-28 on cursor.com)

Cursor changes often. Before you rely on a line, open its source and check the date.

## 1. Download and install
- [ ] Go to https://cursor.com/download (latest version shown: 3.32, checked 2026-11-28)
- [ ] Check your computer: Windows 10 and later, or macOS 12 (Monterey) and later; Linux steps: https://cursor.com/docs/get-started/quickstart
- [ ] Windows: open the downloaded file and follow the installer's steps
- [ ] Mac: drag Cursor into your Applications folder

## 2. Sign in and open a practice folder
- [ ] Have a Cursor account (Cursor's help page: "Sign up free at cursor.com if you don't have one.")
- [ ] Open Cursor and sign in when it asks
- [ ] Make a new, empty folder, for example cursor-practice in Documents
- [ ] In Cursor: File, then Open Folder, then pick cursor-practice
- [ ] In the Agents Window by mistake? Ctrl+Shift+P (Mac: Cmd+Shift+P), then Open IDE

## 3. First edit with the Agent
- [ ] Open the Agent side pane: Ctrl + I (Mac: Cmd + I)
- [ ] Paste the prompt from first-task-prompt.txt and press Enter
- [ ] Watch the diff view; the Agent's edits save to disk as it works, so reject anything you don't want
- [ ] Check it worked: menu.txt is in the folder, with three items and prices

## 4. Tab, Cursor's autocomplete
- [ ] Start typing a fourth line in menu.txt and wait for the grayed-out suggestion
- [ ] Tab accepts it; Escape, or keep typing, rejects it
- [ ] Ctrl + Right Arrow (Mac: Cmd + Right Arrow) takes one word at a time

## 5. Check your plan (cursor.com/pricing, checked 2026-11-28, US dollars a month, before taxes)
- [ ] Free: $0, "Limited agent requests" and "Limited Chat requests", no number given
- [ ] Plus $8, Premium $30, Super $100, Ultra $200, Teams from $30 a user, Enterprise custom
- [ ] Free and Plus: Cursor's own models (Grok and Composer); other companies' models, like Claude, from Premium up, billed separately by usage
- [ ] One usage pool, refreshed weekly

## 6. Ask before you change anything
- [ ] Shift + Tab in the Agent pane cycles modes; Ask answers questions without making any edits

## Optional: Cursor's command-line agent (not the editor in this video)
cursor.com/download shows the line below under "Run agents in any terminal or script, with integrations to your preferred IDEs." It downloads a script from cursor.com and runs it. This video doesn't use it. Look at the page before you run anything.

    curl https://cursor.com/install -fsS | bash
```
