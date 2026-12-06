# Checking Claude's engineering output
# Every answer from Claude is a draft. A qualified engineer checks it before it goes anywhere.

## What the rule-setters say (checked 2026-12-06)
- Anthropic: "Claude can occasionally produce responses that are incorrect or misleading." "Users should not rely on Claude as a singular source of truth and should carefully scrutinize any high-stakes advice given by Claude."
- Engineers Europe, Advice Note (2026): "AI outputs should be treated as preliminary inputs requiring verification, not as authoritative results."

## Calculations
- Work at least one number out by hand. Bracket example: 2,000 N x 150 mm = 300,000 N.mm; Z = 10 x 60 x 60 / 6 = 6,000 mm3; stress = 300,000 / 6,000 = 50 N/mm2.
- Check the units of every input. One length in metres among millimetres makes the answer 1,000 times off (0.05 instead of 50).
- Check the assumptions list. Is the load where Claude says it is? Is anything left out?
- Whether a result is acceptable for your material and design code is your decision, not Claude's.

## Specifications and drawings
- Open at least two of the clauses Claude cites and check they say what the checklist says.
- PDFs of 100 pages or fewer: Claude looks at text and pictures. 101 to 1,000 pages: text only, so drawings are missed. Split long drawing sets into smaller files.

## Datasheets and tables
- Pick two values and check them on the pages Claude names, units included.
- "Not stated" is a good answer. A value with no page is a value to chase.

## Before you upload anything real
- Check your employer's rules.
- Never upload a client's documents without permission.
- Look at the Model Improvement setting in Claude's Privacy Settings (Free, Pro and Max).
- Only attach files you trust: Anthropic warns that Claude "can be tricked into sending information from its context" by instructions hidden in files or websites.
- Add only connectors you trust.
