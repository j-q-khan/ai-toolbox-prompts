# Full code: AI for Biology: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, LICENSE files, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-biology-ai-tools.md
```
# Top 10 free, open-source AI tools for biology (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-biology-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. An automatic outline can merge two cells, split one or miss one, so compare a few images by eye and fix the misses before you count or measure. Unpublished data, and anything from patients or under an ethics agreement, goes only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release. ilastik's newest GitHub release is a beta: take the latest non-beta version from its download page.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment.
- Use invented images or the public example data in a project's own docs. No unpublished data until your institution approves the tool.
- Several of these download trained models on first use (Cellpose, StarDist, micro-sam, DeepLabCut). Read what a command downloads before you run it.
- Biomni runs the code it writes with full system access (its own security warning): keep it in an isolated test setup, with no private files, data or keys in reach.

## Licences in plain words
- BSD 3-Clause, MIT or Apache 2.0 (seven of the ten): you can use and change the code freely; keep the licence notice.
- QuPath (GPL 3.0) and ilastik (GPL 2.0 or later; its lazyflow part is LGPL): you can use and change them, but changes you share must stay open under the same licence.
- DeepLabCut (LGPL 3.0): you can use and change it, but changes you share to DeepLabCut itself stay open. Your own code that only uses it is not covered by that rule.

## Model weights and terms
- Cellpose: the code is BSD 3-Clause, but its README says "All Cellpose models are trained on data that is licensed under CC-BY-NC", and the annotated dataset is CC-BY-NC too. Fine for academic research; check before commercial use.
- DeepLabCut: "SuperAnimal models are provided for research use only (non-commercial use)." Models you train yourself on your own videos are yours.
- QuPath: its README says it is "an academic project intended for research use only".
- Biomni: Apache 2.0 itself, but "certain integrated tools, databases, or software may carry more restrictive commercial licenses". Review each part before commercial use.
- micro-sam: built on Meta's Segment Anything 2 (SAM2). StarDist's ready-trained 2D models come with the package. Check any model you download from elsewhere for its own licence.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | Cellpose (Cellpose-SAM) | Outlines cells and nuclei in microscope images; an app you drag images into, or Python | BSD 3-Clause (trained models from CC-BY-NC data) | 2026-06-14 | Fix release v4.2.1.1; the README recommends Python 3.12; downloads model weights on first run | https://github.com/MouseLand/cellpose |
| 2 | StarDist | Finds nuclei as star-convex shapes in 2D and 3D images; plugins for Fiji, napari, QuPath, Icy and KNIME | BSD 3-Clause | 2026-02-14 | Fix release 0.9.2; slower updates (last push February 2026); try a ready-trained 2D model on public images | https://github.com/stardist/stardist |
| 3 | micro-sam (Segment Anything for Microscopy) | Outlines, tracks and sorts objects in microscopy images with a few clicks, or automatically; a napari plugin | MIT | 2026-12-02 | Fix release v2.0.2 | https://github.com/computational-cell-analytics/micro-sam |
| 4 | ilastik | Paint a few labels and it learns to segment, classify, track and count cells; no machine learning skills needed | GPL 2.0 or later (lazyflow LGPL) | 2026-12-10 | Use the latest non-beta download (the 1.4 line on 2026-12-13), not the 1.5.0b3 beta; start with pixel classification | https://github.com/ilastik/ilastik |
| 5 | napari | A fast, interactive viewer for big multi-dimensional images in Python; StarDist and micro-sam run inside it | BSD 3-Clause | 2026-12-12 | Fix release v0.10.0; Python 3.11 or newer | https://github.com/napari/napari |
| 6 | CellProfiler (Broad Institute) | Measures what cells look like across thousands of images, without coding | BSD 3-Clause | 2026-12-09 | Fix release v4.2.9; try it on public or invented images first | https://github.com/CellProfiler/CellProfiler |
| 7 | QuPath | Annotates, views and analyses whole-slide and microscopy images | GPL 3.0 | 2026-12-09 | Fix release v0.7.1; an academic project for research use only | https://github.com/qupath/qupath |
| 8 | DeepLabCut | Tracks an animal's body parts in video without markers | LGPL 3.0 | 2026-11-18 | Intermediate. Fix release v3.0.3; Python 3.10 or newer; SuperAnimal models are non-commercial research use only | https://github.com/DeepLabCut/DeepLabCut |
| 9 | Biomni (Stanford) | An AI agent that plans and runs biomedical research tasks by itself | Apache 2.0 (integrated tools carry their own licences) | 2026-11-16 | Intermediate. Fix release v0.0.8; its setup is large; runs its code with full system access, so isolated test setup only, no keys or private data | https://github.com/snap-stanford/Biomni |
| 10 | BioChatter | A community Python library connecting biomedical apps to large language models | Apache 2.0 | 2026-02-25 | Intermediate. Fix release v0.14.2; slower updates (last push February 2026); invented questions only | https://github.com/biocypher/biochatter |

## The mistake to avoid
Don't count or measure cells from an automatic outline you haven't looked at. Compare a few images by eye, fix merged, split and missed cells, and say in your paper how you checked.

## Also worth knowing
- Two more live, well-kept projects that did not fit the ten: Fiji (GPL 3.0), a "batteries-included" distribution of ImageJ, the standard lab image app; and bioimageio.core (MIT), which runs shared models from the BioImage Model Zoo (each model carries its own licence).

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its LICENSE or README, 2026-12-13.
```
