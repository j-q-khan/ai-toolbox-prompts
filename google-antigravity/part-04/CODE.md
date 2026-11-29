# Full code: Google Antigravity Agents: Rules, Skills and Staying in Control

The starter files for this video, written from Google's Antigravity docs (checked 2026-11-28). Nothing was downloaded, installed or run for this video. Each heading is the file's path inside your project folder. A rules or skill file must start with its three dashes on the very first line, so copy each block exactly. To save AGENTS.md by hand: paste it into Notepad and save it with the box called Save as type set to All files; on a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save. For the two files inside the dot folders, paste setup-prompt.txt into the Antigravity message box instead, and the agent makes them. The permission rules list is for the App's Settings, not a file. Google truncates any single rule file over 24,000 bytes, so keep each one short. Skills you want in every project go in ~/.gemini/config/skills/, one folder per skill (for example ~/.gemini/config/skills/check-menu/SKILL.md); a skill in your project wins over a personal one with the same name.

### AGENTS.md
```
# Test Bakery: rules for the agent

- Use plain HTML and CSS only: no outside scripts, fonts or links.
- Use dummy data only: Test Bakery, 12 Example Street, test@example.com.
- Change only the files the task names, and list them when you're done.
```

### .agents/rules/test-bakery-prices.md
```
---
trigger: model_decision
description: "Apply whenever prices are written or changed on the Test Bakery pages."
---
# Test Bakery prices

- Show every price with a dollar sign and two decimal places, like $18.00.
- Use only the made-up prices already on the page; never invent new ones.
```

### .agents/skills/check-menu/SKILL.md
```
---
name: check-menu
description: Checks the Test Bakery menu page for price format, dummy contact details and outside links. Use before sharing the Test Bakery page.
---
# Check the Test Bakery menu

Report what you find. Don't change any file unless I ask.

1. Open the menu page in this project folder (index.html, if there is one).
2. Check that every price has a dollar sign and two decimal places.
3. Check that the only contact details are Test Bakery, 12 Example Street and test@example.com.
4. List any link, script or font that loads from outside this folder.
5. Reply with pass or fail for each check, and the line where you found each problem.
```

### setup-prompt.txt
```
In this project folder, create exactly two files with exactly the text shown between the START and END lines (not including those lines), and change nothing else. Each file must begin with the three dashes on its very first line. When you're done, list both paths.

File 1: .agents/rules/test-bakery-prices.md
START
---
trigger: model_decision
description: "Apply whenever prices are written or changed on the Test Bakery pages."
---
# Test Bakery prices

- Show every price with a dollar sign and two decimal places, like $18.00.
- Use only the made-up prices already on the page; never invent new ones.
END

File 2: .agents/skills/check-menu/SKILL.md
START
---
name: check-menu
description: Checks the Test Bakery menu page for price format, dummy contact details and outside links. Use before sharing the Test Bakery page.
---
# Check the Test Bakery menu

Report what you find. Don't change any file unless I ask.

1. Open the menu page in this project folder (index.html, if there is one).
2. Check that every price has a dollar sign and two decimal places.
3. Check that the only contact details are Test Bakery, 12 Example Street and test@example.com.
4. List any link, script or font that loads from outside this folder.
5. Reply with pass or fail for each check, and the line where you found each problem.
END
```

### permission-rules-starter.txt
```
Google Antigravity App: a starter list of permission rules (built on the examples in Google's permissions docs, checked 2026-11-28)
Add each rule line under the list named above it, in Settings > General > Global Permissions.
These rules sit on top of your permission preset and always win. When two clash: Deny > Ask > Allow.
Personal accounts use command(...) rules; unsandboxed(...) rules are for business and enterprise accounts only.
A command rule matches the start of a command, word by word. Commands with tricks such as $(...) or backticks must match the whole line, or they ask.

Deny
command(rm -rf)
command(sudo)
write_file(.git/)

Ask
command(git push)

Allow
command(git status)
command(git diff)
```
