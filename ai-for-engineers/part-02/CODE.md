# Full code: Claude for Engineering: Calculations, Drawings and Reports You Still Check



### 1. engineering-project-instructions.md
```
# Project instructions: Engineering drafts
# Paste everything below the line into Claude: Projects, then New Project,
# then Set project instructions, then Save instructions.
# ------------------------------------------------------------------
You help me draft engineering work. Everything you give me is a draft that a qualified engineer will check.

For every answer:
1. Show your working, step by step.
2. Put units on every number. Convert all inputs to one unit system (SI, millimetres and newtons unless I say otherwise) before calculating, and say that you did.
3. List every assumption before the answer.
4. Use code execution for any arithmetic, and give me the formulas you used.
5. When you take something from an attached file, give the page or clause number.
6. If information is missing, write "not stated" and ask me. Don't guess and don't fill gaps from memory.
7. Never say a design passes, complies with a code, or is ready for construction.
8. End every answer with: "Draft for checking by a qualified engineer. Not checked, not for construction."
```

### 2. three-engineering-prompts.md
```
# Three engineering prompts (invented data only)
# Paste each prompt into a new chat inside your Engineering drafts Project.
# Jobs two and three need a file: download car-park-spec.txt and
# regulator-datasheet.txt from this folder (click Download raw file on each
# file's page), then attach it with the + button, then Add files or photos.

## Job one: a bracket calculation (no file needed)
Calculate the bending moment and the bending stress for this made-up steel bracket: a flat bar 10 mm thick and 60 mm deep, fixed at one end, with a 2 kN load 150 mm from the support. Use code execution for the arithmetic. Show every step, put units on every number, list your assumptions first, and give me a spreadsheet I can download with the inputs and formulas.

## Job two: a spec into a checklist (attach car-park-spec.txt)
From the attached spec, make a checklist of everything the contractor has to provide or prove, with the clause number for every item. Then make a second list of anything the spec leaves out that a site team would normally expect to find.

## Job three: a datasheet into a parts table (attach regulator-datasheet.txt)
From the attached datasheet, make a table with four columns: parameter, value, units, and the page it came from. Cover input voltage, output voltage, maximum output current, dropout voltage, operating temperature and package. Write "not stated" where the datasheet doesn't give a value; don't fill gaps from memory.
```

### 3. car-park-spec.txt
```
INVENTED SPECIFICATION FOR PRACTICE ONLY. Not a real building, client or site.
Two-storey car park, Test Site A: structural works specification (extract)

Page 1
1 General
1.1 This extract covers the reinforced concrete frame and the upper deck.
1.2 The contractor shall submit a method statement for each activity before starting it.

Page 2
3 Concrete
3.1 All concrete shall be supplied by a certified ready-mixed supplier.
3.2 Deck and column concrete shall be strength class C32/40.
3.3 The contractor shall make and test cube samples for every 50 cubic metres placed, and submit the results within 7 days of testing.
3.4 Nominal cover to the top reinforcement of the upper deck shall be 45 mm.

Page 3
4 Upper deck
4.1 The upper deck shall receive a waterproofing membrane from the approved list.
4.2 Expansion joints shall be placed where the drawings show them.
5 Drainage
5.1 The upper deck shall drain to the outlets shown on the drawings.

Page 4
6 Handover
6.1 The contractor shall give 14 days' notice before handover.
6.2 Handover documents shall include as-built drawings, test certificates and the membrane warranty.
```

### 4. regulator-datasheet.txt
```
INVENTED DATASHEET FOR PRACTICE ONLY. VR-TEST-33 is not a real part.
VR-TEST-33: 3.3 V linear voltage regulator

Page 1: Overview
Input voltage range: 4.5 V to 15 V
Output voltage: 3.3 V, plus or minus 2%

Page 2: Electrical characteristics
Maximum output current: 800 mA
Dropout voltage: 1.1 V typical at 800 mA

Page 3: Operating conditions and package
Operating junction temperature: -40 °C to 125 °C
Package: SOT-223
```

### 5. checking-claude-output.md
```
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
```
