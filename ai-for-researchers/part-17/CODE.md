# Full code: AI for Biochemistry: Top 10 Open-Source AI Protein Tools for Researchers

The one file for this video, written from the projects' own READMEs, licence files, terms, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-biochemistry-ai-tools.md
```
# Top 10 free, open-source AI protein tools for biochemistry (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-biochemistry-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A predicted structure is a prediction, not a measurement: look at the confidence score that comes with it, treat low-scoring parts as a question, and say in any write-up which model and which version produced it. Unpublished sequences, results under an embargo and anything under a data agreement go only into tools your institution allows.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page or PyPI), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment.
- Use the project's own examples, published sequences or invented ones. No unpublished sequences until your institution approves the tool.
- Sequence-search servers send your sequence off your computer. ColabFold's notebooks and Boltz's --use_msa_server option both call a public MMseqs2 server (Boltz's default URL is https://api.colabfold.com). Leave that option off, or use it only for invented or published sequences.

## Licences in plain words
- MIT (ColabFold, Boltz, ESM), Apache 2.0 (Chai-1, OpenFold3, PDBe MCP Servers, protein-mcp-server), BSD 3-Clause (Biotite) and the BSD licence RFdiffusion ships: you can use and change the code freely; keep the licence notice.
- Model weights are not always covered by the code licence. Where a project states it, the terms are below.

## Model weights and their terms
- Boltz: "All the code and weights are provided under MIT license, making them freely available for both academic and commercial uses" (README).
- Chai-1: "released under an Apache 2.0 License (both code and model weights)" (README).
- RFdiffusion: the LICENSE "covers both the source code and model weights referenced for download in the README file", and the README says it is "free for both non-profit and for-profit use".
- ESM: "These models are available under the MIT license" (README, Licenses section); the weights are downloaded from Hugging Face.
- OpenFold3: code Apache 2.0; the default OpenBind-0 parameters were announced as "fully open source under the Apache 2.0 licence".
- AlphaFold 3: the code is Apache 2.0, but the model parameters are not in the repository. They come only from Google, under the AlphaFold 3 Model Parameters Terms of Use (Last Modified 2024-11-09): "only available for non-commercial use by, or on behalf of, non-commercial organizations", you "must not publish or share" them, and "AlphaFold 3 and Outputs are for theoretical modeling only. They are not intended, validated, or approved for clinical use."

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | ColabFold | Structure prediction in a Colab notebook in your browser, on Google's free GPU when one is free | MIT | 2026-12-09 | Fix release v1.6.3; its sequence search uses a public MMseqs2 server | https://github.com/sokrypton/ColabFold |
| 2 | Boltz | Predicts how proteins and other molecules sit together, with binding-affinity options | MIT (code and weights) | 2026-05-29 | Fix release v2.2.1; leave --use_msa_server off for unpublished sequences | https://github.com/jwohlwend/boltz |
| 3 | Chai-1 (Chai Discovery) | Unified prediction of proteins, small molecules, DNA, RNA and glycosylations | Apache 2.0 (code and weights) | 2026-11-19 | Fix release v0.6.1; downloads weights on first use | https://github.com/chaidiscovery/chai-lab |
| 4 | AlphaFold 3 (Google DeepMind) | The AlphaFold 3 inference pipeline | Code Apache 2.0; parameters under Google's separate terms | 2026-12-10 | Intermediate. Fix release v3.0.5; parameters come only from Google, under its terms; non-commercial organisations only | https://github.com/google-deepmind/alphafold3 |
| 5 | OpenFold3 | An open biomolecular structure prediction model, a research preview | Apache 2.0 | 2026-12-08 | Intermediate. Fix release 0.5.1; check which parameter set your release expects | https://github.com/aqlaboratory/openfold-3 |
| 6 | ESM (Chan Zuckerberg Biohub) | A protein language model family (ESMC, ESMFold2) for prediction and design | MIT | 2026-12-04 | Intermediate. Fix release v3.5.1; weights come from Hugging Face | https://github.com/Biohub/esm |
| 7 | RFdiffusion (Rosetta Commons) | Generates protein structures, with or without a motif or target | BSD (code and weights) | 2026-07-15 | Intermediate. Fix release v1.1.0; an official Docker image exists | https://github.com/RosettaCommons/RFdiffusion |
| 8 | Biotite | Reads, writes and analyses sequence and structure files in Python | BSD 3-Clause | 2026-12-11 | Fix release v2.0.0 | https://github.com/biotite-dev/biotite |
| 9 | PDBe MCP Servers | Protein Data Bank in Europe data for any AI client that speaks MCP | Apache 2.0 | 2026-11-15 | Fix release v2.0.1; the graph server needs your own database | https://github.com/PDBeurope/PDBe-MCP-Servers |
| 10 | protein-mcp-server (cyanheads) | Experimental and predicted structures, search and annotation, behind one MCP surface; no API key | Apache 2.0 | 2026-11-14 | Unofficial, by one developer. Fix release v0.9.1; run it yourself rather than the author's hosted server | https://github.com/cyanheads/protein-mcp-server |

## The mistake to avoid
Don't take a predicted structure as fact. Every one of these predictors returns confidence scores beside the structure: open them, treat the low-scoring parts as a question, and never present a prediction as a measured structure.

## Also worth knowing
- Boltz's prediction docs say the samples in each output folder are "ordered by confidence score", so the first file is the model's own best guess.
- Two more live projects that did not make the ten: Foldseek (GPL-3.0), "fast and sensitive comparisons of large protein structure sets", for searching structures once you have them, and Protenix (Apache 2.0) from ByteDance, another open reproduction; note its README says the newer Protenix-v2 weights are proprietary.
- The old facebookresearch/esm repository is archived; the Chan Zuckerberg Biohub repository above is the live one.

No statistics (stars, forks, downloads) and no benchmark or accuracy numbers on purpose. Last pushes from each repo's commit feed, releases from its releases page or PyPI, licences from its licence file or README, 2026-12-13.
```
