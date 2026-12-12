Paste this into Claude Code on your Raspberry Pi 5, in a new, empty folder. It writes one small Python script that blinks an LED on a GPIO pin with gpiozero, plus the wiring in plain words, the 3.3-volt warning and how to stop it safely. It writes one file in that folder and runs nothing until you say so.

Goal: write blink.py, a short Python script for a Raspberry Pi 5 running Raspberry Pi OS (64-bit) that blinks an LED on GPIO17 with gpiozero, once a second, with a plain-English comment on every line.
Inputs: none. Ask me whether my LED is already wired, and wait for the answer.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If blink.py already exists, stop and tell me.
2. Check that gpiozero can be imported with python3 (gpiozero's docs say it's installed by default on the Raspberry Pi OS desktop image). If it can't, tell me the docs' command, sudo apt install python3-gpiozero, and don't install anything yourself.
3. Write blink.py using gpiozero's LED class on GPIO17, as in gpiozero's Basic Recipes (https://gpiozero.readthedocs.io/en/stable/recipes.html). Put a short block at the top saying which pin it uses, that gpiozero uses Broadcom (BCM) numbers, so GPIO17 is physical pin 11, and that the script is a draft to check.
4. Give the wiring in plain words, one wire at a time: from GPIO17 (physical pin 11) through a current-limiting resistor to the LED's long leg, and from the LED's short leg to a ground pin. Name the ground pin you chose by its physical number. Say which resistor value you suggest and why, and say plainly that I must check it against my LED's own data before I connect anything.
5. Quote Raspberry Pi's warning from https://www.raspberrypi.com/documentation/computers/raspberry-pi.html : "Raspberry Pi GPIO pins operate at 3.3 V and aren't 5 V tolerant." and "Never apply 5 V directly to a GPIO pin because this can cause permanent damage to your Raspberry Pi's SoC." Never wire anything to a 5V pin.
6. Say how to run it (python3 blink.py in this folder) and how to stop it safely: press Ctrl+C, which Python raises as KeyboardInterrupt; make the script catch that, switch the LED off and exit cleanly.
7. Don't run the script. Wait until I tell you the wiring is checked.
Safety: low voltage only, never mains. The Pi is powered off while I wire it. Don't install anything without asking, don't use sudo, and don't touch any file outside this folder.
Output: blink.py in this folder, then the wiring, the resistor note, the 3.3-volt warning, the run and stop commands, and a three-line note saying what I must check before I power the LED.
