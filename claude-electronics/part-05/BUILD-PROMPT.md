Paste this into Claude (the chat app or website). It writes the steps and a short checklist for asking a small model on the Raspberry Pi AI HAT+ 2 a question through Open WebUI, quoting Raspberry Pi's docs. It writes text only: you type the commands on your own Pi, and the model's answers stay on the Pi.

Goal: give me numbered steps and a one-page checklist for running a small language model on a Raspberry Pi 5 with the Raspberry Pi AI HAT+ 2, and asking it a question in Open WebUI in my browser, with the chat handled on the Pi and nothing sent to a cloud service.
Inputs: ask me which Raspberry Pi OS I'm running (Trixie 64-bit or older), whether the AI HAT+ 2 and its heatsink are already fitted, and whether I've used the older AI Kit or AI HAT+ on this card. Don't guess.
Steps, in order:
1. Ask me those three questions, and wait for the answers.
2. Fetch Raspberry Pi's AI software page (https://www.raspberrypi.com/documentation/computers/ai.html) and the AI HAT+ page (https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html). Quote every command exactly as those pages give it, and name the section each comes from. If you can't open a page, say so and stop; never write a command from memory.
3. Fitting: the Pi 5 disconnected from power first; the HAT's heatsink on the HAT before it is mounted; then the mounting parts.
4. Software: the two install commands for the AI HAT+ 2, the reboot, and the identify check, with what I should see. If I said I used the AI Kit or AI HAT+ before, quote the docs' note that the two packages can't co-exist and tell me to check which one is installed.
5. The model server: download and install Hailo's model package from the link in the docs, start hailo-ollama in one window and leave it running, then list the models and pull one in a second window.
6. Open WebUI: Docker first (link the docs' Docker step instead of copying it), then the docker pull and docker run lines, then the address to open in the browser.
7. A first question to ask, chosen to suit a small model (a short translation or a one-paragraph summary), and Raspberry Pi's own caveat that small models "are not designed to match the knowledge set available to the larger models".
Safety: the Pi 5 is unplugged while the HAT is fitted; use a proper Pi 5 power supply; USB power only, never mains; the Pi's pins are 3.3 V and not 5 V tolerant. Setup needs the internet; the chat itself runs on the Pi.
Output: the numbered steps with each command in its own code block, then a checklist of 10 lines or fewer I can tick off, then the docs pages you used with the date you opened them.
