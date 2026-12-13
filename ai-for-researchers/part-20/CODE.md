# Full code: AI for Neuroscience: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, licence files, docs, release pages, PyPI and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-neuroscience-ai-tools.md
```
# Top 10 free, open-source AI tools for neuroscience (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-neuroscience-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. Automatic output is a first pass, not a finding: check the quality metrics a tool gives you, look at a sample of sorted units or detected cells by hand, and say in any write-up which tool, which version and which settings produced it. Unpublished data, patient or participants' data and anything under an ethics or data agreement go only into tools your institution allows.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page or PyPI), never "latest" or a pre-release such as a release candidate.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment.
- Use the project's own sample data, public data or invented data. MNE-Python's docs give a free sample dataset, and SpikeInterface can make simulated recordings. No unpublished, patient or participant data until your institution approves the tool.

## Licences in plain words
- BSD 3-Clause (MNE-Python, Nilearn), Apache 2.0 (fMRIPrep, CEBRA from version 0.4.0), MIT (SpikeInterface), the Clear BSD licence (SLEAP) and a BSD-style licence (PyNWB): you can use and change the code freely; keep the licence notice.
- GPL-3.0 (Kilosort, Suite2p) and GPL-2.0 (Caiman): you can use and change the code freely, but if you share a changed version, it must stay open under the same licence.
- CEBRA: its LICENSE says versions before 0.1.0 had no licence, 0.1.0 to 0.3.1 were non-commercial only, and 0.4.0 onwards is Apache 2.0. It also says EPFL "has filed a patent" on the method, and non-academic users should contact EPFL's technology transfer office if the licence does not cover their use.
- None of the ten ships trained AI model weights under separate terms: SLEAP and CEBRA train on your own labelled or recorded data.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | MNE-Python | Explores and analyses human neurophysiological data such as MEG and EEG, with machine learning and statistics modules | BSD 3-Clause | 2026-12-10 | Fix release v1.13.2; start with the free sample dataset from its docs | https://github.com/mne-tools/mne-python |
| 2 | fMRIPrep | Preprocesses task-based and resting-state fMRI data before analysis | Apache 2.0 | 2026-12-11 | Fix release 25.2.8 (LTS), not the 26.0.0 release candidate; its docs recommend the container route | https://github.com/nipreps/fmriprep |
| 3 | Nilearn | Statistical and machine-learning analyses of brain volumes and surfaces | BSD 3-Clause | 2026-12-11 | Fix release 0.14.1, not the 0.15.0 release candidate | https://github.com/nilearn/nilearn |
| 4 | Kilosort | Fast spike sorting with drift correction | GPL-3.0 | 2026-09-25 | Intermediate. Fix PyPI version 4.1.7 (GitHub's marked latest release is the older v4.1.3); needs a graphics card with at least 8 GB of memory | https://github.com/MouseLand/Kilosort |
| 5 | SpikeInterface | Runs many spike sorters from one Python package, compares their outputs and computes quality metrics | MIT | 2026-12-11 | Intermediate. Fix PyPI version 0.106.0; can make simulated recordings to practise on | https://github.com/SpikeInterface/spikeinterface |
| 6 | Suite2p | Finds cells in two-photon calcium imaging and extracts their signals, with a GUI to look through them | GPL-3.0 | 2026-06-02 | Intermediate. Fix release v1.1.0 | https://github.com/MouseLand/suite2p |
| 7 | Caiman | Calcium and voltage imaging analysis: motion correction, source extraction, spike deconvolution, neurons matched across sessions | GPL-2.0 | 2026-07-28 | Intermediate. Fix release v1.13.2; install from conda-forge as its README shows, since the PyPI package named caiman is a different project | https://github.com/flatironinstitute/CaImAn |
| 8 | SLEAP | Deep-learning pose tracking for one or many animals in video, with an app for labelling frames | Clear BSD | 2026-11-10 | Fix release v1.6.6; needs Python 3.11 to 3.13 | https://github.com/talmolab/sleap |
| 9 | CEBRA | Joint analysis of behaviour and neural data | Apache 2.0 from version 0.4.0 | 2026-12-07 | Intermediate. Fix release v0.7.0; patent note in its licence: for non-academic use the licence doesn't cover, contact EPFL | https://github.com/AdaptiveMotorControlLab/CEBRA |
| 10 | PyNWB | Works with Neurodata Without Borders (NWB) files, a shared standard for neurophysiology and behaviour data | BSD-style | 2026-12-11 | Fix release 4.2.0 | https://github.com/NeurodataWithoutBorders/pynwb |

## The mistake to avoid
Don't take automatic output as final. Spike sorters and cell finders give you their best guess: check the quality metrics, look through a sample of units or cells by hand, and never report a sorted unit or a detected cell you haven't checked.

## Also worth knowing
- SpikeInterface's sorters docs say it builds and maintains ready-made containers for several popular spike sorters, so you can run one in Docker without installing it yourself.
- Two more live projects that did not make the ten: cellfinder (BSD 3-Clause) from BrainGlobe, "automated 3D cell detection in very large 3D images", and NeuroConv (BSD 3-Clause), which converts lab data formats to the NWB standard.

No statistics (stars, forks, downloads) and no benchmark or accuracy numbers on purpose. Last pushes from each repo's commit feed, releases from its releases page or PyPI, licences from its licence file, 2026-12-13.
```
