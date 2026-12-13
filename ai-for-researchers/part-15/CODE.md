# Full code: AI for Astronomy: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, licence files, release pages, commit feeds and Hugging Face model pages (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-astronomy-ai-tools.md
```
# Top 10 free, open-source AI tools for astronomy (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-astronomy-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. Take every position, brightness or redshift from the archive or catalogue itself, never from a chatbot's answer, and cite where it came from. A model's prediction is something to check, not a finding. Unpublished data, and anything under a data agreement, goes only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment.
- Use the project's own examples, public archive data or invented data. No unpublished data until your institution approves the tool.
- The Panoptes client needs a Zooniverse account, and what you upload goes to Zooniverse's volunteers: only images you are allowed to share.

## Licences in plain words
- BSD 3-Clause (Astropy, astroquery, Gammapy, Photutils, Jdaviz), MIT (Lightkurve, astroNN, the Multimodal Universe's code) and Apache 2.0 (the Panoptes client): you can use and change the code freely; keep the licence notice.
- AGPL-3.0 (AstroPT's code): you can use and change it, but if you share a changed version, or run it for others over a network, your changes must be shared under the same licence.

## Model weights and data terms
- AstroPT: the v2.0 weights its README loads from Hugging Face are CC BY-SA 4.0 (credit the makers, and share changed versions under the same terms); the older v1 weights are MIT. Its README says active development of the newer multimodal models has moved to a sister repository, AstroPTv3.
- The Multimodal Universe: the data is CC BY 4.0 (free to reuse with credit), but its README says that when you use specific subsets their own licence and conditions must be respected, and asks you to cite each dataset you use; its scripts/info.py --cite prints those citations. The full data is hosted at the Flatiron Institute; small previews are on Hugging Face.
- astroNN, Lightkurve and the others ship no trained-model terms of their own; the archive data they fetch comes with each mission's or archive's own credit rules.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | Astropy (the Astropy Project) | A core package for astronomy in Python that many other tools build on | BSD 3-Clause | 2026-12-09 | Fix release v8.0.3 | https://github.com/astropy/astropy |
| 2 | astroquery | Pulls data from online astronomical archives and services, one sub-package per service | BSD 3-Clause | 2026-12-08 | Fix release v0.4.12; Python 3.10 or later | https://github.com/astropy/astroquery |
| 3 | Lightkurve | Turns Kepler and TESS pixel data into a star's brightness over time (a light curve); built for students and newcomers | MIT | 2026-10-20 | Fix release v2.6.0; Python 3.9 or newer | https://github.com/lightkurve/lightkurve |
| 4 | Gammapy | A Python package for gamma-ray astronomy, built on Astropy | BSD 3-Clause | 2026-12-13 | Fix release v2.0.2 | https://github.com/gammapy/gammapy |
| 5 | Photutils | Finds stars and galaxies in an image and measures their brightness: background estimation, source detection, aperture and PSF photometry | BSD 3-Clause | 2026-12-12 | Fix release 3.1.1 | https://github.com/astropy/photutils |
| 6 | Jdaviz (Space Telescope Science Institute) | Looks at images, spectra and data cubes in a Jupyter notebook, a desktop app or a web page | BSD 3-Clause | 2026-12-11 | Fix release v5.1.1 | https://github.com/spacetelescope/jdaviz |
| 7 | Panoptes Python client (Zooniverse) | Python kit for Zooniverse: upload images for volunteers to classify and download the results | Apache 2.0 | 2026-10-16 | Fix release v1.7.1; needs a Zooniverse account | https://github.com/zooniverse/panoptes-python-client |
| 8 | astroNN | Neural networks for astronomy, mainly star spectra, with uncertainty estimates | MIT | 2026-07-21 | Intermediate. Fix release v1.1.0 | https://github.com/henrysky/astroNN |
| 9 | AstroPT | Trains large observation (foundation) models on astronomical data | AGPL-3.0 (v2.0 weights CC BY-SA 4.0) | 2026-09-28 | Intermediate. Fix release v2.0.9; check the weights' terms before paid work | https://github.com/smith42/astroPT |
| 10 | The Multimodal Universe | Images, spectra and light curves from many surveys, gathered for training machine-learning models | Code MIT; data CC BY 4.0, some subsets their own terms | 2026-12-11 | Intermediate. Fix release v1.5; start with the small previews on Hugging Face | https://github.com/MultimodalUniverse/MultimodalUniverse |

## The mistake to avoid
Don't paste a star's position, brightness or distance from a chatbot's answer into your work. Pull it from the archive or catalogue (astroquery does this in a few lines of Python), and cite the catalogue it came from.

## Also worth knowing
- The Multimodal Universe asks you to cite each survey you used; its scripts/info.py --cite prints the citations and acknowledgements for you.
- Two more live projects that did not make the ten: emcee (MIT), "The Python ensemble sampling toolkit for affine-invariant MCMC", for fitting models, and SunPy (BSD 2-Clause), Python for solar physics data.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its licence file or README and from Hugging Face, 2026-12-13.
```
