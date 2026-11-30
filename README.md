# LDH-related proteins: archived research data

Version: 1.1.0

Previous published version:
https://doi.org/10.5281/zenodo.24651188

This archive supports the study of annotation, sequence
ranking and structural conservation of fermentation-
associated lactate dehydrogenase-related proteins.

- data/evidence/ contains 36 of 54 indexed evidence files.
- supplement/ contains all 20 reader companion files.
- SUPPLEMENTARY_SCOPE.tsv documents evidence availability.
- artwork/ retains the artwork released in version 1.0.0.
- figure_source_data/ and plotting_inputs/ retain the
  original frozen values and baseline editable graphics.

Run:
python3 -I -B scripts/replay_archived_results.py

Python 3.10 or later is required. Do not disable assertions.

The replay verifies archived numerical results.
It does not rerun the upstream bioinformatic workflow.

See LICENSE_SCOPE.md, THIRD_PARTY_NOTICES.md,
REPRODUCIBILITY_STATUS.md and CHANGELOG.md.

Version-specific DOI: https://doi.org/10.5281/zenodo.24682810
