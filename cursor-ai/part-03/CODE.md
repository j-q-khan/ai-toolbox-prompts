# Full code: Cursor MCP Setup: Add MCP Servers to Cursor AI With mcp.json

The mcp.json files, the test prompt and the checklist, written for this video from Cursor's docs and Microsoft's Playwright MCP README (checked 2026-11-28). Nothing was installed or run for this video. JSON allows no comments, so the notes are here: docs-example-mcp.json is Cursor's docs' shape, quoted exactly, to learn from, not to save as it is ("mcp-server" is a placeholder package name, and npx would fetch whatever package really has it); remote-example-mcp.json is Cursor's help page's remote example, quoted exactly, with a placeholder token; the two .cursor/mcp.json files are Microsoft's standard config (quoted exactly from its README) and our copy with the README's --isolated flag added. Save one .cursor/mcp.json at the top of the folder you have open in Cursor (or in the .cursor folder in your home folder, for every project): make it from Cursor's own file list, or paste it into Notepad and save it with the box called Save as type set to All files; on a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save. Then restart Cursor.

### docs-example-mcp.json
```
{
  "mcpServers": {
    "server-name": {
      "command": "npx",
      "args": ["-y", "mcp-server"],
      "env": {
        "API_KEY": "value"
      }
    }
  }
}
```

### remote-example-mcp.json
```
{
  "mcpServers": {
    "my-service": {
      "url": "https://mcp.example.com/sse",
      "headers": {
        "Authorization": "Bearer your-token-here"
      }
    }
  }
}
```

### .cursor/mcp.json (Microsoft's standard config)
```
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
```

### .cursor/mcp.json (isolated: the browser profile stays in memory)
```
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": [
        "@playwright/mcp@latest",
        "--isolated"
      ]
    }
  }
}
```

### test-prompt.txt
```
Use Playwright to open example.com and tell me the page heading.
```

### wont-show-up-checklist.txt
```
Cursor MCP server won't show up, or won't start: checklist (from Cursor's docs and help pages, checked 2026-11-28)

1. Place: the file is .cursor/mcp.json at the top of the folder you opened in Cursor,
   or ~/.cursor/mcp.json in your home folder. Not one folder down.
2. Name: exactly mcp.json (not mcp.json.txt). In Notepad, set Save as type to All files.
3. JSON: a comma between servers, no comma after the last one, every quote and bracket closed.
4. Restart: "Save the file and restart Cursor." (Cursor's help page)
5. Switched on: Customize, then MCPs, then the toggle next to the server.
   "Disabled servers won't load or appear in chat." (Cursor's docs)
6. Logs: open the Output panel (Ctrl + Shift + U on Windows/Linux, Cmd + Shift + U on Mac)
   and pick MCP Logs. Look for connection errors, authentication issues or server crashes.
7. Command not found: the command "Must be available on your system path or contain its full path."
   For npx, install Node.js (Playwright MCP needs Node.js 20 or newer), then restart Cursor.
8. Environment variables from your shell profile: make sure Cursor can see them,
   and restart Cursor after you change your shell profile. (Cursor's help page)
9. Still stuck: remove the server under Customize, then MCPs, and add it again.
10. Same server name in both files? The project file wins. (Cursor's help page)
11. Approval: check Settings, then Agents, then Approvals & Execution, to see your run mode.
Note: Cursor's docs table lists a "type" field ("stdio") as required for local servers,
but none of the docs' examples, nor Microsoft's README, includes it.
```
