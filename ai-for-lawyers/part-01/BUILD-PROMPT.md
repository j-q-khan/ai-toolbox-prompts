# Claude build prompt: AI for Lawyers, Part 1 (facts checked 2026-12-12)

Paste this into Claude Code in a new, empty folder. It writes a small citation checker in Python that sends an invented draft's text to CourtListener's Citation Lookup API with your own token and lists every citation as found, not found or ambiguous, for a person to check by hand. It writes three files in that folder and changes nothing else.

Goal: make check_citations.py, a small command-line tool that lists every case citation in a text file as found, not found or ambiguous, using CourtListener's Citation Lookup API, so a person can then open each case in the source and confirm the quoted words.
Inputs: a plain text file given on the command line, and my CourtListener API token in the environment variable COURTLISTENER_TOKEN. Never print, log or save the token. If the variable is missing, stop with a one-line message saying how to set it.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If check_citations.py, test-draft.txt or README.txt already exists, stop and tell me.
2. Write test-draft.txt: a short invented demand letter from a made-up bakery to a made-up supplier about late deliveries, with three citations in the usual volume, reporter, page form. Use citations of real, well-known U.S. Supreme Court cases for two of them and one made-up citation for the third, and put a line at the top saying "Invented test text".
3. Write check_citations.py using Python and the requests library (ask me before installing anything). It reads the file, refuses files over 64,000 characters, and sends the text in one POST request to https://www.courtlistener.com/api/rest/v4/citation-lookup/ with the header Authorization: Token followed by the token, and the text as the form field named text.
4. For each result, print the citation as written, then one of: FOUND (status 200, with the case name and its CourtListener link), NOT FOUND (404), AMBIGUOUS (300, with the possible matches), UNKNOWN REPORTER (400) or NOT CHECKED (429, over the per-request limit).
5. End with a line saying: "Found only means the case exists. Open every case in the source and confirm the quoted words before filing. Statutes and law journals are not checked."
6. Handle a failed request, a timeout or a non-JSON reply with a clear one-line message and exit with an error code. Don't retry in a loop.
7. Write README.txt: what the tool does, how to set COURTLISTENER_TOKEN on Windows and on a Mac, how to run it on test-draft.txt, and that it is not legal advice.
8. Send nothing anywhere except the one request to CourtListener, and use no real client, person or matter.
Safety: test text only; never put client documents into it until your firm has approved that; don't install anything without asking; don't overwrite any file.
Output: check_citations.py, test-draft.txt and README.txt in this folder, and a three-line note saying what you made and how to run it.
