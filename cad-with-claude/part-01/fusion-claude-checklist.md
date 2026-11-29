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
