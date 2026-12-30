# Full code: GLM 5.2 vs 5.3 vs 5.4: Which GLM AI Model Should You Use?

This video's file, written from the pages in Sources (checked 2026-12-30), not run. To save it yourself: on Windows, open Notepad, paste it, choose File, Save As, set "Save as type" to "All files" and name it which-glm-should-i-use.md (or copy it, open PowerShell and run: Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\which-glm-should-i-use.md"); on a Mac, open TextEdit, choose Format, Make Plain Text, paste it and save it as which-glm-should-i-use.md in Documents (or copy it, open Terminal and run: pbpaste | tee ~/Documents/which-glm-should-i-use.md).

### 1. which-glm-should-i-use.md
```
# Which GLM should I use? (checked 2026-12-30)

Four GLM 5 models from Z.ai. Prices are per 1 million tokens (a token is a small piece of text, often part of a word), as listed on Z.ai's pricing page on 2026-12-30. Check the page before you pay: prices change.

| If you want... | Use | Input | Size (Z.ai's GitHub) | Price in / cached / out | Coding Plan? | Licence |
|---|---|---|---|---|---|---|
| The newest flagship | GLM-5.4 (glm-5.4) | text, image, video, file | 744B total, 40B active | $1.40 / $0.26 / $4.40 | yes | glm-5.4 (extra rule below) |
| Cheap work, or pictures and video in | GLM-5.3-Flash (glm-5.3-flash) | text, image, video, file | 320B total, 18B active | $0.15 / $0.03 / $0.50 | yes | MIT |
| A full-size model with the plainest licence | GLM-5.2 (glm-5.2) | text only | 744B total, 40B active | $1.40 / $0.26 / $4.40 | no | MIT, "no regional limits" |
| Usually skip: same price as GLM-5.4 | GLM-5.3 (glm-5.3) | text only | 744B total, 40B active | $1.40 / $0.26 / $4.40 | yes (more credits per token than GLM-5.4) | glm-5.3 (extra rule below) |

All four: 1M-token context window, 128K tokens of output at most.

## What Z.ai shows each one doing (Z.ai's own pages)
- GLM-5.2 (2026-06-16): long jobs. Its docs suggest taking over a whole codebase, long refactoring, and code-to-video with Remotion. Its own blog says it "shows more potential hacking behavior than GLM-5.1", and Z.ai added "an anti-hack module for both RL training and evaluation".
- GLM-5.3 (2026-08-18): "the same base model as GLM-5.2, with all improvements driven by post-training". Z.ai's numbers on its own Z.ai Code Bench: GLM-5.3 31.4% (High effort), Claude Opus 4.8 29.5%, Claude Fable 5 39.5% (Max effort). With security teams in China, after expert review: "2,436 vulnerabilities across 269 projects".
- GLM-5.3-Flash (2026-08-26): "the first natively multimodal model in the GLM-5 series"; Z.ai says it "outperforms GLM-5.2 across benchmarks and real-world workloads at one-tenth the price". Suggested jobs: screenshots or screen recordings into working apps, Blender scenes refined over "at least four rounds".
- GLM-5.4 (blog 2026-11-23, weights 2026-12-23): "the first built on the Loop Transformer architecture"; it "loops 28 layers of the GLM-5 base model for two iterations". Demos: a self-narrated music video, a 6-axis robotic arm in FreeCAD, a complete game. Its own stated limit: "it tends to get caught in overly long 'marathon thinking' loops".

## Licences, in plain words
- MIT (GLM-5.2, GLM-5.3-Flash): use, change, share and sell, as long as you keep the copyright notice.
- glm-5.3 and glm-5.4 (Z.ai's own): the same freedoms, plus one rule. A Model-as-a-Service business whose group revenue exceeds 10 billion US dollars (GLM-5.3) or 1 billion US dollars (GLM-5.4) "must pass Z.AI's security review before using the Software or its derivative works for any commercial purpose". For use at home or in a small business, this changes nothing.
- The GLM-5.2 licence file reads "Copyright (c) 2026 Zhipu AI".
- Read the LICENSE file on the model's own page before you build anything to sell. This is not legal advice.

## Ways to use it
- Pay per token: Z.ai's API (all four models).
- Coding Plan: "Starting at just 18 USD per month". "All plans support GLM-5.4, GLM-5.3 and GLM-5.3-Flash" (not GLM-5.2). Off-peak hours use 50% of the usual credits; peak is Monday to Friday, 14:00-18:00 Singapore time (UTC+8).
- Download the files: https://huggingface.co/zai-org. No ordinary computer runs the 744B models; GLM-5.3-Flash is the realistic route at home and is still big.

## Official pages
- GLM-5.4: https://docs.z.ai/guides/llm/glm-5.4
- GLM-5.3: https://docs.z.ai/guides/llm/glm-5.3
- GLM-5.3-Flash: https://docs.z.ai/guides/vlm/glm-5.3-flash
- GLM-5.2: https://docs.z.ai/guides/llm/glm-5.2
- Pricing: https://docs.z.ai/guides/overview/pricing
- Coding Plan: https://docs.z.ai/devpack/overview
- Model files: https://huggingface.co/zai-org

Sources: docs.z.ai/release-notes/new-released ; docs.z.ai/guides/llm/glm-5.2 ; z.ai/blog/glm-5.2 ; docs.z.ai/guides/llm/glm-5.3 ; docs.z.ai/guides/vlm/glm-5.3-flash ; docs.z.ai/guides/llm/glm-5.4 ; z.ai/blog/glm-5.4 ; huggingface.co/zai-org (model cards and LICENSE files) ; github.com/zai-org/GLM-5 ; docs.z.ai/guides/overview/pricing ; docs.z.ai/devpack/overview
```
