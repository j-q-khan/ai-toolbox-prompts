```text
1. CHECK MY LADDER (paste the filled-in sheet)
Here is my price ladder for one job: [paste the filled-in sheet].
Ignore the made-up example at the bottom. If I pasted no ladder, ask me for it first.
Use only what's in it, and never guess. Where a price, link, date, search or
"what it leaves out" is blank, write MISSING and ask me for it.
"By hand" needs no price or link, and "none found" is an answer, not a blank.
Then suggest one of three, even if something is MISSING, and tell me what could change it.
If nobody charges at any step, suggest skip. A MISSING price doesn't mean nobody charges.
If an option already does the whole job for my buyer, suggest a narrower buyer
or a smaller job, and give me three to check.
If people pay but every option leaves out the same piece
a narrow buyer needs, suggest build, name the piece, and tell me what would prove you wrong.
Never say nobody does it. Say we didn't find one.

2. TURN MY WORDS INTO THE BUYER'S
Here is how I'd describe my idea: [one sentence].
Here is what one buyer told me, word for word: [paste it, no names].
Underline the words in my sentence that the buyer never used.
Write five searches in the buyer's words. You may add "app" and the kind of buyer.
Don't add any words of your own about AI, tools or analysis.
If I marked it GUESS, remind me to ask a real buyer.

OPTIONAL: WATCH A RIVAL'S PRICE PAGE (changedetection.io)
From the project's own guide, checked January 2, 2027. We haven't run it.
Skip this if you've never used Docker, a program that runs other programs
in a sealed box. A calendar reminder each month does the same job by hand.
First install Docker Desktop and open it: https://docs.docker.com/get-started/get-docker/
Then paste this one line, from the project's guide, into PowerShell on Windows
or Terminal on a Mac. It keeps the tool on your own computer:

docker run -d --restart always -p "127.0.0.1:5000:5000" -v datastore-volume:/datastore --name changedetection.io docker.io/dgtlmoon/changedetection.io

Then open http://127.0.0.1:5000 in your browser.
1. Open Settings. On the General tab, set a password and save. It starts without one.
2. Back on the first page, paste the web address of one rival's price page
   into the box and press Watch.
3. Open this page again each month to see what changed.
It can only check while your computer is on and Docker Desktop is running.
Rather not install it? The project's own hosted plan was $8.99 a month when checked.
If it says port 5000 is in use (common on a Mac, where AirPlay uses it), paste the
removal line below, change the first 5000 in the long line to 5050, paste that,
and open http://127.0.0.1:5050 instead.
To remove it: docker rm -f changedetection.io
Your saved pages stay. Pasting the long line again brings it back.
Keep the 127.0.0.1 part, and never put it on the open internet.
Use 0.71.5 or newer. Older versions have published security flaws. To update: docker pull docker.io/dgtlmoon/changedetection.io, then the removal line, then the long line.
https://github.com/dgtlmoon/changedetection.io
```
