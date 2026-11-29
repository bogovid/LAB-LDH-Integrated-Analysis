# JSCS lactate dehydrogenase-related proteins: integrated archive evidence

Public research data release, authorized on 29 November 2026. It contains the evidence needed to replay the archived numerical checks for the study of annotation, sequence ranking and structural conservation in fermentation-associated lactate dehydrogenase-related proteins.

- `data/evidence/` includes 28 of 54 indexed evidence files, including all 11 replay dependencies.
- `SUPPLEMENTARY_SCOPE.tsv` lists all S1–S7 evidence by availability and identifies the 12 included reader companions. The complete reader compilation is outside this candidate.
- `artwork/` includes the M7.4B line artwork for Figures 1, 2, 3 and 6 and standalone experimental Figure 5B. The structural prediction scenes and graphical abstract are outside this candidate.
- `figure_source_data/` and `plotting_inputs/` contain frozen values and baseline editable graphics. These do not recreate the exact revised artwork.

Run `python3 -I -B scripts/replay_archived_results.py` with Python 3.10 or later. Use normal assertion mode. The script verifies the package seal and checks already-computed outputs. It does not rerun annotation, alignments, prediction, geometry, or artwork generation.

See [reproducibility scope](REPRODUCIBILITY_STATUS.md), [licenses](LICENSE_SCOPE.md), [source notices](THIRD_PARTY_NOTICES.md), and [citation metadata](CITATION.cff). The original validated release v1.0.0 is archived at [Zenodo](https://doi.org/10.5281/zenodo.24651188). This GitHub revision updates publication metadata only.
