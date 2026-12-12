# ESP32 with Claude Code: prompts to copy (facts checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as esp32-claude-prompts.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Claude Code needs a paid plan: "Claude Code requires a Pro, Max, Ultra, Team, Enterprise, or Console account. The free claude.ai plan does not include Claude Code access." (https://code.claude.com/docs/en/setup, checked 2026-12-12)

Everything Claude writes is a draft. Check every pin against your board's own docs before you wire anything, and keep to USB or battery power, never mains.

## 1. Write the sketch (Arduino IDE, Arduino core for ESP32 4.0.0)
Where: in a terminal, in an empty folder, type claude.
Prompt:
I have an ESP32 board called (the name printed on it). Write an Arduino sketch for the Arduino core for ESP32 that blinks the board's LED and prints the Wi-Fi networks it can see to the Serial Monitor, with a comment on every line. Tell me which pin you used for the LED and where in my board's docs I can check it, and list the board settings to pick in the Arduino IDE.

## 2. Explain an upload error
Prompt:
Here is the whole error from the Arduino IDE's upload: (paste it). Explain it in plain words, and list the fixes Espressif's troubleshooting pages give for it, in order, without changing my sketch.

## 3. Check the pins before you upload
Prompt:
Before I upload, check my sketch's pin numbers against the pin list for (my board) and tell me anything that doesn't match. Don't change the file.

## 4. Intermediate: let Claude Code build and flash with Espressif's own MCP server
Espressif's blog (Marek Fiala, 28 April 2026) says the server is "a stdio-based MCP server built into idf.py that exposes project actions and state to any MCP-capable AI client". It needs ESP-IDF v6.0 or newer, installed with the EIM installer v0.8.1 or newer with the mcp feature turned on. Start it from a valid ESP-IDF project folder.
The command Espressif prints for Claude Code:
claude mcp add --transport stdio esp-idf-eim -- eim run "idf.py mcp-server"
Its tools: set_target(target), build_project(), flash_project(port), clean_project(). flash_project flashes a connected board, so connect only the board you mean to change.
Anthropic's own advice on any MCP server: "Verify you trust each server before connecting it." (https://code.claude.com/docs/en/mcp)
Prompt, once it's added:
Using the esp-idf MCP server, set the target to (my chip, for example esp32), build this ESP-IDF example, and tell me which port you would flash before you flash anything.

Sources: https://code.claude.com/docs/en/setup , https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html , https://developer.espressif.com/blog/2026/04/esp-idf-tools-mcp-server/ , https://code.claude.com/docs/en/mcp
