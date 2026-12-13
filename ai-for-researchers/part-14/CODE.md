# Full code: AI for Earth Science and Geology: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, LICENSE files, release pages, commit feeds, docs and Hugging Face model pages (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-earth-science-geology-ai-tools.md
```
# Top 10 free, open-source AI tools for earth science and geology (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-earth-science-geology-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A segmented image, a land-cover map, an automatic earthquake pick or a 3D model is something to check, not a finding: keep each model to the region, sensor and time it was trained on, and compare a few of its results with your own picks or maps before you rely on it. Unpublished data, and anything under a data agreement, goes only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release. GemPy's newest GitHub release is an alpha: use the stable 2026.0.3.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment. geemap documents a Docker install.
- Use the project's own example files, public data or invented data. ObsPy ships its own example seismogram; SeisBench and TorchGeo download public benchmark datasets.
- ObsPy: use 1.5.2 or later. Its security notice says older versions could run harmful code hidden in a waveform file opened with automatic format detection, so open only waveform files from sources you trust.
- Google Earth Engine (for geemap) needs an approved account. Google's page says it stays free of charge for academic research and teaching; check its terms for anything else.

## Licences in plain words
- MIT (TorchGeo, SamGeo, GeoAI, geemap), Apache 2.0 (TerraTorch, Clay) and BSD 3-Clause (PyGMT): you can use and change the code freely; keep the licence notice.
- GPL 3.0 (SeisBench) and EUPL 1.2 (GemPy): free to use and change, but if you share a changed version, you must share its code under the same terms.
- LGPL 3.0 (ObsPy): free to use, and your own scripts that use it can stay under any licence; if you share a changed ObsPy itself, those changes stay open.

## Model weights and terms
- TerraTorch hosts no models. Its README: "It is the sole responsibility of the user to verify that the license of any model they download, fine-tune, or deploy allows their intended use." Prithvi-EO-2.0 (NASA and IBM) is Apache 2.0 on Hugging Face.
- Clay: its README says the Apache licence "applies to the source code as well as the trained model weights".
- SamGeo: the code is MIT; it can use several Segment Anything models from Meta. The newest, SAM 3, needs a Hugging Face sign-in and an approved access request, under Meta's SAM License. Check the licence of the model you pick before paid work.
- SeisBench: pretrained weights download on first use, and each set is named for the data it was trained on (for example "geofon"). Pick the one closest to your region and instruments.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | TorchGeo | Python (PyTorch) library of datasets, samplers, transforms and pretrained models for geospatial and satellite data | MIT | 2026-12-11 | Fix release v0.10.1 | https://github.com/torchgeo/torchgeo |
| 2 | TerraTorch | Fine-tuning framework for geospatial foundation models such as Prithvi (NASA and IBM) and TerraMind | Apache 2.0 | 2026-12-10 | Fix release v1.2.16; check each model's licence yourself | https://github.com/torchgeo/terratorch |
| 3 | Clay | An open AI foundation model and interface for Earth | Apache 2.0, code and weights | 2026-03-27 | Fix release v1.0.1; tested on Linux with an NVIDIA graphics card | https://github.com/Clay-foundation/model |
| 4 | SamGeo (segment-geospatial) | Outlines features in satellite and aerial images with Meta's Segment Anything Model, including from text prompts | MIT (SAM 3 weights: Meta's SAM License, gated) | 2026-12-09 | Fix release v1.6.0 | https://github.com/opengeos/segment-geospatial |
| 5 | GeoAI | Trains and runs models to classify, detect and outline things like buildings and water in imagery; has its own MCP server for AI assistants such as Claude | MIT | 2026-12-13 | Fix release v0.44.2 | https://github.com/opengeos/geoai |
| 6 | geemap (community, not Google's own) | Interactive analysis and maps of Google Earth Engine's satellite catalogue in a Python notebook | MIT (Earth Engine: Google's terms) | 2026-12-10 | Fix release v0.39.1; needs an approved Earth Engine account | https://github.com/gee-community/geemap |
| 7 | ObsPy | Python framework for processing seismological data: file formats, data-centre clients, filtering | LGPL 3.0 | 2026-11-17 | Intermediate. Use 1.5.2 or later (critical vulnerability in older versions) | https://github.com/obspy/obspy |
| 8 | SeisBench | Machine learning for seismology: benchmark datasets and pretrained models for phase picking and earthquake detection | GPL 3.0 | 2026-11-17 | Intermediate. Fix release v0.13.0 | https://github.com/seisbench/seisbench |
| 9 | GemPy | Implicit 3D geological models of folds, fault networks and unconformities | EUPL 1.2 | 2026-11-26 | Intermediate. Use the stable 2026.0.3, not the 2026.2.0 alphas | https://github.com/gempy-project/gempy |
| 10 | PyGMT | Python interface for the Generic Mapping Tools: publication-quality maps and figures | BSD 3-Clause | 2026-12-13 | Fix release v0.19.0; can be tried online with nothing installed | https://github.com/GenericMappingTools/pygmt |

## The mistake to avoid
Don't run a model trained on one region, sensor or time on another and trust what comes out. SeisBench names each set of pretrained weights for the data it was trained on, and a land-cover or building model trained on one satellite and one part of the world can miss on another. Pick the closest match, and check a few results against your own picks or maps before you rely on it.

## Also worth knowing
- PyGMT can be tried online in your browser with Binder or Google Colab, with nothing installed: https://github.com/GenericMappingTools/try-gmt
- Two more live projects that did not make the ten: PhaseNet (MIT), a deep-learning earthquake phase picker that SeisBench already offers; and LoopStructural (MIT), another Python library for 3D geological modelling of faults and folds.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its LICENSE file or README and from Hugging Face, 2026-12-13.
```
