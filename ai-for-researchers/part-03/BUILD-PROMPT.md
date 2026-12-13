# Claude build prompt: AI for Researchers, Part 3 (facts checked 2026-12-13)

Paste this into Claude Code in a new, empty folder. It writes a Jupyter notebook that loads the public Palmer Penguins dataset, says what is missing, prints a summary, makes one chart and runs one test, with a comment at every step saying what to check by hand. Public data only. It writes three files in that folder (plus the downloaded data file) and changes nothing else.

Goal: make penguins_analysis.ipynb, a Jupyter notebook that analyses the public Palmer Penguins dataset step by step, where every step ends with a comment starting CHECK BY HAND that says what I should verify myself.
Data: only the public Palmer Penguins CSV (CC0, free to reuse) from https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv saved as penguins.csv in this folder. Never use any other data, and never ask me for my own data.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If penguins_analysis.ipynb, penguins.csv or README.txt already exists, stop and tell me.
2. Ask me before downloading penguins.csv, then download it once. Ask me before installing anything (it needs pandas, matplotlib, scipy and Jupyter).
3. Cell 1: load penguins.csv with pandas, print the number of rows and columns, and print how many values are missing in each column. CHECK BY HAND: the file should have 344 rows; open it in a spreadsheet and confirm.
4. Cell 2: print how many rows would be left if every row with any missing value were dropped, and how many are left if only rows missing flipper_length_mm are dropped. Use the second choice for the rest of the notebook and say so in a comment. CHECK BY HAND: which rows were dropped, and why.
5. Cell 3: a summary table of bill_length_mm, bill_depth_mm, flipper_length_mm and body_mass_g by species, with the count, mean and standard deviation of each. CHECK BY HAND: the counts per species, and one mean recalculated in a spreadsheet.
6. Cell 4: one box plot of flipper_length_mm by species with matplotlib, with labelled axes and a title, also saved as flipper_by_species.png. CHECK BY HAND: the chart matches the summary table.
7. Cell 5: a Welch t-test (scipy.stats.ttest_ind with equal_var=False) comparing flipper_length_mm for Adelie and Gentoo, printing the number of penguins in each group, both means, the t statistic and the p-value. In a markdown cell above it, explain in plain words what the test assumes (independent animals, roughly bell-shaped values in each group) and that a p-value is not the size of the difference. CHECK BY HAND: the group sizes match the summary table.
8. A last markdown cell listing what to check before any result goes in a paper: rows dropped, group sizes, one number recalculated by hand, the test's assumptions, and that every citation is checked against the paper itself.
9. Write README.txt: what the notebook does, how to open it in Jupyter on Windows and on a Mac, and that the data is the public Palmer Penguins dataset under CC0.
Safety: public data only; send nothing anywhere except the one download from raw.githubusercontent.com; don't install anything without asking; don't overwrite any file.
Output: penguins_analysis.ipynb, README.txt and penguins.csv in this folder, and a three-line note saying what you made and how to open it.
