# Run a small language model on the Raspberry Pi AI HAT+ 2 (commands from Raspberry Pi's docs, checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as ai-hat-plus-2-steps.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Every command below is quoted from Raspberry Pi's docs: https://www.raspberrypi.com/documentation/computers/ai.html and https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html (CC BY-SA 4.0, Raspberry Pi Ltd). Check them against the live pages before you type them. Setup needs the internet; once a model is downloaded, the chat runs on the Pi.

What Raspberry Pi says to expect: "Smaller LLMs like these are not designed to match the knowledge set available to the larger models, but rather to operate within a constrained dataset." (Raspberry Pi news, 2026-01-15). The AI HAT+ 2 runs "LLMs and VLMs up to ~6 billion parameters". Price when checked on 2026-12-12: "Available now for $200." (https://www.raspberrypi.com/products/ai-hat-plus-2/)

Safety: keep to USB power, never mains. Raspberry Pi: "For Raspberry Pi 5, we recommend the 27 W USB-C Power Supply" and "Low quality power supplies can corrupt storage or cause unpredictable behaviour within the Raspberry Pi." Also: "Raspberry Pi GPIO pins operate at 3.3 V and aren't 5 V tolerant." (https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)

## 1. Fit the HAT
- "ensuring that your Raspberry Pi 5 is disconnected from power before you begin"
- The heatsink goes on the HAT first: "To attach the AI HAT+ 2 heatsink to your AI HAT+ 2 (before mounting it to your Raspberry Pi 5)". "We recommend that you don't remove the heatsink after it's fitted".
- Then the spacers, the stacking header, the ribbon cable and the screws, as the AI HAT+ page shows.

## 2. Install the software (Raspberry Pi Terminal)

    sudo apt install dkms
    sudo apt install hailo-h10-all
    sudo reboot

Then check the chip:

    hailortcli fw-control identify

- "The AI Kit and AI HAT+ require a different package (hailo-all) to AI HAT+ 2 (hailo-h10-all). These packages can't co-exist."
- The docs say Serial Number, Part Number and Product Name may show N/A on the AI HAT+ 2: "This is expected and doesn't affect functionality."

## 3. Install and start the model server (Hailo Ollama)
Download version 5.1.1 of Hailo's model package from the link in the docs (https://dev-public.hailo.ai/2025_12/Hailo10/hailo_gen_ai_model_zoo_5.1.1_arm64.deb), then:

    sudo dpkg -i hailo_gen_ai_model_zoo_5.1.1_arm64.deb

Start the server, and leave this window running:

    hailo-ollama

## 4. List, pull and ask (a second Terminal window)

    curl --silent http://localhost:8000/hailo/v1/list

Pull a model: replace examplemodel:tag with any listed model (the docs' example is qwen2:1.5b):

    curl --silent http://localhost:8000/api/pull \
         -H 'Content-Type: application/json' \
         -d '{ "model": "examplemodel:tag", "stream" : true }'

Ask it something:

    curl --silent http://localhost:8000/api/chat \
         -H 'Content-Type: application/json' \
         -d '{"model": "examplemodel:tag", "messages": [{"role": "user", "content": "Translate to French: The cat is on the table."}]}'

## 5. Open WebUI, in Docker (optional)
"Open WebUI needs to run in a Docker container. This is because Open WebUI is incompatible with Python 3.13 (as used on Raspberry Pi OS Trixie)."
First install Docker, following "Step 3. Install Docker (for Open WebUI)" on the AI software page, or Docker's own page: https://docs.docker.com/engine/install/debian/
Then, with hailo-ollama already running:

    docker pull ghcr.io/open-webui/open-webui:main
    docker run -d -e OLLAMA_BASE_URL=http://127.0.0.1:8000 -v open-webui:/app/backend/data --name open-webui --network=host --restart always ghcr.io/open-webui/open-webui:main
    docker logs open-webui -f

Then open http://127.0.0.1:8080 in the Pi's web browser, pick a model and ask your question.

## 6. The AI Camera (vision only)
"There's no need for an external accelerator, nor for the Raspberry Pi to run neural network software on the CPU." Install: sudo apt install imx500-all (https://www.raspberrypi.com/documentation/accessories/ai-camera.html)

Sources: https://www.raspberrypi.com/documentation/computers/ai.html , https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html , https://www.raspberrypi.com/products/ai-hat-plus-2/ , https://www.raspberrypi.com/news/introducing-the-raspberry-pi-ai-hat-plus-2-generative-ai-on-raspberry-pi-5/ , https://www.raspberrypi.com/documentation/accessories/ai-camera.html , https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
