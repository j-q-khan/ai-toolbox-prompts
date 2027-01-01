# Full code: AI Agent Business: How to Know What to Build Before You Build It

Two files from this video: the task scorecard and the prompts.

### task-scorecard.md
```
TASK SCORECARD: WHAT TO BUILD, BEFORE YOU BUILD IT
Sources checked January 1, 2027. A hint, not proof. Nothing here promises income.

The job I'd sell to: ______________________   Official name: ______________________

[ ] 1. Save the job's task list: https://www.onetonline.org/find/
       Open the job, choose Details, then Save Table: XLSX above Tasks.
       The page shows only the top 10 at first. The saved file has them all.
       Don't know the official name? Describe the work here (about 130 MB, first visit):
       https://huggingface.co/spaces/BenjaminChan12/onet-match
[ ] 2. Look for both scores: https://futureofwork.saltlab.stanford.edu/data-explorer
       Choose Sector Profile, then the sector. Scroll down past the list of jobs
       to the chart, and hold your mouse over a dot.
       "Desire" = want it gone. "Capacity" = AI can do it.
[ ] 3. Ask about five people who do the job. Don't write down names.
       "If this got done for you every time, how much would you want that, 1 to 5?"
[ ] 4. Fill in the card. Write ASK where nobody has been asked.

| Task | Want it gone (1-5) | People asked | AI can do it (1-5) | Times a week | Minutes each |
|------|--------------------|--------------|--------------------|--------------|--------------|
|      |                    |              |                    |              |              |
|      |                    |              |                    |              |              |
|      |                    |              |                    |              |              |
|      |                    |              |                    |              |              |
|      |                    |              |                    |              |              |

[ ] 5. Sort by want it gone first, AI can do it second.
[ ] 6. Cross out anything under 3 on either score. Do this before you pay for a build.
[ ] 7. Hours a month = times a week x 52 / 12 x minutes / 60:  ________
       Too small to sell as time saved? Then what goes wrong when it waits?  ________
[ ] 8. Ask the owner, who pays: "What does it cost you when this waits?"  ________

My pick: ______________________
Early sign it's the wrong one: people say "clever" and nobody asks when they can have it.

MADE-UP EXAMPLE (Nora, a tax office; not typical)
Book after-hours appointments | the staff want it gone | 12 a week | 6 minutes each
12 x 52 / 12 x 6 / 60 = 5.2 hours a month. Too little to sell as wages saved.
What goes wrong when it waits: requests sent after closing sit until morning.
```

### prompts.md
```
1. MAKE THE SCORECARD (attach the task list you saved)
Here is the task list for one job, saved from O*NET OnLine.
Make a one-page scorecard with these columns: task, want it gone (1 to 5),
how many people were asked, AI can do it (1 to 5), and times a week.
Never guess what people want or how often a task happens: write ASK unless I give you
the number, and how many people gave each score.
Mark your own AI scores as a guess.
Leave importance out of the order, because important isn't the same as wanted.

2. ADD THE ANSWERS (same chat)
Here are the answers I collected: [paste them, no names].
Put the average and the number of people in the scorecard.
Sort by want it gone first and AI can do it second.
Cross out anything under 3 on either score and say why.
Then ask me how many times a week each of the top three happens and how many minutes it takes,
and work out the hours a month.

OPTIONAL: EVERY SCORE IN STANFORD'S SURVEY
Download these two files from https://huggingface.co/datasets/SALT-NLP/WORKBank/tree/main
  worker_data/domain_worker_desires.csv
  expert_ratings/expert_rated_technological_capability.csv
Attach both and paste:

These are survey files. For the job [official name], list each task with
the average "Automation Desire Rating", how many workers rated it,
the average "Automation Capacity Rating", and how many experts rated it.
Match the files on "Task ID". Flag any task with fewer than five workers.
Don't explain why people answered as they did: the scores don't say.
```
