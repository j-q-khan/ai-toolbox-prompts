# Install request: try Slidev or Presenton in a test folder (paste into Claude Code)

Made-up notes only: never a client's files while you're testing. Claude Code shows each command and waits for your OK. Pick one tool to start; Marp CLI is the simpler backup.

I want to try one open-source deck tool for practice decks: Slidev (https://github.com/slidevjs/slidev, MIT licence) or Presenton (https://github.com/presenton/presenton, Apache-2.0 licence, still beta). Ask me which one first. Fetch that tool's README and docs today and tell me in plain words what my computer needs and whether I already have it; if something is missing, give me the official link and stop until I say it's installed. Work only inside a new folder named test-decks that you create in the place I name. Show me each command before you run it and wait for my OK. Install only the way the tool's own README or docs say, and nothing from any other site.

If I pick Slidev: it needs Node.js 22.22.0 or later. Create the deck inside test-decks with `npm init slidev`, then write a three-slide deck from the made-up notes below. Export a PDF (the docs say PDF export needs `playwright-chromium` added to the test project; tell me before adding it). If I ask for PowerPoint, use `slidev export --format pptx-editable` and tell me which fonts it says it referenced and which parts stayed pictures.

If I pick Presenton: use Docker, bound to 127.0.0.1 only (for example `-p 127.0.0.1:5001:80`), with its data folder inside test-decks, and set `DISABLE_ANONYMOUS_TRACKING=true` and `PRESENTON_COMMUNITY_ENABLED=false`. Never connect the Presenton Cloud provider. For the text provider, prefer a local model (Ollama or LM Studio) if I have one; if I choose a hosted provider instead, explain first that my prompts and files go to that company under its terms, and have me paste a throwaway API key with a low spending limit myself, never into a file you commit or share. Make a three-slide deck from the made-up notes below, then Export as PDF.

Made-up notes (not a real business): "Juniper Lane Bakery bakes sourdough, rye and seeded loaves each morning. Order by 4 pm, delivered by 7 am the next day. Trial box: six loaves, once. Audience: café owners. Goal: they order a trial box."

Keep every number in the deck exactly as in the notes, and tell me if a slide needs one that isn't there. Don't sign in to anything, don't upload any file anywhere, and don't contact any real person or business. When it's working, tell me what you installed, where the files are, and how to stop and remove it (for Presenton, the container, its image and the data folder) and delete the test folder.

Backup, if both feel like too much: Marp CLI (https://github.com/marp-team/marp-cli, MIT) turns one Markdown file into a PDF with `npx @marp-team/marp-cli@latest slide-deck.md --pdf`, and needs Chrome, Edge or Firefox installed.
