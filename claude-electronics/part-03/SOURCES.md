# Claude for Electronics, Part 3: sources (checked 2026-12-12)

Arduino with Claude: Your First Project in the Arduino IDE. Docs only: nothing was installed, run or uploaded for this video; the Arduino IDE screenshots are Arduino's own (CC BY-SA 4.0, docs.arduino.cc), other screens are drawn, and outputs are invented examples.

## Learn more

Checked 2026-12-12, makers' own pages:
- Arduino IDE (version 2.3.11): https://www.arduino.cc/en/software
- Uploading a sketch in Arduino IDE 2: https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-uploading-a-sketch/
- Arduino's Blink guide (the LED and its 220 ohm resistor): https://docs.arduino.cc/built-in-examples/basics/Blink/
- Arduino's Button guide (the button and its 10K ohm resistor): https://docs.arduino.cc/built-in-examples/digital/Button/
- Arduino UNO R3 pin list and docs: https://docs.arduino.cc/hardware/uno-rev3/
- Arduino AI Assistant in the Cloud Editor: https://blog.arduino.cc/2025/04/17/code-faster-with-the-new-arduino-ai-assistant/
- Why Arduino chose Claude: https://blog.arduino.cc/2025/06/26/why-we-chose-claude-for-the-arduino-cloud-ai-assistant/
- Cloud plans (when checked, 2026-12-12: Free, 30 AI Assistant interactions a month; Maker, $72 a year, 1,500): https://cloud.arduino.cc/plans/
- Arduino Cloud MCP, public preview: https://blog.arduino.cc/2026/12/01/build-and-manage-iot-projects-with-ai-using-the-arduino-cloud-mcp/
- Arduino UNO Q: https://www.arduino.cc/product-uno-q/
- Raspberry Pi Official Magazine, the mains warning: https://magazine.raspberrypi.com/articles/hacking-a-sonoff-basic-smart-switch
- Our Claude Code for Beginners series: https://www.youtube.com/playlist?list=PLHGdih6OUQLg

## Sources

- Arduino, Software page (re-fetched 2026-12-12): https://www.arduino.cc/en/software "Arduino IDE 2.3.11"; "The Arduino IDE 2.0 is open source and its source code is hosted on GitHub." (The page doesn't call the desktop IDE free, so the script doesn't.) No AI assistant is mentioned for the desktop IDE.
- Arduino IDE latest release (GitHub API, 2026-12-12): https://api.github.com/repos/arduino/arduino-ide/releases/latest tag 2.3.11, published 2026-11-12.
- Arduino, Uploading a sketch in IDE 2 (re-fetched 2026-12-12, docs-content source): https://raw.githubusercontent.com/arduino/docs-content/main/content/software/ide-v2/tutorials/getting-started/02.ide-v2-uploading-a-sketch/ide-v2-uploading-a-sketch.md "The verify tool simply goes through your sketch, checks for errors and compiles it."; "The checkmark is used to verify, and the arrow is used to upload."; "So connect your board to the computer and select it from the drop down menu."; "You'll know that there is a connection to the board when the board name appears in bold."; "Click on the upload button, and it will start uploading the sketch to the board."; "When it is finished, a notification pops up in the bottom right of your IDE window." Image captions: "Verifying and uploading buttons.", "Selecting the board.", "Successful upload printed in the console."
- Arduino, Blink guide (re-fetched 2026-12-12, docs-content source, "Last revision 2015/07/28"): https://raw.githubusercontent.com/arduino/docs-content/main/content/built-in-examples/01.basics/Blink/Blink.md "220 ohm resistor"; "The resistor is essential for safe operation as it limits the current flowing through the LED, preventing damage to both the LED and the Arduino's output pin."; "Connect the long leg of the LED (the positive leg, called the anode) to the other end of the resistor."; "an UNO board that has D13 as the LED_BUILTIN value".
- Arduino, Button guide (re-fetched 2026-12-12, docs-content source, "Last revision 2015/07/28"): https://raw.githubusercontent.com/arduino/docs-content/main/content/built-in-examples/02.digital/Button/Button.md "10K ohm resistor"; "The third wire goes from digital pin 2 to one leg of the pushbutton. That same leg of the button connects through a pull-down resistor (here 10K ohm) to ground."; "This is because the input is "floating" - that is, it will randomly return either HIGH or LOW. That's why you need a pull-up or pull-down resistor in the circuit."
- Arduino blog, 2025-04-17 (re-fetched 2026-12-12): https://blog.arduino.cc/2025/04/17/code-faster-with-the-new-arduino-ai-assistant/ "now available in the Arduino Cloud Editor"; "can generate and fix your code in seconds"; open app.arduino.cc, open a sketch, the magic star icon at the bottom of the left-hand menu.
- Arduino blog, Arduino Team, 2025-06-26 (re-fetched 2026-12-12): https://blog.arduino.cc/2025/06/26/why-we-chose-claude-for-the-arduino-cloud-ai-assistant/ "why we chose to power it with Claude by Anthropic, available via Amazon Web Services (AWS) Bedrock."; "We've added lightweight signals – like "experimental" tags and a friendly reminder not to blindly trust code to encourage self-learning." (critic re-fetch, 2026-12-12); "You can try it today with up to 30 free interactions per month, right inside the Cloud Editor."
- Arduino Cloud plans (re-fetched 2026-12-12): https://cloud.arduino.cc/plans/ Free "Free", "30 interactions / month"; Maker "$72 / year", "1500 interactions / month".
- Arduino blog, 2026-12-01 (re-fetched 2026-12-12): https://blog.arduino.cc/2026/12/01/build-and-manage-iot-projects-with-ai-using-the-arduino-cloud-mcp/ "remote MCP server hosted by Arduino"; "The Public Preview of Arduino Cloud MCP is available in Arduino Cloud Spaces with a paid subscription."; "including Claude Code and Codex"; "Some MCP actions change Cloud resources, and setting a read-write variable can affect connected hardware."
- Arduino UNO Q (fact sheet 4.10, 2026-12-11): https://www.arduino.cc/product-uno-q/ "Arduino's Linux-capable board".
- Arduino docs-content licence (fact sheet 4.14): https://github.com/arduino/docs-content CC-BY-SA-4.0.
- Raspberry Pi Official Magazine, Les Pounder (fact sheet 7.3, re-confirmed by the Part 2 writer 2026-12-12; article undated): https://magazine.raspberrypi.com/articles/hacking-a-sonoff-basic-smart-switch "There is a serious risk of electrocution or death."
