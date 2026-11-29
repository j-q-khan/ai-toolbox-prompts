# Full code: Fusion 360 with Claude: Set Up Autodesk's Official MCP Server

The words typed in this video and the setup checklist, written from Autodesk's help pages and Anthropic's connector listing (checked 2026-11-28). They were written from the docs, not run for this video.

### 1. fusion-claude-prompts.txt
```
# Paste each prompt on its own into a new chat in Claude Desktop, with the Autodesk Fusion connector installed.
# Fusion's desktop app must be open: Autodesk says the server is only available while Fusion is open.
# The lines starting with # are notes for you: don't paste them.
# Written from Autodesk's help page "Connecting to the Autodesk Fusion MCP Server", checked 2026-11-28.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

# Test 1, Autodesk's own check:
Create a 10 mm cube.

# Test 2, a first real part (made-up sizes, a new design only):
List the Autodesk Fusion tools you can see.
Then build a 40 mm test bracket in a new design named Test Bracket 40mm:
an L shape, two legs 40 mm long, 20 mm wide and 4 mm thick, with a 5 mm hole in each leg.
Change nothing else, and tell me the measured size when you're done.
```

### 2. fusion-claude-checklist.md
```
# Fusion 360 with Claude: setup checklist (facts checked 2026-11-28)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Fusion's desktop app (Autodesk's help pages call it Autodesk Fusion). The server doesn't work in the web client.
- [ ] Claude Desktop, Claude's app for Windows and Mac.
- [ ] Autodesk's setup page names no plans. On Fusion for personal use, check https://www.autodesk.com/products/fusion-360/personal first.
- [ ] Work files: follow your employer's rules. Anthropic: connecting grants Claude permission to access and potentially modify data in that service.

## In Fusion
- [ ] Open Preferences, then General, then API.
- [ ] Tick "Fusion MCP Server (runs locally on this device)". Save the change.
- [ ] Leave the port at 27182 (the default). If you change it, change it in every app that connects.

## In Claude Desktop
- [ ] Settings, then Connectors.
- [ ] Add (top right), then Browse connectors.
- [ ] Search "Fusion", select Autodesk Fusion (made by Autodesk, Anthropic verified), install it.
- [ ] No server address to type.

## Check it worked
- [ ] Settings, Connectors, Autodesk Fusion, Tool permissions: the tool list is filled in.
- [ ] New chat: "Create a 10 mm cube." A cube appears in your Fusion design.

## Connects but does nothing
- [ ] Is Fusion's desktop app open? The server is only available while Fusion is open.
- [ ] Is the Fusion MCP Server box still ticked?
- [ ] Did you change the port? Put it back to 27182, or change it in the connecting app too.

## Good habits
- [ ] Try new prompts in a new design. Keep a copy of any part you care about.
- [ ] After a Fusion update, look over Tool permissions again: Autodesk says the tool set may change between releases.
- [ ] Community Fusion MCP servers on GitHub are not Autodesk's. Read the README before installing anything.

Sources: help.autodesk.com Connecting to the Autodesk Fusion MCP Server ; help.autodesk.com Fusion MCP overview ; claude.com/connectors/autodesk-fusion ; support.claude.com/en/articles/11176164
```
