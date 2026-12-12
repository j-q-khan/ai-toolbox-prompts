# Claude build prompt: Zotero AI: Connect Zotero to Claude With an MCP Server

Part 4 of the Zotero and AI Research series. Copy everything below the line into Claude Code.

What it builds: the Claude Desktop config for zotero-mcp 0.3.3 (local mode, no key), three made-up test items, and the setup, test and removal steps, in an empty folder.
What you need: Zotero 10, Claude Desktop, uv, and Claude Code (Anthropic's coding assistant) if you want it to write the files; otherwise copy them from CODE.md.
Safety: it writes three files in an empty folder and nothing else; it never opens your Zotero library, Zotero's data folder or Claude Desktop's config file; it installs and runs nothing.
Use this if you already use Claude Code, Anthropic's coding assistant; otherwise copy the three files from CODE.md. Paste everything below the line into Claude Code, started in a new, empty test folder (for example zotero-claude-test). It writes three plain files in that folder and nothing else: it never opens, reads or changes your Zotero library, Zotero's data folder or Claude Desktop's config file, and it installs and runs nothing. You do every step in Zotero and Claude Desktop yourself, starting in a test profile of made-up items. Written from the makers' docs, checked 2026-12-12. Nothing here was run for the video.

---

Goal: write the three files I need to connect Zotero to Claude Desktop with the read-only zotero-mcp server by kujenga, fixed at version 0.3.3, in local mode with no API key, and to try it first on a test profile of made-up items.
Steps, in order:
1. Confirm the folder you're in is empty. If it isn't, list what's there and stop.
2. Write claude_desktop_config.json with exactly this text, unchanged:
```json
{
  "mcpServers": {
    "zotero": {
      "command": "uvx",
      "args": ["zotero-mcp@0.3.3"],
      "env": {
        "ZOTERO_LOCAL": "true"
      }
    }
  }
}
```
3. Write test-items.ris with exactly this text, unchanged:
```text
TY  - JOUR
TI  - TEST ITEM, not a real source: Practice article about reading habits
AU  - Example, Test
PY  - 2026
JO  - Practice Journal (not real)
AB  - Made-up abstract for testing a Zotero search. It mentions note-taking and reading habits.
N1  - Made-up test item for trying Claude with Zotero. Delete when done.
ER  -

TY  - JOUR
TI  - TEST ITEM, not a real source: Practice article about note-taking
AU  - Example, Test
PY  - 2025
JO  - Sample Studies Journal (not real)
N1  - Made-up test item for trying Claude with Zotero. Delete when done.
ER  -

TY  - BOOK
TI  - TEST ITEM, not a real source: A Practice Book for Zotero
AU  - Example, Test
PY  - 2024
PB  - Example Press (not real)
N1  - Made-up test item for trying Claude with Zotero. Delete when done.
ER  -
```
4. Write zotero-claude-setup-and-remove.txt with exactly this text, unchanged:
```text
ZOTERO + CLAUDE DESKTOP: SET UP, TEST AND REMOVE (zotero-mcp 0.3.3 by kujenga, local mode)
Facts checked 2026-12-12, from the makers' docs. Written for this video, not run.

WHAT IT IS
- zotero-mcp by kujenga: https://github.com/kujenga/zotero-mcp (MIT licence, one developer).
- Three tools only: zotero_search_items, zotero_item_metadata, zotero_item_fulltext. No code that writes to Zotero.
- Fixed at version 0.3.3 (PyPI, December 7, 2026). It only changes when you change that number yourself. GitHub's Releases page may still list 0.3.2; PyPI and the git tags have 0.3.3. The pin fixes this server's own code; uvx still fetches the libraries it uses (such as mcp and pyzotero) at their newest allowed versions.
- NOT the same as 54yyyu/zotero-mcp (PyPI name zotero-mcp-server), which can also add, edit and delete items. Both give a command called zotero-mcp. Never put both in one config, and never copy that one's config lines into this one.
- Zotero has no built-in AI chat. Anything Claude says about your library comes through this server.

YOU NEED
[ ] Zotero 10: https://www.zotero.org/download/
[ ] Claude Desktop: https://claude.ai/download
[ ] uv (it provides the uvx command that fetches and starts the server): https://docs.astral.sh/uv/getting-started/installation/
    Windows (PowerShell): powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    Mac: curl -LsSf https://astral.sh/uv/install.sh | sh    (or: brew install uv)

1. TRY IT FIRST ON A TEST PROFILE (recommended)
Zotero's docs: "Zotero allows you to create multiple profiles, each with its own settings and associated data directory. This is an advanced configuration and not recommended for most users". A test profile means Claude meets only made-up items first.
[ ] Quit Zotero.
[ ] Windows: press Windows+R, paste "C:\Program Files (x86)\Zotero\zotero.exe" -P and press Enter. If that path isn't found, right-click your Zotero shortcut, choose Open file location, and use that zotero.exe path with -P instead.
    Mac: open Terminal, paste /Applications/Zotero.app/Contents/MacOS/zotero -P and press Return.
[ ] In the Profile Manager, choose Create Profile, name it Zotero test, and start Zotero with it.
[ ] CHECK: My Library must be EMPTY. If you see your own items, stop and change nothing in that window. Zotero's docs say a new profile sometimes opens the existing data directory; their fix is to make a new, empty folder and point this test profile to it in Settings, Advanced, Files and Folders (Data Directory Location). Restart and check again that My Library is empty.
[ ] File, then "Import...", then "A file", and pick test-items.ris. Three TEST ITEM entries appear.
[ ] Still in the test profile: Settings, Advanced, tick "Allow other applications on this computer to communicate with Zotero".
    (Windows: Edit, then Settings. Mac: Zotero, then Settings.)

2. ADD THE SERVER TO CLAUDE DESKTOP
[ ] Install uv (above). Then quit Claude Desktop completely, so it can find uvx when it starts again.
[ ] Open Claude Desktop's config file: Settings, then the Developer tab, then Edit Config. The MCP docs say to open Settings from the Claude menu in your system's menu bar, not the settings inside the Claude window. Newer Claude Desktop layouts may move this; you can also open the file directly:
    Windows: %APPDATA%\Claude\claude_desktop_config.json
    Mac: ~/Library/Application Support/Claude/claude_desktop_config.json
[ ] FIRST save a copy of that file next to it, named claude_desktop_config.backup.json.
[ ] If the file is empty, or holds only {}, paste the whole of claude_desktop_config.json from this video's files.
    If it already has "mcpServers", add only the "zotero": { ... } block inside it, with a comma between it and the entry before it. Don't touch anything else in the file.
    If it already has an entry named "zotero", or any entry whose "command" is "zotero-mcp", STOP: that is another Zotero server's setup. Remove that entry first, or keep it and don't add this one.
[ ] There is no API key in this file, and none is needed: in local mode the server talks to the Zotero app on your computer.
[ ] Quit Claude Desktop completely (not only its window) and open it again, with Zotero running.
[ ] CHECK: click the "+" button at the bottom of the chat box, then Connectors. zotero is listed with its three tools.
[ ] Ask: Search my Zotero library for "note-taking" and list what you find, citing only items you found.
    In the test profile, the answer should name only TEST ITEM entries.
[ ] Claude may ask your permission before it uses a zotero tool (the MCP docs: tools run "with your approval"). That is Claude's own request: allow it. The Zotero window in section 3 is a different one.

3. WHILE YOU USE IT
[ ] If Zotero itself shows a window asking to allow an app to change your library (buttons Allow, Always Allow, Deny), click Deny. This server never asks for that; something else did.
[ ] Ask Claude to cite only items it found in your library, then open each one in Zotero and check it.
[ ] A search finds nothing? Ask Claude to search with the "everything" mode. The default mode searches titles, creator names and years only; "everything" adds abstracts, notes and attachment full text.
[ ] Keep Zotero's local API on your own computer. Zotero's docs: "Do not forward the port or otherwise expose it externally."

4. GO BACK TO YOUR USUAL LIBRARY
[ ] Quit Zotero, start it with -P again (as in step 1), and pick your usual profile.
[ ] Each profile has its own settings, so the box you ticked in the test profile stays unticked in your usual one until you tick it there yourself.
[ ] You can leave the Zotero test profile as it is; it holds only the made-up items. Never choose Delete Profile or Delete Files in the Profile Manager; switching back is enough.

5. REMOVE IT
[ ] Open the config file again and delete only the "zotero" entry. If it was the only entry, leave "mcpServers": {}. Save.
[ ] Quit Claude Desktop completely and open it again. zotero is gone from Connectors.
[ ] In Zotero, Settings, Advanced: untick "Allow other applications on this computer to communicate with Zotero", unless another app needs it (for example ZotLit from Part 3 of this series).
[ ] If you ever clicked Allow or Always Allow on a Zotero write window: Settings, Advanced, "Clear Write Authorizations". It clears every app's remembered permission, so other apps (for example ZotLit) will ask again.
[ ] Something went wrong in the config file? Your copy is claude_desktop_config.backup.json.

Sources (checked 2026-12-12): github.com/kujenga/zotero-mcp (README, pyproject.toml, server.json, src at tag 0.3.3) ; pypi.org/project/zotero-mcp ; zotero.org/support/dev/web_api/v3/local_api ; zotero.org/support/kb/multiple_profiles ; zotero.org/support/preferences/advanced ; modelcontextprotocol.io/docs/develop/connect-local-servers ; support.claude.com (Getting started with local MCP servers on Claude Desktop) ; docs.astral.sh/uv
```
5. Show me the three files, so I can compare them with this video's files.
6. Then tell me, in this order, to follow zotero-claude-setup-and-remove.txt myself: section 1 (the test profile; My Library must be empty before I import anything), section 2 (back up Claude Desktop's config file before adding only the "zotero" entry, and stop if a "zotero" entry or a "zotero-mcp" command is already there), section 3 (click Deny on any Zotero window asking to allow changes), section 4 (back to my usual profile, never deleting a profile or its files) and section 5 (how to remove it).
Safety: write only those three files in this folder, word for word as given. Never open, read or change Claude Desktop's config file, Zotero's data folder or any Zotero library. Don't install or run anything (no uv, no uvx, no network command), and don't commit anything. Never put an API key in any file.
Output: the three files, and the order of steps in point 6.
