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
