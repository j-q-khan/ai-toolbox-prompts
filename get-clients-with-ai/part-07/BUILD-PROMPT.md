# Claude build prompt: one honest cold email to one business you picked

Use this in the Claude app or Claude Code. It writes one file (in the Claude app, a block you copy). It sends nothing, installs nothing and contacts no one.

Goal: write one short, honest cold email to one business I picked, that I will check and send myself.
Steps, in order:
1. Ask me five questions, one at a time, and wait for each answer: "Which business is it, and what kind of business?", "What did you notice on their website or public listing?", "What would you do about it, in one sentence?", "What's your name, your service and the email you send from (your own domain)?", "Where do you get post (a street location or a registered post office box)?" If I've already pasted those details, use them instead. If I don't have a real one, use the made-up Test Bakery, test@example.com and a placeholder location marked [ADD].
2. Write one email, about 80 to 120 words, in plain text: an honest title that says what the email is about (no "Re:", no fake urgency), two or three sentences on what I noticed and how I'd fix it, one small question, then my name and service.
3. Make it clear the email is an offer of my service. Add an opt-out line, like "Reply 'no thanks' and I won't write again", and my postal location at the bottom.
4. Use only what I told you. Don't invent numbers, results, reviews, customers or a mutual contact. Never say or hint that someone referred me or that I've worked with them before. If a line needs a fact I didn't give, write [ADD] instead.
5. Write one polite follow-up of two or three sentences that I could send a week later if there's no reply, and a note that after that I stop.
6. Add a "Before you send" list: every fact checked, it sounds like me, sent from my own domain with SPF, DKIM and DMARC set up, opt-out line and postal location there, one email to one business, and a reminder that a "no thanks" must be honoured within 10 business days and that rules differ by country (this isn't legal advice).
7. If you can save files (Claude Code), save it all as my-cold-email.md. Ask me which folder first, and ask before writing over a file that already exists. If you can't save files, show it as one block I can copy.
8. Put today's date at the top.
Safety: read and write only that file; don't sign in to anything, don't send, post or upload anything, and don't run any other command.
Output: my-cold-email.md (or one block to copy), then a two-line summary.
