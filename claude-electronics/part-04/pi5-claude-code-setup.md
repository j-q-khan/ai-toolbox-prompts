# Claude Code on a Raspberry Pi 5: setup steps (facts checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as pi5-claude-code-setup.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Docs only: these steps come from Raspberry Pi's and Anthropic's pages, checked 2026-12-12. Nothing here was run for the video. Low voltage only: USB-C power for the Pi, never mains.

## 1. What you need
- A Raspberry Pi 5 with 4GB, 8GB or 16GB of memory. Anthropic's setup page asks for "4 GB+ RAM, x64 or ARM64 processor" and lists "Debian 10+". It doesn't name the Raspberry Pi: a 4GB-or-larger Pi 5 on Raspberry Pi OS (64-bit), which is Debian 13, fits that list by our reading, not by Anthropic's statement. The 1GB and 2GB Pi 5 are below 4 GB.
- Power: Raspberry Pi says "For Raspberry Pi 5, we recommend the 27 W USB-C Power Supply." and warns "Low quality power supplies can corrupt storage or cause unpredictable behaviour within the Raspberry Pi."
- A microSD card, a keyboard, a mouse and a screen, and an internet connection ("internet connection required", Anthropic).
- A paid Claude plan: "Claude Code requires a Pro, Max, Ultra, Team, Enterprise, or Console account. The free claude.ai plan does not include Claude Code access."
- Prices move: when checked, Raspberry Pi had raised the 16GB Pi 5 to $385 (news post, 2026-11-02). Check the shop for today's prices.

## 2. Write Raspberry Pi OS with Raspberry Pi Imager
Imager was version 2.0.12 when checked (released 2026-10-08). Raspberry Pi OS (64-bit) was released 12 Dec 2026 when checked (Debian 13, kernel 6.18).
1. Device tab: select Raspberry Pi 5, then Next.
2. OS tab: choose Raspberry Pi OS (64-bit), then Next.
3. Storage tab: select your card, then Next. Raspberry Pi: "Take care to choose the correct storage device, because Imager erases all data on it."
4. Customisation tab: set your hostname, localisation, username and password, Wi-Fi, and remote access.
5. Writing tab: review your choices, then select Write.

## 3. First boot
- Put the card in the Pi, connect the keyboard, mouse and screen, then the power. "Your Raspberry Pi turns on as soon as you connect it to power."
- The first-boot wizard opens with a welcome window, then: "Use the dropdown menus to set your country, language, and time zone." Follow its remaining steps.
- No screen? "On first boot, the only remote access options to your headless Raspberry Pi are SSH or Raspberry Pi Connect."

## 4. Install Claude Code (Anthropic's setup page)
Open a terminal on the Pi and run:
    curl -fsSL https://claude.ai/install.sh | bash
Open a new terminal window and check it:
    claude --version
"A working installation prints a version number." Then start it and sign in through the browser:
    claude
For a check of the install and settings, Anthropic lists:
    claude doctor

## 5. First build: blink an LED (gpiozero)
- gpiozero: "GPIO Zero is installed by default in the Raspberry Pi OS desktop image". If it's missing: sudo apt install python3-gpiozero
- gpiozero's LED recipe ("Turn an LED on and off repeatedly:"):
    from gpiozero import LED
    from time import sleep

    red = LED(17)

    while True:
        red.on()
        sleep(1)
        red.off()
        sleep(1)
- Pin numbers: gpiozero "uses Broadcom (BCM) pin numbering", so GPIO17 is physical pin 11 ("you would specify the pin number as 17 rather than 11").
- Resistor: Raspberry Pi says "For LEDs, use a suitable current-limiting resistor." Neither Raspberry Pi nor gpiozero gives a value: check your LED's own data.
- Voltage: "Raspberry Pi GPIO pins operate at 3.3 V and aren't 5 V tolerant." "Never apply 5 V directly to a GPIO pin because this can cause permanent damage to your Raspberry Pi's SoC."
- Run it: python3 blink.py   Stop it: press Ctrl+C (Python: KeyboardInterrupt is "Raised when the user hits the interrupt key (normally Control-C or Delete).").
- Wire with the Pi powered off, and check every wire against Raspberry Pi's pin layout before you power it.

Sources: https://code.claude.com/docs/en/setup , https://www.raspberrypi.com/documentation/computers/getting-started.html , https://www.raspberrypi.com/documentation/computers/raspberry-pi.html , https://www.raspberrypi.com/software/operating-systems/ , https://api.github.com/repos/raspberrypi/rpi-imager/releases/latest , https://www.raspberrypi.com/news/price-rises-for-some-16gb-raspberry-pi-products/ , https://gpiozero.readthedocs.io/en/stable/recipes.html , https://gpiozero.readthedocs.io/en/stable/installing.html , https://docs.python.org/3/library/exceptions.html
