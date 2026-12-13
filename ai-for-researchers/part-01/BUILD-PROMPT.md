# Claude build prompt: AI for Researchers, Part 1 (facts checked 2026-12-13)

Paste this into Claude Code in a new, empty folder. It writes a small Python script that takes the DOIs you type in, looks each one up in OpenAlex's free public API, and lists the title, year, journal and whether it was found, so you can then open and check each paper by hand. No key or account is needed. It writes three files in that folder and changes nothing else.

Goal: make check_dois.py, a small command-line tool that looks up each DOI I type in OpenAlex's free API and prints, for each one, FOUND with the title, year and journal, or NOT FOUND, so I can then open every paper myself and check it before citing it.
Inputs: DOIs typed at a prompt, one per line, ending with an empty line; or a plain text file of DOIs, one per line, given on the command line. No API key is needed for this. If an environment variable named OPENALEX_API_KEY is set, send it as the api_key query parameter, and never print, log or save it.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If check_dois.py, test-dois.txt or README.txt already exists, stop and tell me.
2. Write test-dois.txt with a first line saying "Test list: one public dataset DOI and two invented DOIs", then three lines: 10.24432/C56C76 (the public Iris dataset at the UCI Machine Learning Repository), 10.0000/invented-001 and 10.0000/invented-002 (invented, so they should come back NOT FOUND).
3. Write check_dois.py using Python and the requests library (ask me before installing anything). Clean each line: trim spaces, drop a leading https://doi.org/ or doi: if present, skip empty lines and lines starting with the word Test, and refuse more than 50 DOIs at once.
4. For each DOI, send one GET request to https://api.openalex.org/works/https://doi.org/ followed by the DOI, with a 20-second timeout and a pause of about a tenth of a second between requests.
5. On status 200, print FOUND, the DOI, the title (display_name), publication_year, and the journal or source name from primary_location, source, display_name (print "no source listed" if it is missing). On 404, print NOT FOUND and the DOI. On any other status, print CHECK BY HAND with the status code.
6. End with a line saying: "Found only means OpenAlex has a record. Open every paper and check it says what you cite it for, before it goes in your review."
7. Handle a failed request, a timeout or a non-JSON reply with a clear one-line message for that DOI and carry on with the next one. Don't retry in a loop.
8. Write README.txt: what the tool does, how to run it with Python on Windows and on a Mac, how to run it on test-dois.txt, and that OpenAlex's data is free and casual use of its API needs no key.
Safety: use only public or invented DOIs while testing; send nothing anywhere except the lookups to api.openalex.org; don't install anything without asking; don't overwrite any file.
Output: check_dois.py, test-dois.txt and README.txt in this folder, and a three-line note saying what you made and how to run it.
