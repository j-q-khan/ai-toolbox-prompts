# Full code: DaVinci Resolve AI Tools: What's Free and What Needs Studio 21

This video's file, written 2026-12-08 from Blackmagic's own feature list, Studio page and readme, not run. The copyable file in `guide/davinci-resolve-ai-github/part-01/` matches this block byte for byte, and `BUILD-PROMPT.md` carries the build prompt above. Save the block as free-vs-studio-ai-tools.md in any text editor.

### free-vs-studio-ai-tools.md
```
# DaVinci Resolve AI tools: free vs Studio (checked 2026-12-08)

Source: Blackmagic Design, "DaVinci Resolve 21.1 Studio and iPad Features" (September 2026)
https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf
Fetched and checked by eye on 2026-12-08. This is Blackmagic's 21.1 list; the 21.2 and 21.2.1
readmes add no new AI tools by our reading. Blackmagic's own caveat: "This document serves as a
general indication of differences" and "This content is subject to change without notice."
"Yes" in the Desktop column = in the free version of DaVinci Resolve. "Studio" = DaVinci Resolve
Studio only. Footnote (6): "Uses DaVinci Neural Engine AI."

## In the free version (Desktop: Yes)

| Feature, as the PDF names it | PDF table | Desktop |
|---|---|---|
| Auto Color | DaVinci Neural Engine (6) | Yes |
| Shot Matching | DaVinci Neural Engine (6) | Yes |
| Gyroscopic Stabilization | DaVinci Neural Engine (6) | Yes |
| Dialogue Leveler (6) | Audio | Yes |
| Subtitles (typed or imported, not from audio) | Timeline Features | Yes |

## DaVinci Resolve Studio only (Desktop: Studio)

| Feature, as the PDF names it | PDF table | Desktop |
|---|---|---|
| Analyzing for People | DaVinci Neural Engine (6) | Studio |
| Audio classification | DaVinci Neural Engine (6) | Studio |
| DaVinci Neural Engine based deinterlacing | DaVinci Neural Engine (6) | Studio |
| Fairlight Audio Assistant | DaVinci Neural Engine (6) | Studio |
| IntelliCut | DaVinci Neural Engine (6) | Studio |
| IntelliSearch | DaVinci Neural Engine (6) | Studio |
| IntelliScript | DaVinci Neural Engine (6) | Studio |
| IntelliTrack Point Tracker | DaVinci Neural Engine (6) | Studio |
| Magic Mask | DaVinci Neural Engine (6) | Studio |
| Motion Deblur | DaVinci Neural Engine (6) | Studio |
| Music Editor | DaVinci Neural Engine (6) | Studio |
| Multicam SmartSwitch | DaVinci Neural Engine (6) | Studio |
| Scene cut detection | DaVinci Neural Engine (6) | Studio |
| Show Music Beats | DaVinci Neural Engine (6) | Studio |
| Smart Reframe | DaVinci Neural Engine (6) | Studio |
| Speed Warp | DaVinci Neural Engine (6) | Studio |
| SlateFinder | DaVinci Neural Engine (6) | Studio |
| SlateID | DaVinci Neural Engine (6) | Studio |
| Speech Generator | DaVinci Neural Engine (6) | Studio |
| Speaker Detection from Audio | DaVinci Neural Engine (6) | Studio |
| Subtitles and Transcriptions from Audio | DaVinci Neural Engine (6) | Studio |
| SuperScale | DaVinci Neural Engine (6) | Studio (RTX Video options on some platforms) |
| Subtitle animation | DaVinci Neural Engine (6) | Studio |
| UltraNR Noise Reduction | DaVinci Neural Engine (6) | Studio |
| Voice Convert | DaVinci Neural Engine (6) | Studio (footnote 10: "Requires a GPU with 8 GB VRAM") |
| Voice Isolation (6) | Audio | Studio |
| Music Remixer (6) | Audio | Studio |
| Dialogue Separator (6) | Audio | Studio |
| Dialogue Matcher (6) | Audio | Studio |
| Relight (6) | Resolve FX | Studio |
| Stylize (6) | Resolve FX | Studio |
| UltraSharpen | Resolve FX | Studio |
| Extras Download Manager | General | Studio |
| AI Assistants (Requires an MCP-compatible AI assistant) | General | Studio |
| Scripting API | General | Studio (footnote 7: "Not available in Mac App Store installations.") |

## Price (checked 2026-12-08)

DaVinci Resolve Studio 21 was $295 on Blackmagic's Studio page ("Buy Online Now $295", no sale line):
https://www.blackmagicdesign.com/products/davinciresolve/studio
The free version of DaVinci Resolve is a free download. Check today's price before you buy.

## Hardware for the AI tools (Studio 21.2.1 readme, "Updated November 30, 2026.")

https://www.blackmagicdesign.com/support/content/readme/26c0f3fee6c042a09b025c5d14accb01
- macOS: "At least 16 GB for advanced AI tools."
- Windows: "At least 16 GB VRAM for advanced AI tools."
- Linux: "At least 16 GB VRAM for advanced AI tools."
VRAM is the memory on your graphics card. On a Mac, the readme gives a memory figure instead (our reading: the Mac shares its memory with the graphics).

## The free version's other limits (Blackmagic's Studio page and the free 21.2.1 readme)

- Edit and finish "up to 60 fps in resolutions as high as Ultra HD 3840 x 2160."
- One processing GPU on Windows and Linux; multiple GPUs need Studio.

## Before you test a Studio AI tool

Some tools need their AI model downloaded first. From the DaVinci Resolve 21 New Features Guide
(April 2026): "You can download the IntelliSearch models from DaVinci Resolve > Extras Download
Manager."
https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf

## Your own check (fill in)

- The tools I want: ______________________
- Any of them marked Studio? yes / no
- My graphics card memory (or Mac memory): ____ GB  (Blackmagic's line: 16 GB)
- Price on Blackmagic's Studio page today: $____  (date: ________)
```
