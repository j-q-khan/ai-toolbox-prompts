# Check an AI-made analysis before you use it (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as analysis-check-list.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

An AI analysis is a first draft. Tick every box before a number, chart or test goes in a paper, a thesis or a talk.

## The data
- [ ] The data was public, invented, or allowed by my institution for this tool.
- [ ] I know how many rows went in, and how many the analysis used.
- [ ] I know which rows were dropped and why (missing values, duplicates, filters). In the Palmer Penguins file, 2 of 344 penguins have no measurements and 11 rows have at least one gap, so dropping every row with any gap leaves 333.

## The code
- [ ] I asked to see the code that was run, and I went through it.
- [ ] Every column used is the one I meant, with the right units.
- [ ] I have the analysis as a script or notebook I can re-run myself.

## The numbers and the chart
- [ ] I re-ran at least one number myself (for example, one group's mean in a spreadsheet) and it matched.
- [ ] The group sizes in the chart match the summary table.
- [ ] The chart's axes are labelled and start where I expect.

## The test
- [ ] I can say in one sentence what the test asks.
- [ ] I checked its assumptions against how the data was collected (for a t-test: independent observations, roughly bell-shaped values in each group; Welch's version doesn't assume equal spreads).
- [ ] I report the group sizes, the effect size or the difference in means, and the p-value, not the p-value alone.

## Citations and rules
- [ ] Any paper the AI named, I opened and checked against the paper itself.
- [ ] I checked my target journal's own AI policy and noted its link and the date I checked it.
