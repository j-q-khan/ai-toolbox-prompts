# Claude Code plugin commands (checked 2026-12-06, Claude Code 2.1.337)

Every command used in Part 2 of the Claude Plugins series, with the Anthropic page it comes from. Nothing here was run for the video; the wording is the docs'. Save this file anywhere you like as `plugin-commands.md`, or copy single lines as you need them.

Commands that start with `/` go in a Claude Code session. Commands that start with `claude` go in your shell (Terminal on a Mac or Linux, PowerShell on Windows).

## Browse and install
| Command | What it does | Source |
|---|---|---|
| `/plugin` | Opens the plugin panel on the Discover tab. Type to search, press Enter on a plugin for its details. | https://code.claude.com/docs/en/plugins/install |
| `/plugin install commit-commands@claude-plugins-official` | In a session, opens that plugin's details first (Will install, then a scope). It doesn't install until you pick a scope. | same |
| `claude plugin install commit-commands@claude-plugins-official` | From the shell, installs straight away, at user scope. Add `--scope project` or `--scope local` to change it. | same |
| `/commit-commands:commit` | The commit command the plugin adds; a plugin's skills and commands start with its name. | same |

Scopes, as the terminal panel labels them: "Install for you (user scope)", "Install for all collaborators on this repository (project scope)", "Install for you, in this repo only (local scope)". The VS Code extension says "Install for you", "Install for this project" or "Install locally".

## Turn off, update, uninstall
| Command | What it does | Source |
|---|---|---|
| `/plugin`, then Tab to Installed | Space turns the selected plugin off or on; a plugin's menu has Disable plugin, Update now and Uninstall. | https://code.claude.com/docs/en/plugins/install |
| `/plugin disable`, `/plugin enable`, `/plugin uninstall` | Open the panel to make that change there. | same |
| `claude plugin disable commit-commands@claude-plugins-official` | The same from the shell (also `enable`, `uninstall`; each takes `--scope`). | same |
| `claude plugin update commit-commands@claude-plugins-official` | Updates one plugin. "There's no command that updates every plugin at once." | same |
| `/reload-plugins` | Applies plugin changes in the session you're in. | same |

Auto-update is on by default for `claude-plugins-official`, Anthropic's other official marketplaces (except `knowledge-work-plugins` and `first-party-plugins`) and marketplaces added from claude.ai. It's off by default for the community marketplace, third-party marketplaces and local ones. Change it per marketplace on the Marketplaces tab in `/plugin`.

## Marketplaces
| Command | What it does | Source |
|---|---|---|
| `/plugin marketplace add your-org/plugins` | Adds a marketplace from a GitHub owner and repo (also a git URL, a local path starting with `./`, or a hosted marketplace.json URL). | https://code.claude.com/docs/en/plugins/install |
| `claude plugin marketplace list` | Prints where each marketplace was added from. Step 1 of reviewing a plugin. | https://code.claude.com/docs/en/plugins/security |
| `claude plugin marketplace remove my-marketplace` | Removes a marketplace and uninstalls every plugin you installed from it. | https://code.claude.com/docs/en/plugins/create-marketplace |
| Don't run `/plugin marketplace add anthropics/claude-code` | That marketplace is deprecated; the official one is added for you. | https://code.claude.com/docs/en/plugins/anthropic-marketplaces |

## Make, test and share your own
| Command | What it does | Source |
|---|---|---|
| `mkdir -p my-first-plugin/.claude-plugin` and `mkdir -p my-first-plugin/skills/hello` | Makes the plugin's folders. Only plugin.json goes in `.claude-plugin/`. | https://code.claude.com/docs/en/plugins/create |
| `claude plugin validate ./my-first-plugin` | Checks the manifest and skill files; prints "Validation passed". | same |
| `claude --plugin-dir ./my-first-plugin` | Starts a session with the plugin loaded, for that session only. Then type `/my-first-plugin:hello`. | same |
| `claude --plugin-dir ./my-first-plugin plugin details my-first-plugin` | Prints a "Component inventory" (skills, commands, agents, hooks, servers) without starting a session. | https://code.claude.com/docs/en/plugins/security |
| `mkdir -p my-marketplace/.claude-plugin`, `mkdir -p my-marketplace/plugins`, then `cp -r my-first-plugin my-marketplace/plugins/` | Makes your marketplace folder and copies the plugin into its `plugins/` folder, where marketplace.json's `"source": "./plugins/my-first-plugin"` looks for it. | https://code.claude.com/docs/en/plugins/create-marketplace |
| `claude plugin validate ./my-marketplace` | Checks marketplace.json and each plugin it lists. | same |
| `claude plugin marketplace add ./my-marketplace` then `claude plugin install my-first-plugin@my-marketplace` | Tests your marketplace on your own machine before you push it to GitHub. | https://code.claude.com/docs/en/plugins/create-marketplace |

Plugin names that start with `claude-`, `anthropic-`, `anthropics-` or `cc-plugin-` fail validation (they pass as Anthropic's own; https://code.claude.com/docs/en/plugins/manifest-reference).
