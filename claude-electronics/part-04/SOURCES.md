# Claude for Electronics, Part 4: sources (checked 2026-12-12)

Raspberry Pi with Claude Code: Set Up a Pi 5 and Build a First Project. Docs only: nothing was bought, installed, run or wired for this video; the first-boot screenshots are Raspberry Pi Ltd's (CC BY-SA 4.0, raspberrypi.com/documentation), other screens are drawn, and outputs are invented examples.

## Learn more

Checked 2026-12-12, makers' own pages:
- Raspberry Pi, Getting started (Imager, first boot): https://www.raspberrypi.com/documentation/computers/getting-started.html
- Raspberry Pi Imager and Raspberry Pi OS downloads: https://www.raspberrypi.com/software/
- Raspberry Pi OS images (64-bit, released 12 Dec 2026 when checked): https://www.raspberrypi.com/software/operating-systems/
- Raspberry Pi hardware docs (GPIO, 3.3 V, power supplies): https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- Raspberry Pi 5: https://www.raspberrypi.com/products/raspberry-pi-5/
- Raspberry Pi 5 prices move: the 16GB was raised to $385 on 2026-11-02 (https://www.raspberrypi.com/news/price-rises-for-some-16gb-raspberry-pi-products/); the 2GB to $77.50 on 2026-10-01 (https://www.raspberrypi.com/news/price-increases-for-2gb-raspberry-pi-4-and-raspberry-pi-5/). Check the shop for today's 4GB and 8GB prices.
- gpiozero Basic Recipes (LED): https://gpiozero.readthedocs.io/en/stable/recipes.html
- Claude Code setup (requirements, install, plans): https://code.claude.com/docs/en/setup
- Our Claude Code for Beginners series: https://www.youtube.com/playlist?list=PLHGdih6OUQLg

## Sources

Background, the watch notes and the word count: `guide/claude-electronics-research/part-04.md`. The fact sheet is `guide/claude-electronics-facts.md` (2026-12-11). "Re-fetched" pages were opened again by this part's writer on 2026-12-12 with WebFetch or the GitHub API; nothing was bought, signed up for, signed in to, installed, run or wired.

- Anthropic, Claude Code "Advanced setup" (re-fetched 2026-12-12): https://code.claude.com/docs/en/setup "Debian 10+"; "**Hardware**: 4 GB+ RAM, x64 or ARM64 processor"; "**Network**: internet connection required."; install `curl -fsSL https://claude.ai/install.sh | bash`; "When the installer finishes, open a new terminal window and run `claude --version`. A working installation prints a version number."; "Claude Code requires a Pro, Max, Ultra, Team, Enterprise, or Console account. The free claude.ai plan does not include Claude Code access."; "After installing, log in by running `claude` and following the browser prompts."; npm platforms include `linux-arm64`. The page does not name Raspberry Pi.
- Raspberry Pi 5 product page (re-fetched 2026-12-12): https://www.raspberrypi.com/products/raspberry-pi-5/ "LPDDR4X-4267 SDRAM (1GB, 2GB, 4GB, 8GB, and 16GB)"; "5V/5A DC power via USB-C, with Power Delivery support"; "We recommend a high-quality 5V 5A USB-C power supply, such as the new Raspberry Pi 27W USB-C Power Supply." (It still says 16GB "$305", which the 2026-11-02 news post superseded.)
- Raspberry Pi OS images (re-fetched 2026-12-12): https://www.raspberrypi.com/software/operating-systems/ Raspberry Pi OS (64-bit) with desktop: released 12 Dec 2026, Debian 13 (trixie), kernel 6.18, 1,109 MB; compatible with Raspberry Pi 5. Legacy (Bookworm, kernel 6.12) released 11 Dec 2026.
- Raspberry Pi Imager (GitHub API, 2026-12-12): https://api.github.com/repos/raspberrypi/rpi-imager/releases/latest v2.0.12, published 2026-10-08 (not spoken; in the files).
- Raspberry Pi, Getting started (re-fetched 2026-12-12): https://www.raspberrypi.com/documentation/computers/getting-started.html "In the **Device** tab, select your Raspberry Pi model"; "In the **OS** tab, choose an operating system"; "In the **Storage** tab, select your storage device"; "Take care to choose the correct storage device, because Imager erases all data on it."; "In the **Customisation** tab, set your hostname, localisation, username and password, Wi-Fi, and remote access."; "In the **Writing** tab, review your choices and then select **Write**."; "Your Raspberry Pi turns on as soon as you connect it to power."; "Use the dropdown menus to set your country, language, and time zone."; Pi 5 power "5 V at 5 A; 5 V at 3 A limits peripherals to 600 mA".
- Raspberry Pi hardware docs (re-fetched 2026-12-12): https://www.raspberrypi.com/documentation/computers/raspberry-pi.html "Raspberry Pi GPIO pins operate at 3.3 V and aren't 5 V tolerant."; "Never apply 5 V directly to a GPIO pin because this can cause permanent damage to your Raspberry Pi's SoC."; "For LEDs, use a suitable current-limiting resistor."; "Physical pin numbers (1 to 40) don't match the logical GPIO identifiers used in code."; "For Raspberry Pi 5, we recommend the 27 W USB-C Power Supply."; "Low quality power supplies can corrupt storage or cause unpredictable behaviour within the Raspberry Pi."
- Raspberry Pi docs licence (fact sheet 5.16): CC BY-SA 4.0, Raspberry Pi Ltd.
- gpiozero, Basic Recipes (fetched 2026-12-12): https://gpiozero.readthedocs.io/en/stable/recipes.html "Turn an LED on and off repeatedly:" with `from gpiozero import LED`, `from time import sleep`, `red = LED(17)`, `while True:`, `red.on()`, `sleep(1)`, `red.off()`, `sleep(1)`; "This library uses Broadcom (BCM) pin numbering for the GPIO pins, as opposed to physical (BOARD) numbering."; "if an LED was attached to "GPIO17" you would specify the pin number as 17 rather than 11"; "Reaching the end of a Python script will terminate the process and GPIOs may be reset." No resistor value is given.
- gpiozero, Installing (fetched 2026-12-12): https://gpiozero.readthedocs.io/en/stable/installing.html "GPIO Zero is installed by default in the Raspberry Pi OS desktop image"; "sudo apt install python3-gpiozero".
- Python docs, built-in exceptions (fetched 2026-12-12): https://docs.python.org/3/library/exceptions.html KeyboardInterrupt: "Raised when the user hits the interrupt key (normally Control-C or Delete)."
- Raspberry Pi news (fact sheet 5.2, 2026-12-11; description only): 16GB "to $385" (2026-11-02); 2GB "$77.50" (2026-10-01).
