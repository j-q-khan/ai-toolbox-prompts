# Full code: AI News December 2026: DeepSeek V4.1 Flash API, and How to Use It

The commands for the first call, from DeepSeek's own docs (checked 2026-12-21), and the is-it-for-me checklist. Nothing here was run for this video. Use a throwaway key with a small balance while you test, and never paste a real key into a shared file.

### step-2-set-key
```
# Mac or Linux terminal
export DEEPSEEK_API_KEY=sk-...your-key
# Windows PowerShell
$env:DEEPSEEK_API_KEY="sk-...your-key"
```

### step-3-first-call
```
curl https://api.deepseek.com/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${DEEPSEEK_API_KEY}" \
  -d '{
        "model": "deepseek-flash",
        "messages": [
          {"role": "system", "content": "You are a helpful assistant."},
          {"role": "user", "content": "Hello!"}
        ],
        "thinking": {"type": "enabled"},
        "reasoning_effort": "high",
        "stream": false
      }'
```

### example-output (Example output, not run)
```
"content": "Hello! How can I help you today?"
"usage": {
  "prompt_tokens": 13,
  "completion_tokens": 10,
  "total_tokens": 23
}
```

### first-call.py (the docs' Python version, for Windows, Mac or Linux)
```
# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Hello"},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

print(response.choices[0].message.content)
```

### deepseek-flash-is-it-for-me.md
```
# DeepSeek V4.1 Flash API: is it for me? (facts checked 2026-12-21, DeepSeek's own docs and privacy policy only)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What it is
- [ ] DeepSeek V4.1 Flash, updated December 14, 2026 (DeepSeek-V4.1-Flash-1214). Model name: deepseek-flash, unchanged.
- [ ] DeepSeek says the calling method and price are the same as the October version (1017).
- [ ] DeepSeek says, from its own tests: better at long agent tasks, parallel tool calls, better at operating a computer through an agent app once you grant permission.

## It fits me if
- [ ] I'm building a small app, or running a coding agent, and I pay per use.
- [ ] I only chat? Then DeepSeek's own website and app already use it: nothing to set up.

## First call (DeepSeek's docs)
- [ ] Create a key on the DeepSeek Platform (platform.deepseek.com). Keep it secret.
- [ ] Top up: an empty balance returns error 402, Insufficient Balance.
- [ ] Set DEEPSEEK_API_KEY in my terminal, then send the docs' first call with model deepseek-flash: https://api-docs.deepseek.com/

## Cost (per million tokens, off-peak / peak, were, when checked 2026-12-21)
- [ ] Input, cache hit: $0.003 / $0.006. Input, cache miss: $0.15 / $0.30. Output: $0.60 / $1.20.
- [ ] Peak: 01:00-04:00 and 06:00-10:00 UTC, Monday to Friday, except Chinese public holidays. Weekends and Chinese public holidays are off-peak all day.
- [ ] Pay as you go: watch the balance when an agent runs for hours. Check https://api-docs.deepseek.com/quick_start/pricing before you spend.

## Data
- [ ] DeepSeek's privacy policy (last updated Feb 10, 2026): "we directly collect, process and store your Personal Data in People's Republic of China."
- [ ] Decide what I'm allowed to send before I send customer or private data. Not legal advice: https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html

Sources: api-docs.deepseek.com ; api-docs.deepseek.com/quick_start/pricing ; api-docs.deepseek.com/updates ; api-docs.deepseek.com/quick_start/error_codes ; cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html
```
