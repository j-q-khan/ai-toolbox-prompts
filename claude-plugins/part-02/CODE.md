# Full code: Claude Code Plugin Tutorial: Install One From the Official Marketplace, Then Make Your Own

The smallest plugin from Anthropic's "Create a plugin" page and the marketplace from "Create a marketplace" (code.claude.com, checked 2026-12-06), written, not run. Full commands and the review checklist are in the GitHub folder.

### 1. Make the folders (in your shell; Mac, Linux, or PowerShell on Windows)
```bash
mkdir -p my-first-plugin/.claude-plugin
mkdir -p my-first-plugin/skills/hello
# Only plugin.json goes in .claude-plugin/. skills/ sits next to it.
```

### 2. my-first-plugin/.claude-plugin/plugin.json (the manifest; only name is required)
```json
{
  "name": "my-first-plugin",
  "description": "A greeting plugin to learn the basics",
  "version": "1.0.0",
  "author": {
    "name": "Your Name"
  }
}
```

### 3. my-first-plugin/skills/hello/SKILL.md
```markdown
---
name: hello
description: Greet the user with a friendly message
disable-model-invocation: true
---

Greet the user warmly and ask how you can help them today.
```

### 4. To share it, make my-marketplace and copy the plugin into its plugins/ folder (in your shell)
```bash
mkdir -p my-marketplace/.claude-plugin
mkdir -p my-marketplace/plugins
cp -r my-first-plugin my-marketplace/plugins/
```

### 5. my-marketplace/.claude-plugin/marketplace.json
```json
{
  "name": "my-marketplace",
  "description": "Plugins for my team",
  "owner": {
    "name": "Your Name"
  },
  "plugins": [
    {
      "name": "my-first-plugin",
      "source": "./plugins/my-first-plugin",
      "description": "A greeting plugin to learn the basics"
    }
  ]
}
```

### 6. Check, test, review and share (in your shell)
```bash
claude plugin validate ./my-first-plugin
# prints: Validation passed
claude --plugin-dir ./my-first-plugin
# then type /my-first-plugin:hello in that session (this session only)
claude --plugin-dir ./my-first-plugin plugin details my-first-plugin
# prints a Component inventory, without starting a session
claude plugin validate ./my-marketplace
claude plugin marketplace add ./my-marketplace
claude plugin install my-first-plugin@my-marketplace
```
