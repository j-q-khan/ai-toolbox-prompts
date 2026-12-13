# Full code: AI Drug Discovery: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-drug-discovery-ai-tools.md
```
# Top 10 free, open-source AI tools for drug discovery research (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-drug-discovery-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

These are research software tools, not medical advice. Nothing here tests a drug on people. Check every result and every citation yourself: what an AI model or an assistant gives you is a starting point. Unpublished or patient data goes only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder.
- Use public structures and public activity data only (the example files in a project's own tutorial, public database entries). No unpublished or patient data until your institution approves the tool.
- Anything that runs in a browser notebook runs on someone else's computer: public data only there too.

## Licences in plain words
- Apache 2.0 or MIT (eight of the ten): you can use and change the code freely; keep the licence notice.
- Meeko (LGPL 2.1) and gnina (dual-licensed under GPL and Apache): you can use and change them, but changes you share to the code itself stay open. gnina's README says its GPL side comes from a GPL dependency.

## Model weights
- gnina: the trained models are a download of their own (github.com/gnina/models, Apache 2.0 licence key, checked 2026-12-13), free to use.
- REINVENT 4: the public prior models are on Zenodo (record 15641296, licence apache2.0, checked 2026-12-13), free to use.
- Any model you train yourself takes on the licence of the data you trained it on: check that before paid work.
- MolScore: several optional scoring add-ons listed in its README need their own paid licences. The framework itself is MIT.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | AutoDock Vina (Forli lab, Scripps Research) | The open-source docking engine most other tools compare themselves against | Apache 2.0 | 2026-12-09 | Start with the Basic docking tutorial in its docs, on its own public example files; pin release v1.2.7 | https://github.com/forlilab/AutoDock-Vina |
| 2 | chembl-mcp-server (community, one developer, not ChEMBL's own) | A server that lets an AI assistant look up compounds, targets and measured activity in ChEMBL, through MCP (a standard way for assistants to connect to apps). No key needed | Apache 2.0 | 2026-11-28 | Pin release v0.7.0; run it yourself rather than a third party's hosted copy | https://github.com/cyanheads/chembl-mcp-server |
| 3 | Meeko (Forli lab) | Prepares the input files AutoDock needs, and processes its output | LGPL 2.1 | 2026-12-09 | Pin release v0.8.0; shared changes stay open (see above) | https://github.com/forlilab/Meeko |
| 4 | gnina | Docking with convolutional neural network scoring; a fork of smina, itself a fork of AutoDock Vina | Apache 2.0 and GPL (dual) | 2026-12-08 | Pin release v1.3.3; its trained models are a download of their own | https://github.com/gnina/gnina |
| 5 | P2Rank | Predicts ligand-binding sites from a protein structure, using machine learning | MIT | 2026-09-10 | Pin release 2.5.1, not the 2.6 alpha tag | https://github.com/rdk/p2rank |
| 6 | PoseBusters | Plausibility checks for generated molecule poses: catches a result that cannot be physically right | MIT | 2026-10-03 | Pin release v0.6.5; run it on the project's public example files first | https://github.com/maabuu/posebusters |
| 7 | Uni-Dock (DP Technology) | GPU-accelerated docking for screening many molecules at once | Apache 2.0 | 2026-06-30 | Needs a graphics card. Pin release 1.2.0 | https://github.com/dptech-corp/Uni-Dock |
| 8 | REINVENT 4 (AstraZeneca Molecular AI) | Generative molecular design towards a property profile you define | Apache 2.0 | 2026-12-11 | Intermediate. Pin release v4.9; the public prior models are a separate Zenodo download | https://github.com/MolecularAI/REINVENT4 |
| 9 | MolScore | Scores, evaluates and benchmarks what a generative run produced | MIT | 2026-04-08 | Intermediate. Still labelled beta (latest release v2.0.0-beta): treat its numbers that way | https://github.com/MorganCThomas/MolScore |
| 10 | medchem (datamol-io) | Molecular filters for drug discovery: takes the junk out of a generated set | Apache 2.0 | 2026-09-28 | Pin release 2.1.1; its optional Lilly rules build from upstream source | https://github.com/datamol-io/medchem |

## The mistake to avoid
Don't trust a docking score on its own. A good score only ranks a guess, and a pose that scores well can still be chemically impossible, which is what PoseBusters was built to catch. Check the pose, the preparation steps and the units before anything else.

## Also worth knowing
- ChEMBL's data is made available under a Creative Commons Attribution-Share Alike 3.0 Unported License (ebi.ac.uk/chembl, checked 2026-12-13).
- Two more live, well-kept projects that did not fit the ten: Open Free Energy (openfe, MIT) for physics-based free energy calculations, and PLIP (GPL 2.0) for explaining why a pose scored as it did.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its LICENSE or README, 2026-12-13.
```
