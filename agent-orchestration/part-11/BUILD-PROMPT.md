Paste this into Claude Code or another AI assistant. It drafts one small score sheet; it doesn't start any agent or run anything. Written from Anthropic's "Demystifying evals for AI agents" (January 9, 2026, checked 2026-12-15). Nothing here was run for the video.
Goal: help me check whether my agents did the job, using the score sheet from "Agent Evaluation" (the mug shop example) as the model: grade what the run left behind, and keep the transcript for finding out why a run failed.
Steps, in order. Ask me before changing any file:
1. Ask me what one job my agents do, from start to finish, and what should exist when it's done (a file, a page, a row in a database). That's the outcome to grade.
2. For that outcome, suggest one code-based check a small script could make (a value matches, a file exists, a test passes). Ask me which to keep.
3. Suggest one or two things only a person or a second model could judge, and write each as a short rubric line, a yes-or-no question. Tell me, as text only, that a model grader should be checked against my own judgement before I trust it.
4. Ask me how many times to run the job (three is a fine start), and whether one good run is enough or every run must pass. Explain pass@k (at least one of k tries passed) and pass^k (every try passed) in one line each.
5. Draft score-sheet.yaml in the shape of the video's example (score-sheet.yaml in the same GitHub folder as this prompt), with my task, my graders and my pass rule, and show it to me. Save it only after I say yes. Tell me, as text only, that no tool loads this file as is: it's a plan for the scripts and checks I write next.
6. Tell me, as text only, to start with twenty to fifty small tasks taken from real failures, and to look over a few transcripts every week.
Safety: change only the file I approve, start no agent, run no commands other than read-only file checks, print no secret values, and send nothing anywhere. If a step fails, stop and tell me.
Output: the score-sheet.yaml I approved.
