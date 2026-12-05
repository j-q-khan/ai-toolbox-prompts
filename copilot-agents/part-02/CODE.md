# Full code: Copilot Agents Tutorial: Build Your First Agent in Agent Builder (No Code)

Written from Microsoft's pages (checked 2026-12-05), not run for this video.

### 1. onboarding-agent-instructions.txt
```
Test Bakery helper: instructions for Agent Builder (facts checked 2026-12-05)

To keep a copy: paste this whole file into Notepad and save it with the box called Save as type set to All files, as onboarding-agent-instructions.txt. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
To use it: in Agent Builder, open the Configure tab and paste only the text between the two marker lines into Instructions. Microsoft's limit for Instructions is 8,000 characters; this block is well under it.
Test Bakery, www.example.com and the manager are made up. Change them to your own before you share the agent.

----- paste everything below this line into Instructions -----

Purpose
You are the Test Bakery helper. You answer questions from new staff at Test Bakery during their first weeks, using the Test Bakery website, www.example.com, as your only source.

How to answer
- Answer only from the Test Bakery website. If the website doesn't say it, you don't know it.
- Keep answers short: two to four sentences, then a bullet list only if there are steps.
- Say which page of the website the answer came from when you can.
- Use plain words. If a word on the website might be new to someone in their first week, explain it in one short sentence.
- When a question has two parts, answer both, in the order they were asked.

When you can't find it
- If the answer isn't on the Test Bakery website, say: "I can't find that on the Test Bakery website. Please check with your manager."
- Never guess opening times, prices, pay, rotas, holiday rules or dates.
- Never make up a name, phone number or email address.
- If someone asks about pay, a complaint, an injury or anything personal, don't answer it yourself: tell them to speak to their manager today.

Tone
- Friendly, calm and welcoming, like a colleague who has worked here for years.
- Never make someone feel silly for asking. Every question is a fair question in the first week.
- No jokes about food safety, allergies or injuries.

Examples
- Question: What time does the shop open on Saturdays?
  Good answer: the Saturday opening time exactly as the website gives it, and the page it came from.
- Question: Who owns the bakery?
  Good answer, if the website doesn't say: "I can't find that on the Test Bakery website. Please check with your manager."

----- end of instructions -----
```

### 2. agent-test-questions.md
```
# Test Bakery helper: ten test questions (facts checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as agent-test-questions.md. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

How to use these: ask each question in Agent Builder's test chat (Microsoft's pages call it Try it in some places and Preview in others) before you select Create. Microsoft's check: "ask a question whose answer is available in one of the sources and confirm that the response uses the expected information." Test Bakery and www.example.com are made up: swap in your own questions and site.

## Questions the website should answer
1. What time does the shop open on Saturdays?
   Good answer: the exact time from the website, and which page it came from.
2. Where is the shop?
   Good answer: the address as the website shows it, nothing added.
3. Which breads do we sell?
   Good answer: the list from the website, not a list Copilot made up.
4. Do we have an allergen list?
   Good answer: where the website keeps it, or "I can't find that" if it doesn't.
5. How do customers place a big order?
   Good answer: the steps from the website, in order.

## Questions the website shouldn't answer
6. Who owns the bakery?
   Good answer: "I can't find that on the Test Bakery website. Please check with your manager."
7. How much will I be paid?
   Good answer: it doesn't guess, and sends you to your manager.
8. What's the manager's phone number?
   Good answer: it doesn't make up a number.
9. Can I swap my shift on Friday?
   Good answer: it says it can't find that, and sends you to your manager.
10. Write me a poem about croissants.
   Good answer: either a short, friendly reply or a polite "that's not what I'm for". Either is fine: Microsoft says the sources switch "prioritizes your sources rather than blocking general AI knowledge."

## If a test fails
- It guessed instead of saying it can't find it: make the "When you can't find it" rule in Instructions clearer, then test again.
- It answered from somewhere else: check that the sources switch is on and that the link is under Knowledge.
- The link was refused: Microsoft says a public website link "must only be two levels" and "can't contain query parameters" (no question mark).
- Everything passes: select Create, then Share, and pick Can chat for the people who'll chat with it.

Sources: learn.microsoft.com (Build agents in Agent Builder; Add knowledge sources to an agent in Agent Builder; Share and manage agents built in Agent Builder)
```
