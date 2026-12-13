# Full code: AI for Ecology: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, licence files, model pages, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-ecology-ai-tools.md
```
# Top 10 free, open-source AI tools for ecology (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-ecology-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A ready-made model's boxes, species names or detections are something to check, not a finding: DeepForest's own README says "it is unlikely that your image will be perfectly predicted by a prebuilt model", so check a sample by hand (or by ear) before you trust the rest. Unpublished data, and anything under a permit or data agreement, go only into tools your institution allows.

## Care with locations and people
- BirdNET's acceptable use policy asks you to "Consider the potential ecological impact of publishing sensitive species locations" and to "Respect privacy and local recording regulations". Good advice for every tool here: think before you publish where a sensitive species turns up.
- MegaDetector's guide says camera-trap images of people "need to be handled separately from animals". Check your institution's rules on photos of people before you share any.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page or PyPI), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment.
- Use the project's own examples, public data or invented data. No unpublished data until your institution approves the tool.
- Model weights (the trained model itself) are downloaded separately by most of these tools and can carry their own licence: check it before paid work.

## Licences in plain words
- MIT (AddaxAI, MegaDetector, Zamba, DeepForest, pybioclip, pygbif, OpenSoundscape, BirdNET-Analyzer's code) and Apache 2.0 (SpeciesNet, Perch Hoplite): you can use and change the code freely; keep the licence notice.

## Model weights
- SpeciesNet: weights on Kaggle, Apache 2.0.
- BirdNET: the 3.0 models are Apache 2.0 and come with an acceptable use policy; BirdNET 2.4 and older models are CC BY-NC-SA 4.0, non-commercial and share-alike.
- DeepForest: the tree and bird models on Hugging Face are MIT.
- pybioclip: the BioCLIP and BioCLIP 2 models on Hugging Face are MIT.
- Perch Hoplite: the Perch bird vocalization model on Kaggle is Apache 2.0.
- AddaxAI: each model it downloads has its own licence; check each one in the app's model list.
- MegaDetector and Zamba: their READMEs don't state separate weights terms; check the model pages before paid work.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | AddaxAI | Point-and-click app that runs AI models (including MegaDetector) over camera-trap images, no coding | MIT | 2026-12-13 | Fix release v7.26.0; each model has its own licence | https://github.com/PetervanLunteren/AddaxAI |
| 2 | MegaDetector | Finds animals, people and vehicles in camera-trap images, not species; also clears out empty images | MIT | 2026-12-12 | Fix release v1000.0; handle photos of people apart | https://github.com/agentmorris/MegaDetector |
| 3 | SpeciesNet (Google) | Names the species in camera-trap images, after a detector finds the animal | Apache 2.0 (weights Apache 2.0 on Kaggle) | 2026-12-09 | No GitHub release: fix the PyPI version (5.0.6 on 2026-12-13) | https://github.com/google/cameratrapai |
| 4 | Zamba (DrivenData) | Detects and classifies animals in camera-trap images and videos | MIT | 2026-11-04 | Fix release v2.7.2 | https://github.com/drivendataorg/zamba |
| 5 | DeepForest (Weecology) | Finds trees, birds, nests and livestock in drone and aerial images; you can train it further | MIT | 2026-12-13 | Fix release v2.1.0; check a sample by hand on your site | https://github.com/weecology/DeepForest |
| 6 | pybioclip (Imageomics) | Names living things in photos with the BioCLIP models, from the command line or Python | MIT | 2026-08-14 | Fix release 2.1.6 | https://github.com/Imageomics/pybioclip |
| 7 | pygbif (GBIF) | Python client for GBIF's API: species names and occurrence data (sightings) | MIT | 2026-10-13 | Fix release v0.7.0 | https://github.com/gbif/pygbif |
| 8 | BirdNET-Analyzer | Names birds from their calls in long recordings | MIT code; models as above | 2026-12-13 | Fix release 3.0.0 (PyPI birdnet_analyzer); read the acceptable use policy | https://github.com/birdnet-team/BirdNET-Analyzer |
| 9 | OpenSoundscape (Kitzes Lab) | Python library to train and run models that spot calls in field recordings | MIT | 2026-12-12 | Fix release v0.13.5 | https://github.com/kitzeslab/opensoundscape |
| 10 | Perch Hoplite (Google Research) | Search huge audio collections from one example sound, then train a new model from your yes or no answers | Apache 2.0 | 2026-12-11 | Intermediate. Fix release v1.0.2 | https://github.com/google-research/perch-hoplite |

## The mistake to avoid
Don't trust a ready-made model on your own site without checking. Check a sample by hand (boxes and species names) or by ear (calls), compare it with the model's results, and only then decide how far to trust the rest.

## Also worth knowing
- MegaDetector is useful for clearing out empty camera-trap images first, so you spend your time on the ones with animals.
- R users who want GBIF data have rgbif (ropensci/rgbif, MIT).
- pyinaturalist (MIT) is an unofficial Python client for iNaturalist's community-science observations; each observation carries its own licence.
- Microsoft's PyTorch Wildlife was renamed SPARROW Playground; its old package stops at 1.3.1 (its README, checked 2026-12-13).

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page or PyPI, licences from its licence file, README or model page, 2026-12-13.
```
