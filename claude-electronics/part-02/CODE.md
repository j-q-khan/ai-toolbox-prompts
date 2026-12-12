# Full code: ESP32 Projects with Claude Code: Write, Flash and Fix the Code

The prompts and the upload-errors sheet for this video, written from Espressif's and Anthropic's own pages (checked 2026-12-12). They were written from the docs, not run for this video.

### 1. esp32-claude-prompts.md
```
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
```

### 2. esp32-upload-errors.md
```
# ESP32 upload errors and Espressif's fixes (checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as esp32-upload-errors.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Every error and fix below is quoted from Espressif's own pages. Keep to USB or battery power, never mains: Raspberry Pi Official Magazine (Les Pounder) warns, about a device on AC mains, "There is a serious risk of electrocution or death."

## 1. "A fatal error occurred: Failed to connect to ESP32: Timed out waiting for packet header"
From the Arduino-ESP32 troubleshooting page (https://docs.espressif.com/projects/arduino-esp32/en/latest/troubleshooting.html):
- "Check your USB cable and try a new one (some cables are only for charging and there is no data connection)."
- "Change the USB port - prefer direct connection to the computer and avoid USB hubs."
- "Check your power supply."
- "Hold down the "BOOT" button on your ESP32 board while uploading/flashing."
If the computer doesn't see the board at all, the same page's "Why is my computer not detecting my board?" answer starts with "Check if the USB driver is missing."
On Windows, Espressif's install page adds: "You might need to hold the boot button while uploading" (https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html).

## 2. "Wrong boot mode detected (0xXX)! The chip needs to be in download mode."
From the esptool troubleshooting page (https://docs.espressif.com/projects/esptool/en/latest/esp32/troubleshooting.html):
- "check the autoreset circuitry (if your board has it), or try resetting into the download mode manually."
- Espressif's Manual Bootloader section (https://docs.espressif.com/projects/esptool/en/latest/esp32/advanced-topics/boot-mode-selection.html): "to manually reset a development board, hold down the Boot button (GPIO0) and press the EN button (EN (CHIP_PU))."

## 3. Other errors on the same esptool page
- "No serial data received." Espressif: "This error usually implies some kind of a hardware issue."
- "Invalid head of packet (0xXX): Possible serial noise or corruption." One cause Espressif lists: "Using bad quality USB cable."

## Before you blame the code
- [ ] The cable carries data, not only charge (try another one).
- [ ] The exact board is picked under Tools, then Board.
- [ ] The right port is picked under Tools, then Port.
- [ ] The pin in the sketch matches your board's own docs.
- [ ] The board runs from USB or a battery, never mains.

## ESP-IDF instead of the Arduino IDE
From ESP-IDF's Get Started guide, v6.1.1 (https://docs.espressif.com/projects/esp-idf/en/stable/esp32/get-started/linux-macos-start-project.html):
idf.py set-target esp32
idf.py build
idf.py -p PORT flash monitor
"To exit IDF monitor use the shortcut Ctrl+]."
```
