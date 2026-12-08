# Full code: DaVinci Resolve MCP: Edit Videos in DaVinci Resolve With Claude

A checklist written for this video from Blackmagic's readmes and press release, the repo's README.md and docs/install.md at tag v5.14.23 (read as text) and Anthropic's Claude Code docs, checked 2026-12-08, followed by the repo's own manual config, quoted exactly. Not run by us: use a copy of your work with copies of its media first.

### 1. resolve-mcp-setup-checklist.md
```
# DaVinci Resolve MCP with Claude: setup checklist (checked 2026-12-08)
# Docs only. Nothing here was installed or run by us. Test on a COPY of
# your work, with copies of the media, never on real work.

## Before you start (both routes)
- You need DaVinci Resolve Studio, version 21.1 or later.
  Blackmagic's Studio release notes open "Welcome to DaVinci Resolve
  Studio 21.1!" (or your version); a name without "Studio" is the free one.
  Blackmagic, Studio 21.1 readme: "Advanced scripting now requires
  DaVinci Resolve Studio."
  https://www.blackmagicdesign.com/support/content/readme/baf7c071c0524fbf8ccc961925c9f443
- Price: Studio was $295 when checked, on 2026-12-08 (one-time purchase).
  https://www.blackmagicdesign.com/products/davinciresolve/studio
- Current version: DaVinci Resolve Studio 21.2.1, "Updated November 30, 2026".
  https://www.blackmagicdesign.com/support/content/readme/26c0f3fee6c042a09b025c5d14accb01
- Make a copy of a small piece of work, with copies of its media, to test on.
- Claude: the Claude Desktop app or Claude Code (Anthropic).

## Route A: Blackmagic's built-in server (Studio 21.1 and later)
- 21.1 Studio readme: "Native MCP server for interacting with AI assistants."
- Press release, 2026-09-08: "DaVinci Resolve 21.1 now supports integration
  with AI assistants such as Claude, Claude Code and ChatGPT Codex, allowing
  customers to analyze projects, organize media, adjust settings and batch
  render using everyday conversational language."
  https://www.blackmagicdesign.com/media/partial/release/20260908-03
- 21.2.1 Studio readme: "AI Assistant MCP supports skills and deeper
  integrations."
- Setup steps: not on the 21.1 or 21.2.1 Studio readmes, the press
  release or the Studio page (all linked above), checked 2026-12-08.
  We don't guess them here.

## Route B: the open-source server (samuelgursky/davinci-resolve-mcp)
- Repo: https://github.com/samuelgursky/davinci-resolve-mcp
  MIT licence. Newest release v5.14.23, 2026-12-08.
- Tools: 37 in the recommended (compound) mode, 390 in full mode (--full).
- Needs (README): "Python 3.10+ (3.10-3.12 is the lowest-risk range)."
  "Resolve external scripting set to Local (Studio)."
  Node.js for the npx command (docs/install.md: "Node is not required
  after setup", so it is needed for setup).
1. Open DaVinci Resolve Studio and set
   Preferences, then General, then External scripting using: Local.
2. In a terminal, run the installer, fixed to the version you checked:
     npx davinci-resolve-mcp@5.14.23 setup
   (README form: npx davinci-resolve-mcp setup. Source install instead:
     git clone https://github.com/samuelgursky/davinci-resolve-mcp.git
     cd davinci-resolve-mcp
     python install.py )
   docs/install.md: the installer "auto-detects your platform, finds your
   DaVinci Resolve installation, creates a virtual environment, and
   configures your MCP client".
3. Check it (Claude Code): claude mcp list
   The Resolve server should show as Connected. Inside Claude Code, /mcp
   shows the same.
4. First request, harmless and changes nothing: ask Claude to list the
   timelines in your test copy.

## Config file locations (docs/install.md, v5.14.23)
- Claude Desktop, macOS:
  ~/Library/Application Support/Claude/claude_desktop_config.json
- Claude Desktop, Windows: %APPDATA%\Claude\claude_desktop_config.json
  The Windows app is an MSIX package, so the file may instead be under
  %LOCALAPPDATA%\Packages\ in the Claude_ folder, at
  LocalCache\Roaming\Claude\claude_desktop_config.json. Check both.
- Claude Code: .mcp.json in the folder you start Claude Code in.
- After editing Claude Desktop's file, quit it completely and restart it.

## Keeping your work safe (README, v5.14.23)
- "This project treats camera originals and source media as immutable."
- Grade copying (TimelineItem.CopyGrades) overwrites a grade with no undo,
  so the server refuses it unless the call passes "acknowledge_trap": true.
- It does not choose the best take, judge a cut or replace an editor
  (README, "What This Does Not Do").
- Daily check for new versions: "throttled to once every 24 hours, and never
  installs code automatically" (docs/install.md). To switch it off, set:
    DAVINCI_RESOLVE_MCP_UPDATE_CHECK=0
  or run: python install.py --update-policy never
- macOS: the README's fix for a missing python3 uses sudo. Skip it unless
  you know why you need it.
```

### 2. docs/install.md at v5.14.23, "Manual Configuration" (for claude_desktop_config.json or .mcp.json)
```
{
  "mcpServers": {
    "davinci-resolve": {
      "command": "/path/to/venv/bin/python",
      "args": ["/path/to/davinci-resolve-mcp/src/server.py"],
      "env": {
        "RESOLVE_SCRIPT_API": "/path/to/DaVinci Resolve/Developer/Scripting",
        "RESOLVE_SCRIPT_LIB": "/path/to/fusionscript.so-or-dll",
        "PYTHONPATH": "/path/to/DaVinci Resolve/Developer/Scripting/Modules"
      }
    }
  }
}
```
