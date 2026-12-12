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
