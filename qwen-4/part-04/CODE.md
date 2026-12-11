# Full code: Qwen Code: Set Up the Qwen Coding CLI (vs Claude Code)

This video's files, written from Qwen Code's and Ollama's docs (checked 2026-12-11), not run. Also in `guide/qwen-4-github/part-04/`: `settings.json` (below), `qwen-code-setup-checklist.md` (below) and `BUILD-PROMPT.md`.

### 1. settings.json
```
{
  "modelProviders": {
    "openai": [
      {
        "id": "qwen4",
        "name": "Qwen 4 (Ollama)",
        "envKey": "OLLAMA_API_KEY",
        "baseUrl": "http://localhost:11434/v1",
        "generationConfig": {
          "contextWindowSize": 64000
        }
      }
    ]
  },
  "env": {
    "OLLAMA_API_KEY": "ollama"
  },
  "security": {
    "auth": {
      "selectedType": "openai"
    }
  },
  "model": {
    "name": "qwen4"
  }
}
```

### 2. qwen-code-setup-checklist.md
```
# Qwen Code setup checklist (from the docs, checked 2026-12-11)

To keep a copy of any file here: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## 1. Install
- [ ] Open a terminal (Windows: PowerShell; Mac: Terminal) and type node -v. Qwen Code's npm install "requires Node.js 22+". Older or missing: get the current version from https://nodejs.org/en/download
- [ ] npm install -g @qwen-code/qwen-code@latest (Qwen Code README). Latest release was v0.29.9 (2026-12-10).
- [ ] Other routes on the README: Homebrew, brew install qwen-code; or the one-line installer (Linux/macOS: curl -fsSL https://qwen-code-assets.oss-cn-hangzhou.aliyuncs.com/installation/install-qwen-standalone.sh | bash; Windows: irm https://qwen-code-assets.oss-cn-hangzhou.aliyuncs.com/installation/install-qwen-standalone.ps1 | iex). After the one-line installer, "Restart your terminal".
- [ ] cd into your code's folder, then type qwen.

## 2. Pick how it connects (/auth menu, five options)
- [ ] Qwen Account with Subscription: needs "an active Plus or Pro subscription" from chat.qwen.ai. Qwen Code's docs said: "The Qwen OAuth free tier was discontinued on 2026-04-15."
- [ ] QwenCloud ("official recommended setup"): Token Plan, or Standard API Key (pay-as-you-go). Pick International — QwenCloud, paste the key, and Qwen Code sets the link. Keys and prices: Part 3 of this series.
- [ ] Alibaba ModelStudio: Coding Plan ("weekly quota included"), Token Plan, or Standard API Key.
- [ ] Third-party Providers: DeepSeek, Grok, MiniMax, Z.AI, Kimi, Idealab, ModelScope, OpenRouter, Requesty.
- [ ] Custom Provider: "connect a local server, proxy, or unsupported provider". After you enter the link and key, Qwen Code fetches the model IDs.
- [ ] Keep a real key out of settings.json if you can: the docs prefer ~/.qwen/.env, because "settings.json may be shared or synced".

## 3. Local route: Qwen 4 through Ollama
- [ ] Qwen 4 in Ollama: ollama run qwen4 (Ollama lists the download at 36GB - 37GB). Part 2 of this series covers it.
- [ ] Raise Ollama's context first. Ollama's docs set it by graphics memory (VRAM): under 24 GiB, "4k context"; 24-48 GiB, "32k context"; 48 GiB or more, "256k context"; and coding tools "should be set to at least 64000 tokens". App: the slider in Ollama's settings. No app: OLLAMA_CONTEXT_LENGTH=64000 ollama serve.
- [ ] Copy settings.json into the .qwen folder in your home folder (~/.qwen/settings.json; on Windows C:\Users\YOUR-NAME\.qwen\settings.json). If you already have one, merge the qwen4 entry in instead of replacing the file.
- [ ] Or skip the file: /auth, Custom Provider, link http://localhost:11434/v1, key ollama (any placeholder; Ollama ignores it).
- [ ] Type qwen in your code's folder: it starts on qwen4 with no sign-in ("After saving the file, just run qwen").
- [ ] Check with ollama ps: the CONTEXT column and the PROCESSOR split (100% GPU is best, per Ollama's docs).
- [ ] The same entry shape works for vLLM (http://localhost:8000/v1) and LM Studio (http://localhost:1234/v1), per Qwen Code's docs.

## 4. Qwen Code vs Claude Code (makers' pages, checked 2026-12-11; facts, not a verdict)
- [ ] Qwen Code: Apache 2.0; "Supports OpenAI, Anthropic, Gemini, and Qwen APIs. Any third-party provider or local model (Ollama / vLLM)." The tool is open source (Apache 2.0); the model is a plan, a key, or your own machine.
- [ ] Claude Code: "requires a Pro, Max, Ultra, Team, Enterprise, or Console account. The free claude.ai plan does not include Claude Code access." Pro was $20 a month billed monthly, or $17 a month billed yearly ($200 up front). Licence: "All rights reserved." Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway".

## 5. Other open-source coding tools
- [ ] Cline (Apache 2.0): https://github.com/cline/cline
- [ ] OpenCode (MIT): https://github.com/anomalyco/opencode
- [ ] Continue (Apache 2.0): https://github.com/continuedev/continue
- [ ] Claude Code Router (MIT): https://github.com/musistudio/claude-code-router
- [ ] Gemini CLI (Apache 2.0), where Qwen Code began: https://github.com/google-gemini/gemini-cli

Sources: github.com/QwenLM/qwen-code ; qwenlm.github.io/qwen-code-docs/en/users/configuration/auth ; Qwen Code docs model-providers.md and settings.md ; docs.ollama.com/context-length ; docs.ollama.com/api/openai-compatibility ; ollama.com/library/qwen4 ; code.claude.com/docs/en/setup ; claude.com/pricing ; code.claude.com/docs/en/llm-gateway
```
