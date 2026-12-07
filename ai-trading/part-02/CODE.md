# Full code: Claude for Trading: Research a Stock and Write a Trading Plan (Beginners)

This video's files, written from Anthropic's help pages and Usage Policy (checked 2026-12-06), not run. Education only, not financial advice.

### 1. research-prompt.md
```
# Research prompt: a company's public facts (checked 2026-12-06)

Education only, not financial advice. Use it in Claude with web search turned on (the "+" button, then "Web search"), ideally inside a Project for this one company.

## Project instructions (paste into "Set project instructions", then "Save instructions")

You're helping me learn how to research a company for practice (paper) trading. Stick to facts from sources you can link, and give the date of every fact. If you can't find something, write "not stated" instead of guessing. Never tell me what to buy, sell or hold, never give a price target or a prediction, and never name a stock I didn't name. When I make a decision, ask me questions about it instead of judging it.

## Research prompt (paste into a new chat, with the company's name)

I'm learning to research companies for practice trading. The company is: [COMPANY NAME]. It's an example to learn on, not a pick.
Using web search, tell me, in plain words a beginner can follow:
1. What the company sells, and who buys it.
2. How it makes its money: its main sources of sales.
3. What has changed in the last twelve months: new products, leadership, lawsuits, big news.
4. Who its main competitors are.
5. When its next earnings report is due, if the company has said.
Rules: link the source for every fact and give its date. Prefer the company's own pages and its official filings over news stories, and news over forums. Write "not stated" where you can't find something. Don't give a rating, a price target or an opinion on whether to buy.

## Annual report prompt (attach the PDF with "+", then "Add files or photos")

This is the company's latest annual report. List:
1. The risks the company names itself, in a short line each.
2. How its sales changed over the year, in its own words.
3. Anything it says that surprised you, or that contradicts the web research above.
Give the PDF page number (as my PDF viewer shows it) for every answer.
```

### 2. trading-plan-template.md
```
# Trading plan template (checked 2026-12-06)

Education only, not financial advice. For practice (paper) trading only, with pretend money. You write every answer; Claude only asks the questions and marks the gaps.

## How to use it with Claude

Paste this whole file into a new chat in your company's Project, then add:
"Interview me with this template, one question at a time, using the research in this Project. Fill it in with my answers only. Don't suggest a price, a size or a date, and don't tell me whether to buy. At the end, show the plan on one page and mark every part I left empty or vague."

## The plan

Company: [COMPANY NAME] (an example to learn on, not a pick)
Date written: [DATE]
Practice account only: yes

1. Why I'd get in (one sentence, from the research):
   [YOUR REASON]

2. Exit rules, decided now:
   - If it goes badly, I get out when: [YOUR RULE]
   - If it goes well, I get out when: [YOUR RULE]
   - If neither happens, I review it on: [DATE]

3. Position size (how much goes into this one trade):
   - A small, fixed share of my practice money: [YOUR SHARE]
   - The most I'd let this one trade lose: [YOUR LIMIT]

4. What would prove me wrong (the thing that would show my reason was mistaken):
   [WHAT WOULD PROVE ME WRONG]

5. What I'll check before I act (news, the next earnings report date):
   [YOUR CHECKS]

## Claude's gap check (Claude fills this in)
- Empty or vague parts:
- Is there an exit for when it goes badly? yes / no
- Does "what would prove me wrong" match the reason in part 1? yes / no
```

### 3. journal-prompt.md
```
# Trading journal prompt (checked 2026-12-06)

Education only, not financial advice. Use it after each practice (paper) trade, in the same Project as your plan. Save each week's journal in the Project's knowledge, so every new chat can see it.

## Journal entry (fill in, then paste below the prompt)

Date:
Company:
What I did (got in, got out, or waited):
Why I did it, in one sentence:
Which part of my plan this followed, or broke:
How I felt at the time (calm, rushed, worried, excited):
What I'd do differently:

## Prompt

Here's my journal entry for a practice trade. Compare it with my trading plan in this Project, and tell me:
1. Which of my own rules I kept to, and which I didn't.
2. Whether I acted on my plan's reason, or on something else (news, a hunch, fear, excitement).
3. One question I should answer before my next practice trade.
Don't tell me whether the trade was good or whether it made money, don't suggest a new trade, and don't tell me to buy or sell anything. If I didn't write a plan first, say so and stop.
```
