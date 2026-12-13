# Full code: AI for Chemistry: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-chemistry-ai-tools.md
```
# Top 10 free, open-source AI tools for chemistry research (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-chemistry-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI assistant or model gives you is a starting point. Unpublished data goes only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder.
- Use public molecules (from PubChem, for example) or invented ones only. No unpublished data until your institution approves the tool.
- Online pages (Datamol's Try Online link, Google Colab for DeepChem's tutorials) run on someone else's computer: public molecules only there too.

## Licences in plain words
- MIT, BSD 3-Clause, Apache 2.0 (all ten): you can use and change the code freely; keep the licence notice.

## Model weights
- molfeat: the code is Apache 2.0, but downloaded model weights have their own terms, and one model (Mol-JEPA) is for non-commercial use only (CC BY-NC 4.0). Check each model's licence before paid work.
- AiZynthFinder: the trained models are separate downloads; check their own terms before paid work.
- Chemprop and DeepChem train models on data you give them; check the licence of any dataset or pretrained model you use.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | RDKit | A free toolkit for handling molecules in Python (cheminformatics and machine learning) | BSD 3-Clause | 2026-12-13 | Start with the Getting Started guide; pin release 2026.9.3 in a test folder | https://github.com/rdkit/rdkit |
| 2 | pubchem-mcp-server (community, one developer, not PubChem's own) | A server that lets an AI assistant look up compounds, properties and safety data in PubChem, through MCP (a standard way for assistants to connect to apps). No key needed | Apache 2.0 | 2026-12-09 | Pin release v0.9.2; run it yourself rather than a third party's hosted copy | https://github.com/cyanheads/pubchem-mcp-server |
| 3 | rdkit-mcp-server (community, TandemAI, not RDKit's own) | A server that lets an AI assistant use RDKit when you ask in plain words | MIT | 2026-05-04 | No GitHub release: pin tag v0.2.3. Its test client calls a paid API; the server itself doesn't | https://github.com/tandemai-inc/rdkit-mcp-server |
| 4 | DeepChem | A broad open toolkit for machine learning in chemistry, drug discovery, materials and biology | MIT | 2026-08-20 | Its tutorials run in Google Colab; pin release 2.8.0 locally | https://github.com/deepchem/deepchem |
| 5 | Chemprop | Predicts a molecule's properties from its structure | MIT | 2026-12-13 | Pin release v2.3.1; start with its example notebooks and public data | https://github.com/chemprop/chemprop |
| 6 | molfeat | Turns molecules into numbers a model can use | Apache 2.0 | 2026-09-09 | Pin release 1.0.0; check each downloadable model's own licence (see above) | https://github.com/datamol-io/molfeat |
| 7 | Datamol | A light layer on top of RDKit with sensible defaults | Apache 2.0 | 2026-11-20 | Try Online link in its README; pin release 0.13.0 locally | https://github.com/datamol-io/datamol |
| 8 | AiZynthFinder (AstraZeneca Molecular AI) | Plans a retrosynthesis: works backwards from a target molecule to starting materials you can buy | MIT | 2026-04-13 | Intermediate. Pin release v4.4.1; see the model note above | https://github.com/MolecularAI/aizynthfinder |
| 9 | ChemGraph (Argonne National Laboratory) | An agent (an assistant that takes steps on its own) that turns a plain request into building a molecule, running a simulation and writing up the result | Apache 2.0 | 2026-12-07 | Intermediate. Pin release v0.7.0; it can run commands and write files, so a test folder only | https://github.com/argonne-lcf/ChemGraph |
| 10 | PySCF | Quantum chemistry calculations in Python | Apache 2.0 | 2026-12-12 | Intermediate. Pin release v2.15.1 | https://github.com/pyscf/pyscf |

## The mistake to avoid
Don't trust a number because a model or an agent gave it. ChemGraph's own README says: "Review generated inputs, calculator settings, convergence, units, and scientific conclusions before relying on a result."

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its LICENSE or README, 2026-12-13.
```
