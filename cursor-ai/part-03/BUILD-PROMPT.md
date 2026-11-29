Paste this into Claude Code in an empty folder on your computer. It builds a small checker for a Cursor mcp.json file: it only opens and parses the file and lists the servers it names, and it never starts, installs or contacts any of them. Written for the Cursor AI series, checked 2026-11-28. Nothing here was run for the video.

Goal: build one Node.js script, check-mcp-json.js, that checks a Cursor mcp.json file without running anything in it, plus two small test files.
Steps, in order:
1. Before writing anything, tell me in three or four lines what you plan to create (the three file names and what the script prints), and wait for me to say yes.
2. Create check-mcp-json.js using only Node.js built-in modules (fs and path); no packages, no npm install, no network.
3. The script takes one argument, the path to an mcp.json file, and does this:
   - If the file is missing, print "Not found:" and the path, and exit with code 1.
   - Parse it as JSON. If that fails, print "Not valid JSON:" with the parser's message (it names the position of the problem), remind me to check for a missing comma, an extra comma after the last entry or a quote left open, and exit with code 1.
   - Check that the top level has an "mcpServers" object. If not, say so and exit with code 1.
   - For each server, print its name and its kind: "local" if it has "command", "remote" if it has "url", or "unknown: needs command or url" if it has neither.
   - For a local server, print the command and its args joined by spaces. For a remote server, print the url.
   - Print the names of any "env" or "headers" entries, but never their values. If a value doesn't start with "${env:", add a warning that it looks like a secret typed into the file and should be an environment variable instead.
   - If an args entry ends in "@latest", note that it will fetch whatever version is newest each time the server starts.
   - End with "Checked only: no server was started."
4. Never run, start, install or fetch any command, package or URL found in the file, and never print a value from env or headers.
5. Create good-mcp.json, containing exactly this:
   {
     "mcpServers": {
       "playwright": {
         "command": "npx",
         "args": [
           "@playwright/mcp@latest"
         ]
       }
     }
   }
6. Create broken-mcp.json: the same text with one extra comma after the closing bracket of "args".
7. Run node check-mcp-json.js good-mcp.json and node check-mcp-json.js broken-mcp.json once each, and show me both outputs.
Safety: work only in this folder; don't open or change any other mcp.json on my computer unless I give you its path; don't download, install or start anything except running the checker on the two test files.
Output: the three file paths and the two outputs.
