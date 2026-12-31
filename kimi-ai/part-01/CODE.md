# Full code: Kimi AI Explained: K3.1 Pro vs K3.2 Flash vs K3, Which Kimi Model to Use?

This video's file, written from the pages in Sources (checked 2026-12-31), not run. To save it yourself: on Windows, open Notepad, paste it, choose File, Save As, set "Save as type" to "All files" and name it which-kimi-should-i-use.md (or copy it, open PowerShell and run: Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\which-kimi-should-i-use.md"); on a Mac, open TextEdit, choose Format, Make Plain Text, paste it and save it as which-kimi-should-i-use.md in Documents (or copy it, open Terminal and run: pbpaste | tee ~/Documents/which-kimi-should-i-use.md).

### 1. which-kimi-should-i-use.md
```
# Which Kimi should I use? (checked 2026-12-31)

Kimi's current models from Moonshot AI. Prices are per 1 million tokens (a token is a small piece of text, often part of a word), as listed on Moonshot AI's API pricing page on 2026-12-31. Check the page before you pay: prices change. There are no free API models; the API needs a 1 US dollar minimum top-up.

| If you want... | Use (API name) | Input | Size | Price in / cached / out | Files to download? | Licence |
|---|---|---|---|---|---|---|
| Hard, many-step work | K3.1 Pro (kimi-k3.1-pro) | text, image | 2.8T total, 104B active | $2.00 / $0.20 / $10.00 | yes | Kimi K3.1-Pro License (modified MIT) |
| The same model, about 2-3x faster | K3.1 Pro Highspeed (kimi-k3.1-pro-highspeed) | text, image | same model | $4.00 / $0.20 / $20.00 | no separate files | - |
| Cheap everyday work, images and video in | K3.2 Flash (kimi-k3.2-flash) | text, image, video | not published | $0.30 / $0.006 / $1.20 | not yet ("in the coming weeks") | not published |
| Usually skip: older, dearer per token | K3 (kimi-k3) | text, image | 2.8T total, 104B active | $3.00 / $0.30 / $15.00 | yes | Kimi K3 License (modified MIT) |

All four: a 1M-token context window, and thinking is always on (you pick the effort). In the Kimi app, the model selector is in the lower-right corner of the input box; K3 is under "More models". Free accounts start on Instant, paid plans on K3.1 Pro. High-Speed mode in the app needs the Pro plan or higher.

## What Moonshot AI shows each one doing (Moonshot AI's own pages, not run by us)
- K3.1 Pro (blog 2026-10-24, weights 2026-11-02): "our flagship model for long-horizon coding and end-to-end knowledge work". Its docs show it building "a mythical Eastern celestial palace in Unreal Engine 5.8" with "36 million source triangles". On Moonshot AI's own table: SWE Marathon v1.1 51.7 against Claude Opus 5.5's 46.3; Terminal-Bench 4.0 65.7 against 66.4. The table compares older rivals only (no Sonnet, Opus 5.6, Fable 5.2 or GPT-6.3 Astra).
- K3.2 Flash (blog 2026-12-22): "our first attempt to build a smaller model"; it "complements rather than replaces K3.1 Pro". Moonshot AI's own test: "In a 72-scene Blender reconstruction task, coordinating 10 Flash subagents with K3.1 Pro reduced execution time from 3.5 hours to 1.8 hours with roughly 65% fewer tokens than using K3.1 Pro alone." Its own limits: "K3.2 Flash tends to over-explain"; "We recommend Low or High for everyday use and Max for the most challenging tasks"; it "may occasionally explore files or directories outside the scope of a task".
- K3 (blog 2026-07-16, weights 2026-07-27): "Kimi's previous-generation flagship"; it "edited its own teaser video from 56 source clips". Its own blog: "its overall performance still trails the most powerful proprietary models". Marked "(retiring soon)" in Kimi Code.

## Next to Claude (when checked, 2026-12-31)
- K3.1 Pro's list price ($2 in, $10 out) is the same as Claude Sonnet 5.6's. Claude Opus 5.6 is $4 in, $20 out.
- Artificial Analysis Intelligence Index, December 31, 2026: Claude Opus 5.6 (Max) 65.2, Claude Sonnet 5.6 (Max) 59.3, K3.2 Flash (Max) 43.7, K3.1 Pro (Max) 43.2. Artificial Analysis calls Flash "very verbose": 297k output tokens per task, against 79.8k for K3.1 Pro.
- Kimi's case: open weights you can download (K3, K3.1 Pro) and Flash's low price. Not cheaper than Claude everywhere.

## Licence, in plain words (K3 and K3.1 Pro)
- Modified MIT: use, change, share and sell, as long as you keep the notice, plus extra clauses for very big businesses.
- A Model-as-a-Service business whose group revenue is over 20 million US dollars in any 12 months must sign an agreement with Moonshot AI before commercial use.
- A product with over 100 million monthly users, or over 20 million US dollars in monthly revenue, must prominently display "Kimi K3" (or "Kimi K3.1-Pro").
- Internal use, and use through Moonshot AI's own products or certified partners, is exempt. At home, nothing changes.
- Read the LICENSE file on the model's own page before you build anything to sell. This is not legal advice.

## Running it at home
- The official K3 and K3.1 Pro files are about 1.56 TB, already quantised. Moonshot AI recommends "64 or more accelerators".
- Unsloth's community 1-bit K3 file (Unsloth's own work, not Moonshot AI's): 594 GB, about 610 GB of memory by Unsloth's figures.
- K3.2 Flash has no files yet. For almost everyone, the app or the API is the realistic way in.

## Official pages
- Kimi app: https://www.kimi.com
- Choosing a model in the app: https://www.kimi.com/en/help/others/model-mode-selection
- Model list: https://platform.kimi.ai/docs/models
- API pricing: https://platform.kimi.ai/docs/pricing/chat
- K3.1 Pro: https://www.kimi.com/blog/kimi-k3-1-pro
- K3.2 Flash: https://www.kimi.com/blog/kimi-k3-2-flash
- K3: https://www.kimi.com/blog/kimi-k3
- Model files: https://huggingface.co/moonshotai

Sources: kimi.com/en/help/others/model-mode-selection ; platform.kimi.ai/docs/models ; platform.kimi.ai/docs/pricing/chat ; platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart ; platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart ; kimi.com/blog/kimi-k3-1-pro ; kimi.com/blog/kimi-k3-2-flash ; kimi.com/blog/kimi-k3 ; huggingface.co/moonshotai (model cards and LICENSE files) ; platform.claude.com/docs/en/about-claude/pricing ; artificialanalysis.ai ; unsloth.ai/docs/models/kimi-k3
```
