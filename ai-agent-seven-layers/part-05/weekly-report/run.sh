#!/bin/sh
# One scheduled run of the weekly report agent.
# Nobody is watching, so it can't ask.
cd "$(dirname "$0")"
claude -p "Run the weekly sales report." \
  --model claude-opus-5-6 \
  --max-turns 25 \
  --max-budget-usd 1 \
  --permission-prompts none \
  --output-format json > out/last-run.json
