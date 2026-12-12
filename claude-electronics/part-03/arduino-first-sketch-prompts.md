# Your first Arduino sketch with Claude: prompts to copy (facts checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as arduino-first-sketch-prompts.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Everything Claude writes is a draft. Check every pin against your board's own docs and check the parts list for resistors before you plug anything in. Keep to USB power, never mains: Raspberry Pi Official Magazine (Les Pounder) warns, about a device on AC mains, "There is a serious risk of electrocution or death."

## 1. Ask Claude for the sketch (in the Claude app or website)
Prompt:
Write an Arduino Uno sketch where pressing a pushbutton turns an LED on, and pressing it again turns it off. Give me the wiring in plain words, pin by pin, a full parts list with every resistor value, and a comment on every line. Tell me which Uno pins you used.

## 2. Check the parts list
What Arduino's own guides use:
- The LED: a 220 ohm resistor. Arduino's Blink guide: "The resistor is essential for safe operation as it limits the current flowing through the LED, preventing damage to both the LED and the Arduino's output pin." (https://docs.arduino.cc/built-in-examples/basics/Blink/)
- The button: a 10K ohm pull-down resistor from pin 2 to ground. Arduino's Button guide: "That's why you need a pull-up or pull-down resistor in the circuit." (https://docs.arduino.cc/built-in-examples/digital/Button/)
Prompt:
Here is your parts list and wiring (paste them). Is there a resistor in line with the LED, and a pull-down or pull-up resistor on the button? If not, say which values Arduino's Blink and Button guides use and where they go. Don't change the sketch.

## 3. Check every pin
Prompt:
Check every pin in this sketch (paste it) against the Arduino Uno's own pin list and tell me anything that doesn't match. Don't change the file.
The Uno R3's docs: https://docs.arduino.cc/hardware/uno-rev3/

## 4. Verify and upload in the Arduino IDE 2 (version 2.3.11 when checked)
From Arduino's "Uploading a sketch" tutorial (https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-uploading-a-sketch/):
- "Click on the verify tool (checkmark)."
- "So connect your board to the computer and select it from the drop down menu." Or pick it under Tools, then Board, and Tools, then Port.
- "You'll know that there is a connection to the board when the board name appears in bold."
- "Click on the upload button, and it will start uploading the sketch to the board."
- "When it is finished, a notification pops up in the bottom right of your IDE window."

## 5. Arduino's own AI Assistant (Cloud Editor)
Arduino's assistant is in the Arduino Cloud Editor, not the desktop IDE: open app.arduino.cc, open a sketch, and click the magic star icon at the bottom of the left-hand menu. Arduino says it chose "to power it with Claude by Anthropic, available via Amazon Web Services (AWS) Bedrock", and that it has "experimental" tags and "a friendly reminder not to blindly trust code". When checked on 2026-12-12, the Free plan gave "30 interactions / month" and the Maker plan, "$72 / year", gave "1500 interactions / month" (https://cloud.arduino.cc/plans/). Check its sketches the same way.
Prompt:
Write a sketch for my Arduino Uno where a pushbutton on pin 2 turns the LED on pin 13 on and off, with a comment on every line, and list the resistors I need.

## 6. Intermediate: Arduino Cloud MCP (public preview)
Arduino's own "remote MCP server hosted by Arduino", from 2026-12-01: "The Public Preview of Arduino Cloud MCP is available in Arduino Cloud Spaces with a paid subscription." It works with tools "including Claude Code and Codex". Arduino warns: "Some MCP actions change Cloud resources, and setting a read-write variable can affect connected hardware." (https://blog.arduino.cc/2026/12/01/build-and-manage-iot-projects-with-ai-using-the-arduino-cloud-mcp/)

Sources: https://www.arduino.cc/en/software , https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-uploading-a-sketch/ , https://docs.arduino.cc/built-in-examples/basics/Blink/ , https://docs.arduino.cc/built-in-examples/digital/Button/ , https://blog.arduino.cc/2025/04/17/code-faster-with-the-new-arduino-ai-assistant/ , https://blog.arduino.cc/2025/06/26/why-we-chose-claude-for-the-arduino-cloud-ai-assistant/ , https://cloud.arduino.cc/plans/ , https://blog.arduino.cc/2026/12/01/build-and-manage-iot-projects-with-ai-using-the-arduino-cloud-mcp/
