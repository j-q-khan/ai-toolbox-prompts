# Full code: AI for Physics: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, LICENSE files, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-physics-ai-tools.md
```
# Top 10 free, open-source AI tools for physics (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-physics-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A trained model can be wrong on cases unlike its training data, so check some of its answers against your own solver, a known case or a conservation law. Unpublished results go only into tools your institution has approved.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page), never "latest" or a pre-release.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment.
- Use invented data or the public example data in a project's own docs. No unpublished results until your institution approves the tool.
- Several of these download extra things on first use (PySR downloads Julia; PhysicsNeMo examples can download datasets and trained models; The Well downloads datasets). Read what a command downloads before you run it.

## Licences in plain words
- Apache 2.0, MIT or BSD 3-Clause (nine of the ten): you can use and change the code freely; keep the licence notice.
- DeepXDE (LGPL 2.1): you can use and change it, but changes you share to DeepXDE itself stay open. Your own code that only uses DeepXDE is not covered by that rule.
- Warp: the code is Apache 2.0, but its ready-built packages include NVIDIA CUDA parts under the NVIDIA Software License Agreement and CUDA Supplement.

## Model weights and data
- PhysicsNeMo: its ready-trained models and datasets come through NVIDIA's NGC catalog, and its README says anything it downloads is under its own terms. Check them before paid work.
- The Well: the code is BSD 3-Clause; each dataset carries its own licence on Hugging Face (active_matter, the one checked, is CC BY 4.0). Datasets run from 6.9 GB to 5.1 TB each, 15 TB in all: stream one, or download one with --dataset and --split, never the whole collection by accident.
- None of the other eight ships trained weights under restricted terms (repos list and READMEs, checked 2026-12-13).

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | PySR | Symbolic regression: searches for an equation you can check that fits your data; works best with a few variables | Apache 2.0 | 2026-11-23 | Fix release v2.7.3; Python 3.10 or newer; downloads Julia on first import; start with the Simple search example on made-up data | https://github.com/astroautomata/PySR |
| 2 | DeepXDE | Physics-informed neural networks: a network trained to obey your differential equations as well as fit data | LGPL 2.1 | 2026-11-16 | Fix release v1.15.1; start with the demos in its docs (forward and inverse problems) | https://github.com/lululxvi/deepxde |
| 3 | NeuralOperator | Neural operators, including Fourier Neural Operators: learns a solver that answers new starting conditions | MIT | 2026-10-17 | Fix release 2.0.0; start with the examples in its documentation | https://github.com/neuraloperator/neuraloperator |
| 4 | PhysicsNeMo (NVIDIA) | A framework for building and training physics AI models at scale, with worked examples from airflow to weather | Apache 2.0 | 2026-12-11 | Fix release v2.3.0; ready-trained models have their own terms; the older physicsnemo-sym repo is archived, use this one | https://github.com/NVIDIA/physicsnemo |
| 5 | PhiFlow (ΦFlow, TUM) | Differentiable fluid simulation you can train a model through, on NumPy, PyTorch, JAX or TensorFlow | MIT | 2026-12-04 | Intermediate. Fix release 3.4.0 | https://github.com/tum-pbs/PhiFlow |
| 6 | JAX MD | Differentiable molecular dynamics in JAX | Apache 2.0 | 2026-10-26 | Intermediate. Fix release jax-md-v0.2.29; its README says it is under development, with "sharp edges" and possible breaking changes | https://github.com/jax-md/jax-md |
| 7 | Warp (NVIDIA) | Turns Python functions into fast code for a graphics card or a plain processor, for simulation and machine learning | Apache 2.0 (bundled CUDA parts under NVIDIA's licence) | 2026-12-11 | Intermediate. Fix release v1.20.1; Python 3.11 or newer; Mac packages run on the processor only | https://github.com/NVIDIA/warp |
| 8 | The Well (Polymathic AI) | A large collection of physics simulation datasets for machine learning, from fluids to supernova explosions | BSD 3-Clause (code); each dataset has its own licence | 2026-10-19 | Intermediate. Fix release v1.2.0; stream one dataset from Hugging Face rather than downloading the collection | https://github.com/PolymathicAI/the_well |
| 9 | Uproot (Scikit-HEP) | Opens and writes ROOT files in plain Python and NumPy, ready to stream into machine learning libraries; no C++ ROOT needed | BSD 3-Clause | 2026-12-10 | Intermediate. Fix release v5.7.9; start with the tutorials in its documentation, on public files | https://github.com/scikit-hep/uproot5 |
| 10 | pyhf (Scikit-HEP) | HistFactory-style statistical fits and limit setting in pure Python | Apache 2.0 | 2026-12-11 | Intermediate. Fix release v0.8.0; start with the pyhf tutorial and the small example model its README loads | https://github.com/scikit-hep/pyhf |

## The mistake to avoid
Don't trust a trained model, a learned solver or a found equation on cases unlike the data it learned from. Check some of its answers against your real solver, a case you know the answer to, or a conservation law, and say in your paper how you checked.

## Also worth knowing
- Two more live, well-kept projects that did not fit the ten: Qiskit (Apache 2.0), for working with quantum computers at the level of circuits and operators, and NetKet (Apache 2.0), for many-body quantum systems with neural networks.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page, licences from its LICENSE or README, 2026-12-13.
```
