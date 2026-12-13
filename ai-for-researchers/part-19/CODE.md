# Full code: AI for Bioinformatics: Top 10 Open-Source AI Tools for Researchers

The one file for this video, written from the projects' own READMEs, licence files, release pages and commit feeds (checked 2026-12-13). It was written from the docs, not run for this video.

### 1. top-10-bioinformatics-ai-tools.md
```
# Top 10 free, open-source AI tools for bioinformatics (checked 2026-12-13)

To keep a copy: paste this into Notepad and save it as top-10-bioinformatics-ai-tools.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Check every result and every citation yourself: what an AI tool gives you is a starting point. A database answer from an assistant is something to check against the source record, not a finding. Unpublished data, participants' data and anything under a data agreement go only into tools your institution allows.

## Data terms
- BioMCP's README: the sources it reaches have their own terms, which "govern how you use the data they return: some restrict commercial or clinical use". Check each source's terms before relying on the data.
- Galaxy's public servers are free for everyone, but what you upload sits on a public server. Use public or invented test files there.

## How to try any of them safely
- Pick one fixed release (a version number from the project's own releases page or PyPI), never "latest" or a pre-release. For nf-core pipelines, name the release on every run with the -r option, as nf-core's docs show.
- Run it in Docker (software that runs an app in its own sealed box) or in a test folder with its own Python environment.
- Use the project's own test data, public data or invented data. nf-core pipelines have a built-in test profile: test your setup with it before your own data goes in.

## Licences in plain words
- MIT (Galaxy, Galaxy MCP server, BioMCP, nf-core, Snakemake), Apache 2.0 (Nextflow, BioCypher), BSD 3-clause (Scanpy), BSD 2-clause (gget) and the Biopython License (Biopython): you can use and change the code freely; keep the licence notice.
- None of the ten ships trained AI model weights of its own.

## The ten
| # | Name | What it does | Licence | Last push (checked 2026-12-13) | Safe-try note | Link |
|---|---|---|---|---|---|---|
| 1 | Galaxy (Galaxy Project; public servers hold what you upload) | Point-and-click bioinformatics platform in your browser; free public servers need no install | MIT | 2026-12-12 | Public or invented test files only on a public server; self-hosted: fix release v26.1.2 | https://github.com/galaxyproject/galaxy |
| 2 | Galaxy MCP server (Galaxy Project; needs a Galaxy URL and API key) | Lets an AI assistant such as Claude search and run Galaxy tools and manage workflows | MIT | 2026-12-11 | Fix release v1.12.0; use a test account and a throwaway key | https://github.com/galaxyproject/galaxy-mcp |
| 3 | BioMCP (GenomOncology, a company; each source's own data terms apply) | Lets an AI assistant search PubMed and other biomedical sources from one place; also a command-line tool | MIT | 2026-11-05 | Fix release v0.9.3; check each source's terms | https://github.com/genomoncology/biomcp |
| 4 | BioCypher | Builds your own biomedical knowledge graph, a map of how things connect | Apache 2.0 | 2026-12-02 | Fix release biocypher-v0.18.1 (PyPI 0.18.1) | https://github.com/biocypher/biocypher |
| 5 | Biopython (no GitHub release: use the PyPI version) | Python tools for computational molecular biology: open, change and write sequence files and more | Biopython License | 2026-12-12 | Fix PyPI version 1.88 | https://github.com/biopython/biopython |
| 6 | Scanpy (scverse; needs Python 3.13 or newer) | Single-cell analysis in Python: preprocessing, clustering, trajectories, differential expression | BSD 3-clause | 2026-12-11 | Fix release 1.13.0 | https://github.com/scverse/scanpy |
| 7 | gget (scverse) | Looks up genes and sequences in genomic databases in one line of code | BSD 2-clause | 2026-12-13 | Fix release v0.30.8 | https://github.com/scverse/gget |
| 8 | Nextflow (Seqera) | Runs pipelines the same way on a laptop, a cluster or the cloud | Apache 2.0 | 2026-12-11 | Intermediate. Fix release v26.10.8 | https://github.com/nextflow-io/nextflow |
| 9 | nf-core (community pipelines run on Nextflow) | Ready-made Nextflow pipelines and helper tools, e.g. nf-core/rnaseq, raw sequencing files to a gene expression table | MIT | 2026-11-11 | Intermediate. Tools 4.2.2; name the pipeline release with -r; run the test profile first | https://github.com/nf-core/tools |
| 10 | Snakemake | Pipelines in a readable, Python-based language, from a laptop to the cloud | MIT | 2026-12-09 | Intermediate. Fix release v9.27.2 | https://github.com/snakemake/snakemake |

## The mistake to avoid
Don't run any of these tools without noting the version you ran. Write down the release of every tool and pipeline, name the pipeline release on every run (nf-core: the -r option), keep the pipeline_info folder nf-core writes, and the same analysis can be repeated later.

## Also worth knowing
- nf-core/demo (release 1.2.0) is a small pipeline made for learning; it runs on its own small test data.
- samtools (MIT) and pysam (MIT) are the classic tools for sequencing alignment files, from the command line and from Python.
- nf-core/rnaseq does not compare samples statistically; its README points to other tools and pipelines for that step.

No statistics (stars, forks, downloads) on purpose. Last pushes from each repo's commit feed, releases from its releases page or PyPI, licences from its licence file or README, 2026-12-13.
```
