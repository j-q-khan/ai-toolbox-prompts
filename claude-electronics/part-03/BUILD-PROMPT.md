Paste this into Claude (the chat app or website). It writes a first Arduino Uno sketch where a button turns an LED on and off, with the wiring in plain words, the resistor values and a pin check. It writes text only: you paste the sketch into the Arduino IDE and upload it yourself.

Goal: write a first sketch for an Arduino Uno, for the Arduino IDE 2, where pressing a pushbutton turns an LED on and pressing it again turns it off, with a plain-English comment on every line.
Inputs: ask me which Uno I have (for example UNO R3 or UNO R4 Minima, as printed on the board). Don't guess it.
Steps, in order:
1. Ask me which Uno I have, and wait for the answer.
2. Use digital pin 2 for the button and digital pin 13 for the LED, as Arduino's own Button and Blink guides do, unless my board's pin list says otherwise.
3. Write the sketch. It toggles the LED each time the button is pressed, not while it is held, and it ignores the button's bounce. Put a plain-English comment on every line and a short block at the top saying which board and pins it was written for and that it is a draft to check.
4. Give the wiring in plain words, one wire at a time: the LED's long leg through a 220 ohm resistor to pin 13 and its short leg to GND, as in Arduino's Blink guide (https://docs.arduino.cc/built-in-examples/basics/Blink/); one leg of the button to pin 2 and through a 10K ohm pull-down resistor to GND, and the other leg to 5V, as in Arduino's Button guide (https://docs.arduino.cc/built-in-examples/digital/Button/).
5. Give a full parts list with every resistor value.
6. Check each pin you used against the pin list for my exact board in Arduino's own docs, name the page, and say plainly if anything doesn't match. Never invent a pin.
7. Say the three clicks in the Arduino IDE 2: Verify (the checkmark), pick the board from the drop-down, Upload (the arrow).
Safety: USB power only, never mains. Every resistor in the parts list goes in before the board is plugged in. The sketch and the wiring are drafts until I've checked them against Arduino's docs.
Output: the sketch in one code block, then the wiring, the parts list, the pin check with its page, and a three-line note saying what I must check before I plug the board in.
