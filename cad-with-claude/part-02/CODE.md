# Full code: Onshape with AI: The AI Advisor and Onshape's MCP for Claude

The words typed in this video and the setup checklist, written from Onshape's tech tip, help pages and developer docs (checked 2026-11-29). They were written from the docs, not run for this video.

### 1. onshape-claude-prompts.txt
```
# Paste each prompt on its own into Claude Code, after adding Onshape's FeatureScript MCP Server (see the checklist).
# Replace [URL] with the link to a new Onshape test document. On the Free plan every document is public: keep it free of anything private.
# Every tool call counts toward your yearly Onshape API limit (2,500 calls per user on Free and Standard, checked 2026-11-29).
# The lines starting with # are notes for you: don't paste them.
# Written from Onshape's tech tip "How to Connect the FeatureScript MCP Server and Claude Code", checked 2026-11-29.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

# Test 1, Onshape's own check:
Create a new Feature Studio named FS1 in this document: [URL]

# Test 2, a first custom feature (made-up sizes, a test document only):
In this Onshape document: [URL]
create a new Feature Studio named Mounting Tab Test.
In it, write a simple custom feature called Rounded Mounting Tab:
a flat tab with one rounded end and one hole, with inputs for length (30 mm), width (20 mm), thickness (4 mm) and hole diameter (5 mm).
Explain each line in plain words.
Stop before adding it to any Part Studio, and wait for me.

# Only if your company has its own Onshape API allocation (from Onshape's tech tip):
Use the Onshape company API allocation, not my user API allocation
```

### 2. onshape-claude-checklist.md
```
# Onshape with AI: setup checklist (facts checked 2026-11-29)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## AI Advisor
- [ ] Open an Onshape document owned by you or your company (the AI Advisor is only visible there).
- [ ] Click the AI Advisor icon on the Document panel. The panel opens on the left.
- [ ] Type in the Prompt box and press Enter. Reference links open the source in a new tab.
- [ ] Off track? Refresh the browser window to start over.
- [ ] Plans: all except Onshape Government. On by default for Company and Classroom, off by default for Enterprise (an admin turns it on).

## Before you add the FeatureScript MCP Server
- [ ] Claude Code installed (Claude Code for Beginners, install video: https://youtu.be/5yBX_yAKP7o).
- [ ] Onshape's pages listed no price or eligible plans for the server on 2026-11-29: look at the App Store listing first.
- [ ] Professional or Enterprise: an admin enables Onshape Labs first.
- [ ] Free plan: non-commercial use only, and every document is public. Keep private work off it.

## Subscribe in Onshape
- [ ] Sign in, open the Onshape App Store, search "FeatureScript MCP Server", click Subscribe.
- [ ] Application Settings: check that Onshape appears in the list.

## Windows only: add one folder to Path
- [ ] Windows key, type environment variables, choose Edit the system environment variables.
- [ ] Click Environment Variables (bottom right), select Path, click Edit, then New.
- [ ] Type C:\Users\USERNAME\.local\bin with your own user name in place of USERNAME. Click Save, then OK.

## Add the server to Claude Code
- [ ] Open PowerShell (Windows) or Terminal (Mac) and paste Onshape's line:
      claude mcp add --transport http onshape https://fs-mcp.labs.onshape.app/mcp
- [ ] Type claude and press Enter. Follow the prompts; click Authorize in the browser; go back to the terminal and press Enter to confirm.
- [ ] Inside Claude Code, type /mcp and follow the prompts to connect your Onshape account. Press Escape to get back.

## Check it worked
- [ ] Make a new test document and copy its link.
- [ ] In Claude Code: Create a new Feature Studio named FS1 in this document: [URL]
- [ ] FS1 appears in your document.
- [ ] "Tools are unavailable"? Type /mcp again and reconnect.

## Good habits
- [ ] Every tool call counts toward your yearly API limit (2,500 per user on Free and Standard). Over the limit: error 402. Check your usage in Onshape.
- [ ] Check generated code for accuracy and manufacturability: Onshape Labs is early access.
- [ ] Feature wrong? Describe it like you'd tell a colleague ("The holes are on the wrong face.").
- [ ] Community Onshape MCP servers on GitHub are not Onshape's. Read the README before installing anything, and never put API keys directly in code.

Sources: cad.onshape.com/help AI Advisor ; onshape.com tech tip Connect the FeatureScript MCP Server and Claude Code ; onshape.com FeatureScript MCP and Onshape Labs pages ; onshape-public.github.io/docs/auth/limits ; onshape.com/en/pricing
```
