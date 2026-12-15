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
