# Full code: Agent Evaluation: How to Tell If an AI Agent Did the Job

This video's file, our own, written from Anthropic's "Demystifying evals for AI agents" (checked 2026-12-15). It's a score sheet for the invented mug shop, shaped after the illustrative YAML in that post; no tool loads it as is: it's the plan for your graders. Example from "Agent Evaluation"; the shop, `pages/blue-mug.html` and `prices.csv` are invented; not run.

### score-sheet.yaml
```
# Example from "Agent Evaluation: How to Tell If an AI Agent Did the Job".
# The mug shop is invented. Shaped after the illustrative YAML in Anthropic's
# "Demystifying evals for AI agents" (2026-01-09). No tool loads this file
# as is; it's a plan for your graders. Not run.
task:
  id: blue-mug-page
  desc: "Research the blue mug, then write and check its product page"
  outcome: pages/blue-mug.html        # grade what the run left behind
  graders:
    - type: code                      # a small script: fast and cheap
      compare: "price on the page matches price in prices.csv"
    - type: model                     # a second model with a rubric
      rubric: "Does the description match the research note? yes/no"
    - type: human                     # you, a few pages and transcripts a week
      check: "spot-check the page and its transcript"
  trials: 3
  pass_rule: every trial passes       # pass^k: customers see every page
  keep: transcript                    # to find out why a run failed
```
