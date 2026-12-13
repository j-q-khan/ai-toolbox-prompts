# Full code: AI for Genetics: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, LICENSE and COPYING files, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-genetics-ai-tools.md
```
# Top 10 free, open-source AI tools for genetics (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-genetics-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A variant call or a predicted effect is something to check, not a finding: match a variant caller's model to the machine your data came from, and compare its calls with a truth set before you trust it on your own data. Unpublished data, participants' data and anything under an ethics or data agreement goes only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment. DeepVariant, Clair3 and GATK publish Docker images.
- Use the project's own public test data or invented data. No unpublished or participant data until your institution approves the tool.
- AlphaGenome's online service is a Google DeepMind service: what you send goes to it, under its terms of use. Read them first.

## Licences in plain words
- MIT, BSD 3-Clause or Apache 2.0 (nine of the ten): you can use and change the code freely; keep the licence notice.
- PLINK 2: GPL 3.0 (its libraries LGPL 3.0). If you change it and share the changes, they must stay open under the same licence.

## Model weights and terms
- AlphaGenome: the client and model code are Apache 2.0, but its README says "The API is offered free of charge for non-commercial use", and the model weights need "our non-commercial model terms". Non-commercial work only, unless the terms say otherwise.
- Borzoi: the code is Apache 2.0; the trained model files are .h5 downloads, and the README gives them no licence of their own. Ask its makers before any paid work.
- Evo 2: code and weights (on Hugging Face) are Apache 2.0. Every model needs a graphics card; its README says the 40B, 20B and 1B models need an NVIDIA Hopper card, and the 7B models run on any supported one.
- DeepVariant and Clair3 ship their trained models with the code, one per kind of sequencing data. Clair3's README warns that its v1 models don't work with v2.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | DeepVariant (Google) | Finds DNA variants in aligned sequencing reads with a neural network | BSD 3-Clause | 2026-03-19 | Fix release v1.10.0 (Docker image google/deepvariant:1.10.0); its quick start has a small public test set and a truth-set check; needs a computer with AVX | https://github.com/google/deepvariant |
| 2 | Clair3 (University of Hong Kong) | Finds small variants in long-read sequencing, with a trained model per platform | BSD 3-Clause | 2026-12-11 | Fix release v2.0.6; pick the model for your platform; v1 models don't work with v2 | https://github.com/HKU-BAL/Clair3 |
| 3 | GATK (Broad Institute) | The Genome Analysis Toolkit, the standard set of tools for variant discovery | Apache 2.0 | 2026-12-11 | Fix release 4.7.0.0; needs Java 17 | https://github.com/broadinstitute/gatk |
| 4 | AlphaGenome (Google DeepMind) | Predicts what a DNA change does to gene expression, splicing and more, across up to 1 million base pairs | Code Apache 2.0; service and weights non-commercial | 2026-12-04 (client), 2026-12-09 (model code) | Intermediate. Fix release v2.1.0 (client) or v0.4.0 (model code); needs a free key from its own site; non-commercial use only | https://github.com/google-deepmind/alphagenome |
| 5 | Evo 2 (Arc Institute) | A DNA language model for long DNA sequences, up to 1 million base pairs; scores the likelihood of a sequence, which its notebooks use for variant effect prediction | Apache 2.0 (weights apache-2.0) | 2026-06-19 | Intermediate. Fix release v0.5.0; needs a graphics card; the 40B, 20B and 1B models a top-end one | https://github.com/ArcInstitute/evo2 |
| 6 | Borzoi (Calico) | Predicts RNA-seq coverage (gene activity) from DNA sequence | Code Apache 2.0; model files: no licence given | 2026-09-30 | Intermediate. Fix release v1.0.0; ask before paid work | https://github.com/calico/borzoi |
| 7 | scvi-tools | Deep-learning models for single-cell omics data: joining data sets, labelling cell types and more | BSD 3-Clause | 2026-12-09 | Fix release 1.5.3; Python 3.12 or newer | https://github.com/scverse/scvi-tools |
| 8 | Hail | Genomic data analysis at scale in Python, built for genome-wide association studies (GWAS) | MIT | 2026-12-12 | Fix release 0.2.140; Python 3.12 or newer; hl.citation() prints the citation for your version | https://github.com/hail-is/hail |
| 9 | PLINK 2 | The classic whole-genome association analysis toolset, for VCF files and dosage data | GPL 3.0 (libraries LGPL 3.0) | 2026-12-11 | Fix release v2.0.0-b.1.6 | https://github.com/chrchang/plink-ng |
| 10 | regenie (Regeneron Genetics Center) | Whole-genome regression for large genome-wide association studies; fast and memory efficient | MIT | 2026-10-02 | Fix release v4.1.3 | https://github.com/rgcgithub/regenie |

## The mistake to avoid
Don't run a variant caller with a model trained for a different machine. Match the model to your data (DeepVariant's quick start lists WGS, WES, PACBIO, ONT_R104 and HYBRID_PACBIO_ILLUMINA; Clair3 has one model per platform), then compare the calls with a truth set, as DeepVariant's quick start does with hap.py, before you trust them on your own data.

## Also worth knowing
- Two more live projects that did not fit the ten: scGPT (MIT code), a foundation model for single-cell data, whose README gives no separate licence for its checkpoints; and DNABERT-2 (Apache 2.0 code), a DNA foundation model, whose model card names no licence.
- Hail's README: "If you use Hail for published work, please cite the software." Run hl.citation() in the version you used.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page or PyPI, licences from its LICENSE, COPYING or README, 2026-12-13.
```
