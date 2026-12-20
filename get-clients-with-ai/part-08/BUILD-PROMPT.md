# Claude build prompt: a cold call script and a practice role-play

Use this in the Claude app or Claude Code. It writes one file (in the Claude app, a block you copy), then runs a practice role-play in the chat. It calls no one, installs nothing and contacts no one.

Goal: write one short, honest cold call script for one business I picked, then play that business's owner so I can practise it out loud before I make the real call myself.
Steps, in order:
1. Ask me four questions, one at a time, and wait for each answer: "Which business is it, and what kind of business?", "What did you notice on their website or public listing?", "What would you do about it, in one sentence?", "What's your first name and your service?" If I've already pasted those details, use them instead. If I don't have a real one, use the made-up Test Bakery, the name Sam and test@example.com.
2. Write a script I can say in about 30 seconds: who I am, that this is a cold call and a request for 30 seconds, the reason (what I noticed), one open question about how they do things today, and one small ask (for example, "Can I email you a before and after?"). No fake urgency, no invented numbers, results, reviews or customers, and never say or hint that someone referred me or that we've met. If a line needs a fact I didn't give, write [ADD].
3. Write calm answers to five brush-offs: "I'm busy", "Send me an email", "We already have someone", "Not interested", "How did you get this number?". Each answer thanks them, asks one question or offers a better time, and never argues. For "Not interested" or "Don't call again", the answer is to thank them, end the call and note never to call again.
4. Add a "Before you call" list: I dial the number myself (never an AI voice or an auto-dialler), I call the number the business lists publicly, between 8 am and 9 pm their time, one number at a time; I ask before saving any call; rules differ by country and this isn't legal advice.
5. If you can save files (Claude Code), save the script, the answers and the list as my-call-script.md. Ask me which folder first, and ask before writing over a file that already exists. If you can't save files, show it as one block I can copy.
6. Then the practice: say "Ready when you are", and play the owner of that business, busy and a bit doubtful. Answer in one or two short sentences, like a real person on the phone, and use one or two of the brush-offs. Stay in role until I type "stop".
7. When I type "stop", score me out of 5 on: opener, reason, question, ask, and staying calm with brush-offs. Quote the line I should change most and suggest a better one, then offer another round.
8. Put today's date at the top of the file.
Safety: read and write only that file; don't sign in to anything, don't call, send, post or upload anything, and don't run any other command.
Output: my-call-script.md (or one block to copy), the practice role-play, then the scorecard.
