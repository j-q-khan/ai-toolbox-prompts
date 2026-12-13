# Full code: AI for Climate: Top 10 Open-Source AI Tools for Climate Science

The one file for this video, written from the projects' own READMEs, licence files, release pages, commit feeds and weights licences (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-climate-science-ai-tools.md
```
# Top 10 free, open-source AI tools for climate science (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-climate-science-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A machine-learning forecast is a model's output, not an official forecast or warning: check it against observations and an accepted physics-based model before it counts as a finding, and say in any write-up which model, which weights and which version produced it. Unpublished data, results under an embargo and anything under a data agreement go only into tools your institution allows.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page or PyPI), never "latest" or a pre-release. Earth2Studio 1.0.0 has breaking changes from older releases, so follow the docs for that version only.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment.
- Use the project's own examples, public data or invented data. No unpublished data until your institution approves the tool.
- Free Colab notebooks (the ACE workshop notebooks) run on Google's machines, not yours: public or invented data only.
- Many of these download model weights or data on first use. Check the size and the licence before you start.

## Licences in plain words
- Apache 2.0 (ACE, NeuralGCM code, WeatherNext 2 code, Earth2Studio, Anemoi, WeatherBench-X, xarray, earthkit-data, xclim) and MIT (Aurora): you can use and change the code freely; keep the licence notice.
- Model weights are not always covered by the code licence. Where a project states it, the terms are below.

## Model weights and their terms
- ACE: the checkpoints on Hugging Face (for example allenai/ACE2-ERA5) are Apache 2.0.
- NeuralGCM: "Trained model weights: Creative Commons Attribution-ShareAlike 4.0 International" (README). Share-alike: anything you share that is built on the weights must use the same licence.
- Aurora: the weights on Hugging Face (microsoft/aurora) are MIT, like the code. The README also says: "This code has not been developed nor tested for non-academic purposes and hence should only be used as such completely at your own risk", and asks anyone interested in commercial applications to contact Microsoft by the email address given there.
- WeatherNext 2: the code is Apache 2.0; "All other materials are licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0)" (README), and the weights bucket's own LICENSE file is CC BY 4.0: free to use with credit. The README calls the models "part of an experimental research project".
- Earth2Studio: each model and data source it fetches "are governed solely by separate terms, conditions and licenses" (README). Check the terms of every model you load.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | ACE | Ai2 Climate Emulator, from the Allen Institute for AI: a fast machine-learning model of the global atmosphere in a changing climate, from hours to centuries; workshop notebooks for free Colab GPUs at https://ai2cm.github.io/ace/ | Apache 2.0 (code and checkpoints) | 2026-12-09 | Fix release v2026.10.0 (PyPI package fme); Colab notebooks with public data only | https://github.com/ai2cm/ace |
| 2 | NeuralGCM | From Google: hybrid physics and machine-learning atmospheric models for weather and climate simulation | Code Apache 2.0; weights CC BY-SA 4.0 | 2026-12-03 | Intermediate. Fix release v1.2.2; shared work built on the weights stays share-alike | https://github.com/neuralgcm/neuralgcm |
| 3 | Aurora | From Microsoft: a foundation model for weather, air pollution and ocean wave forecasting | MIT (code and weights) | 2026-11-04 | Fix release v2.0.1 (PyPI microsoft-aurora); its README runs the small pretrained model on random data first; a research model, not a weather service | https://github.com/microsoft/aurora |
| 4 | WeatherNext 2 | From Google DeepMind and Google Research: global medium-range weather and cyclone forecasting; also holds the older GraphCast and GenCast | Code Apache 2.0; weights CC BY 4.0 | 2026-09-04 | Intermediate. Fix release v0.3.0; weights download from Google's storage bucket; experimental, never a replacement for official warnings | https://github.com/google-deepmind/weathernext |
| 5 | Earth2Studio | From NVIDIA: many weather and climate AI models, data sources and downscaling in one Python package | Apache 2.0 (each model under its own terms) | 2026-12-11 | Intermediate. Fix release 1.0.0 (breaking changes from 0.x); check each model's terms | https://github.com/NVIDIA/earth2studio |
| 6 | Anemoi | From ECMWF: training data-driven weather forecast models (anemoi-training, anemoi-models, anemoi-graphs) | Apache 2.0 | 2026-12-11 | Intermediate. Fix anemoi-models 0.21.1 and anemoi-training 0.18.1; marked Incubating (early-stage) | https://github.com/ecmwf/anemoi-core |
| 7 | WeatherBench-X | From Google Research: scores forecasts against ground truth, including weather station and satellite data | Apache 2.0 | 2026-12-11 | Intermediate. Fix tag v2025.02.1 (not on PyPI) | https://github.com/google-research/weatherbenchX |
| 8 | xarray | Labelled multi-dimensional arrays in Python, built for netCDF files | Apache 2.0 | 2026-12-13 | Fix release v2026.12.0 | https://github.com/pydata/xarray |
| 9 | earthkit-data | From ECMWF: loads weather and climate data in many formats and hands it to xarray or pandas | Apache 2.0 | 2026-12-11 | Fix release 1.4.0 | https://github.com/ecmwf/earthkit-data |
| 10 | xclim | From Ouranos: climate indicators (frost days, heat waves and many more), statistical downscaling and bias adjustment | Apache 2.0 | 2026-12-08 | Fix release v1.0.1; check each indicator's units and threshold | https://github.com/Ouranosinc/xclim |

## The mistake to avoid
Don't treat a machine-learning forecast as an official one. Aurora's README says it "is a research forecasting model and should not be treated as an operational weather service", and WeatherNext's says the models "in no way replaces official alerts, warnings or notices published by such agencies" (government weather agencies). Score any forecast against observations (WeatherBench-X is built for that) and an accepted physics-based model before it counts as a finding.

## Also worth knowing
- Aurora's README runs the small pretrained model on random data, a quick test of a setup before any real data goes in.
- Two more live projects that did not make the ten: MetPy (BSD 3-Clause), "a collection of tools in Python for reading, visualizing and performing calculations with weather data", and cdsapi (Apache 2.0), which downloads ERA5 and other Copernicus climate data and needs a free Copernicus account.
- Old addresses that now redirect: google-deepmind/graphcast to google-deepmind/weathernext, and google-research/neuralgcm to neuralgcm/neuralgcm.

No statistics (stars, forks, downloads) and no benchmark or accuracy numbers on purpose. Last pushes from each repo's commit feed, releases from its releases page or PyPI, licences from its licence file or README, weights licences from Hugging Face and the WeatherNext bucket, 2026-12-13.
```
