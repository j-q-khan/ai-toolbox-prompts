# Prompts for data analysis with Claude (facts checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as data-analysis-prompts.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Before you start: check your institution's rules. Unpublished data, participants' personal data and anything under an ethics or data agreement go only into tools your institution has approved. Practise on public data first, like the Palmer Penguins dataset (CC0, free to reuse): https://github.com/allisonhorst/palmerpenguins , CSV file: https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv

## Turn the feature on (Anthropic's help centre, checked 2026-12-13)
- In Claude, go to Settings, then Capabilities, and turn on Code execution and file creation (called Create and edit files in the updated Settings layout). Anthropic: it "is available to all Claude users (Free, Pro, Max, Ultra, Team, and Enterprise)" and is "enabled by default" on Free, Pro, Max and Ultra. On Team and Enterprise, the organisation's owner controls it.
- Files: "The maximum file size is 30MB per file for both uploads and downloads."
- Usage: "creating files will use more of your limit compared to normal chats with Claude."
- Training: under Settings, then Privacy, the switch "Help Improve our AI models" decides whether your new chats can be used to train Claude (personal plans).
- Network: if network access is on, Anthropic says "Claude could theoretically be tricked into sending data to external servers" and recommends you "monitor Claude while using the feature".
https://support.claude.com/en/articles/12111783 , https://privacy.claude.com/en/articles/12109829

## The prompts (paste one at a time, after uploading the CSV)
1. Describe this file: how many rows and columns, what each column holds, and how many values are missing in each column. Don't drop or change anything yet.
2. Before any analysis, tell me how many rows you'd drop and why. Only drop rows missing the column we're analysing, and tell me the row count you end up with.
3. Make a summary table of each numeric measurement by species: count, mean and standard deviation. Show me the code you ran.
4. Make one box plot of flipper length by species with labelled axes. Show me the code you ran, and tell me how many penguins are in each box.
5. Run a Welch t-test on flipper length, Adelie against Gentoo. Give the group sizes, both means, the t statistic and the p-value, and list the test's assumptions in plain words. Don't call the result important or not; just report it.
6. Which assumptions of that test might not hold for this data, and what would you check first?
7. Save the whole analysis as a Python script I can download and re-run myself, with a comment above each step.

## Rules for every prompt
- Ask to see the code it ran, every time.
- Re-run one number yourself in a spreadsheet before you trust the rest.
- Never ask Claude for references to back a result. If it names a paper, open the paper and check it says what you'd cite it for.
- Check your target journal's own policy on AI before you write the results up.
