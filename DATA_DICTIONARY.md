# Data dictionary

Tab-separated UTF-8 ledgers use the header as the schema. An empty field indicates a value unavailable or inapplicable in that record. Cohort names in reader labels use PEC. Some archival field names preserve the historical KJS identifier.

| Ledger | Row unit and key fields |
|---|---|
| S1_ACCESSION_RECORDS | One assembly per row. Genome_ID is the local ID, Accession is the versioned RefSeq identifier and Study_group is the historical sampling stratum. |
| S2_LOCI and SA1 membership records | Local protein/locus key, assembly accession, source annotation, exact sequence hash, inclusion flags and audit evidence. |
| S4_COMPARISON_ID_MAP and ranking outcomes | One alias/hash per unique endpoint. The aggregate ledger has one ranking rule and coverage floor per row, with 75 query outcomes in separate status columns. |
| S5_STRUCTURAL_COMPARISON_6_PAIRS | A selected pair per row. TM-score normalizations follow the two input chains. RMSD is in Å. Fitted identity is a fraction and global alignment identity is a percentage. |
| S6_FUNCTIONAL_RESIDUE_CENSUS | One requested residue map per row. Status identifies accepted and unresolved mappings and retains original position identifiers. |
| S7 model manifests and geometry | A sequence and model rank identify a prediction. Geometry uses Å and degrees as labeled, with confidence, row/column PAE, atom/coordinate metadata and rank-specific provenance. |
| Figure inputs | Frozen label and value assignments consumed by the source figure renderers. |

See the per-file headers and the reader supplement for group definitions. An `archive://` locator identifies a source file with a redacted local path. Where registered, the original file SHA-256 is in `ARCHIVE_LOCATORS.tsv`.
