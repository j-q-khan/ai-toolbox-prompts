# Full code: How to Use Google Antigravity 2.0: Download, Setup and Your First Task

The first-task prompt and the setup checklist, written for this video from antigravity.google (checked 2026-11-28). Nothing was downloaded, installed or run for this video. To keep a copy of either file: paste it into Notepad and save it with the box called Save as type set to All files; on a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

### first-task-prompt.txt
```
Create a file called menu.txt for a made-up bakery called Test Bakery. List three items with prices in US dollars, one item per line. Don't change anything else in this folder.
```

### antigravity-setup-checklist.md
```
# Google Antigravity setup checklist (facts checked 2026-11-28 on antigravity.google)

The App ships new versions several times a week. Before you rely on a line, open its source and check the date.

## 1. Download and install the App
- [ ] Go to https://antigravity.google/download (Antigravity App 2.36.0 when checked, 2026-11-28)
- [ ] Mac: macOS 13 (Ventura) or later. Pick "Download for Apple Silicon" or "Download for Intel" to match your Mac's chip: Apple menu, then About This Mac; a line called Chip means Apple Silicon, Processor means Intel
- [ ] Mac: open the downloaded Antigravity.dmg disk image and drag Antigravity into your Applications folder
- [ ] Windows: Windows 10 (64-bit) or Windows 11. Pick "Download for x64" or "Download for ARM64" to match your PC's processor: right-click Start, then Settings, then System, then About, and look at System type under Device specifications
- [ ] Windows: run the downloaded .exe installer and follow the guided setup wizard
- [ ] Linux: glibc 2.28 or later and glibcxx 3.4.25 or later (Ubuntu 20+, Debian 10+, Fedora 36+, RHEL 8+). In a terminal, in the folder with the download, Google's page gives these two lines:

      tar -xzf Antigravity.tar.gz
      ./Antigravity

## 2. Sign in and pick your setup
- [ ] Open Antigravity and click Sign in. Your browser opens; finish signing in there, and it sends you back to the App
- [ ] Use a personal Google Account. Google's install guide: "Google Workspace plans don't include Antigravity plans."
- [ ] On "What best describes your work?", click Skip (the Software Engineering setup). To change later: Settings, then General, then Interface Layout
- [ ] Confirm the Terms and Data Use notice
- [ ] Optional: Settings (bottom of the left sidebar), then Account, then Enable Telemetry, which Google describes as "sharing interaction logs to improve models"

## 3. Give the agent a practice folder
- [ ] Make a new, empty folder, for example antigravity-practice in Documents. The agent can change files in the folders you add
- [ ] Click the New Project icon (the folder with a plus sign in the left sidebar)
- [ ] Click Add Folder, pick antigravity-practice, then click Create

## 4. The first task
- [ ] Paste the prompt from first-task-prompt.txt into the message box and press Enter
- [ ] When asked for a mode, pick Local mode ("Best for quick, interactive edits in your current working folder.")
- [ ] If a plan card appears, look at it and click Proceed
- [ ] Check it worked: menu.txt is in antigravity-practice, with three items and prices
- [ ] Find it in the App: Cmd + P on a Mac, Ctrl + P on Windows or Linux, then type menu

## 5. Check what it may do without asking
- [ ] The permissions picker in the message box should say Default ("Ask before sensitive operations."), or Request Review if your computer can't run Google's terminal sandbox (on Windows it needs Windows 11 24H2 or later, so Windows 10 starts on Request Review)
- [ ] Under Default, Google's agent settings page says the agent can change files in your project's folders and temp folders, and needs approval for anything else; terminal commands run in a sandbox with no network access, and it asks before running a command outside the sandbox
- [ ] Keep Default, or choose Request Review to approve every terminal command. Don't use Turbo while you're learning: its commands run unrestricted, with full filesystem access
- [ ] One preset for every project: Settings, then General, then Global Permissions, then Permission Preset

Sources: antigravity.google/download ; antigravity.google/docs/getting-started ; antigravity.google/docs/install ; antigravity.google/docs/projects ; antigravity.google/docs/permissions ; antigravity.google/docs/settings
```
