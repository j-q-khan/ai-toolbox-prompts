# Full code: AI for Materials Science: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, LICENSE files, release pages, commit feeds and Hugging Face model pages (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-materials-science-ai-tools.md
```
# Top 10 free, open-source AI tools for materials science (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-materials-science-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A predicted energy, a predicted property or a generated crystal is something to check, not a finding: keep each model to the kind of material it was trained on, and compare a few of its answers with a method you already trust before you rely on it. Unpublished data, and anything under a data agreement, goes only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment. The Materials Project MCP server ships as a Docker image.
- Use the project's own example files, public structures or invented data. No unpublished data until your institution approves the tool.
- The Materials Project needs a free account and key. Keep the key private, and note that the MCP server sends your searches to the Materials Project.

## Licences in plain words
- MIT, BSD 3-Clause, or a modified BSD licence from Lawrence Berkeley National Laboratory (all ten): you can use and change the code freely; keep the licence notice.

## Model weights and terms
- MACE: the code is MIT, but its README says "some of the models linked above come with different licenses"; the MACE-OFF organic models are under the Academic Software License. Check each model's licence before paid work. Its README also says a v1.0 rewrite is under way and that v0.3.x remains the supported line.
- fairchem: the code is MIT, but "Models/checkpoint licenses vary by application area". The UMA models need a Hugging Face account and an approved access request, under the FAIR Chemistry License v1.
- MatGL: the code is BSD 3-Clause; its re-trained models now live on Hugging Face (materialyze), and the model card checked names no licence. Ask its makers before paid work.
- MatterGen: code and weights (on Hugging Face) are MIT. Its README says the checkpoints were re-trained and are not identical to the paper's, and some training structures can't be shared for licence reasons, so results may differ from the paper.
- CHGNet and MatterSim ship their pretrained models with the code (MatterSim: v1.0.0-1M and v1.0.0-5M).

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | pymatgen | Python library for materials analysis: crystal structures, phase diagrams, file formats for the main simulation codes, and a link to the Materials Project | MIT | 2026-12-06 | Fix release v2026.10.24 | https://github.com/materialsproject/pymatgen |
| 2 | Materials Project MCP (community, by benedictdebrah, not the Materials Project's own) | Lets an AI assistant such as Claude search the Materials Project database through the Model Context Protocol | MIT | 2026-05-20 | No tagged release yet: one author, so treat with extra care; needs a free Materials Project key, Docker Desktop, Python 3.12 or newer | https://github.com/benedictdebrah/materials-project-mcp |
| 3 | matminer | Data mining for materials science: turns materials data into features a machine-learning model can use; every featurizer has a citations() function | Modified BSD (Lawrence Berkeley National Laboratory) | 2026-12-11 | Fix release v0.10.1; Python 3.11 or newer | https://github.com/hackingmaterials/matminer |
| 4 | MACE | Fast machine-learning interatomic potentials, with ready-trained foundation models for 89 elements | Code MIT; some models under other licences | 2026-12-10 | Intermediate. Fix release v0.3.17; check each model's licence | https://github.com/ACEsuit/mace |
| 5 | CHGNet | Pretrained universal potential for charge-informed atomistic modelling; predicts energy, forces, stress and magnetic moments | Modified BSD (Lawrence Berkeley National Laboratory) | 2026-11-29 | Intermediate. Fix release v0.4.2; Python 3.10 or newer; runs on an ordinary processor | https://github.com/CederGroupHub/chgnet |
| 6 | MatterSim (Microsoft) | Deep-learning atomistic model across elements, temperatures and pressures, designed for bulk materials | MIT | 2026-12-04 | Intermediate. Fix release v1.3.0; Python 3.12 or newer; take care beyond bulk materials (surfaces, interfaces) | https://github.com/microsoft/mattersim |
| 7 | fairchem (Meta FAIR Chemistry) | Meta's repository of chemistry and materials models and data, including the UMA models | Code MIT; model licences vary | 2026-12-12 | Intermediate. Fix release fairchem_core-2.26.0; UMA models need a Hugging Face sign-in and access request | https://github.com/facebookresearch/fairchem |
| 8 | MatGL | Materials Graph Library: graph deep learning for potentials and property prediction | BSD 3-Clause | 2026-12-07 | Intermediate. Fix release v4.2.0; model card names no licence | https://github.com/materialyzeai/matgl |
| 9 | MatterGen (Microsoft) | Generative model that proposes new inorganic materials, steered toward target properties | MIT (weights MIT) | 2026-12-10 | Intermediate. Fix release v1.0.3; results may differ from the paper | https://github.com/microsoft/mattergen |
| 10 | Matbench Discovery | Leaderboard ranking machine-learning interatomic potentials on crystal stability, geometry, phonons and more | MIT | 2026-12-12 | Fix release v1.4.0; its README says a ranking can't give the complete picture | https://github.com/janosh/matbench-discovery |

## The mistake to avoid
Don't trust a model beyond what it was trained on. MatterSim's README says it is designed for bulk materials and to take care with surfaces, interfaces and long-range effects; MACE's README warns its MACE-MP energies are not directly comparable with the Materials Project's corrected energies or CHGNet's. Keep each model to its kind of material, and check a few answers with a method you already trust before you rely on it.

## Also worth knowing
- MatterSim asks you to name the exact model version and checkpoint (for example MatterSim-v1.0.0-1M) when you report results, not only "MatterSim".
- Two more live projects that did not make the ten: mp-api, the Materials Project's own Python client (modified BSD), which pymatgen and the MCP server already use; and TorchSim (MIT), an engine that runs these potentials on a graphics card.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its LICENSE file or README and from Hugging Face, 2026-12-13.
```
