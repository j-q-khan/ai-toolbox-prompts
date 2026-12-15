Paste this into Claude Code, opened in a scratch copy of a repo of your own that has tests. It writes a one-page spec for one feature from the template below, waits for your yes, then builds from it one numbered rule at a time, test first. It installs nothing, never touches your settings, and asks before every change. Written from GitHub's Spec Kit docs and Birgitta Böckeler's article, checked 2026-12-15. Nothing here was run for the video.

Goal: write a one-page spec for one feature from the template below, get my yes, then build the feature from that spec, one numbered rule at a time, with a test for each rule.
Steps, in order:
1. Ask me before you create or change any file. Don't install anything, don't use the internet, don't use git, and don't run any command except the test command I approve in step 3.
2. Never open, read, print or search any file named .env or starting with .env., or any file with "secret", "key" or "token" in its name. You don't need them.
3. Look at the repo's own files (package.json, pyproject.toml, Makefile, CLAUDE.md or the README) and tell me which command runs the tests here. Don't run it yet. Show me your pick and wait for my yes.
4. Ask me which feature to spec, in one or two sentences. Then ask me up to five questions about anything unclear, one at a time.
5. Write specs/FEATURE-NAME/spec.md from the template below, with FEATURE-NAME in lower case with hyphens. Keep it to one page, 60 lines at most. Number every rule under "What it must do", make each one something a test can check, and fill in "Out of scope". Show me the whole file and wait for my yes. Write no code yet.
6. After my yes, list the files you plan to change, one line each, and the test you'll add for each numbered rule. Wait for my yes.
7. Build one rule at a time: write its test first, then the code, then run the approved test command and show me the result. Move to the next rule only when that test and the existing tests pass.
8. If a rule can't be met as written, stop, suggest a change to spec.md and wait. Never change the spec without asking, and never delete, skip or weaken a test.
Safety: change nothing outside the feature and its tests. Don't edit, rename, move or delete any other file. Never set a permission mode, and never suggest bypassPermissions outside an isolated container or VM. If anything is unclear, ask me first.
Output: a table with one row per numbered rule (the rule, its test, pass or fail), anything you noticed but left out because it's out of scope, and the open questions still in the spec.

The template (spec-template.md; its feature is a dummy that shows the shape):

```markdown
# Spec: export the task list as a CSV file

One page. A dummy feature to show the shape: change every line for yours.
Template from AI Harness Engineering, Part 5 (checked 2026-12-15).

## Why
People want their tasks in a spreadsheet. Today they copy them by hand.

## What it must do
1. WHEN the user clicks "Export CSV" on the task list, THEN the app downloads tasks.csv.
2. The file starts with one header row: title,status,due_date,assignee
3. It has one row per task the user can see, in the order shown on screen.
4. A field holding a comma, a double quote or a line break is wrapped in double quotes, and each double quote inside it is doubled.
5. WHEN the list is empty, THEN the file holds the header row only.
6. Dates are written as YYYY-MM-DD.

## Checks that prove it
- One automated test per numbered rule above, plus the existing test suite, all passing with the repo's test command.
- By hand: export a list where one title has a comma in it, open the file in a spreadsheet app, and the title stays in one cell.

## Out of scope
- Excel files, filters, scheduled exports, and any new API endpoint.
- Archived tasks.

## Open questions (answer before building)
- Should the file name include the date? (Assumed no.)

## Done when
Every numbered rule has a passing test, nothing out of scope was built, and every open question has an answer written here.
```
