# Historical datasets

The authoritative **working** dataset is `coles_county_marriages_1831_1850_master.csv`, from the November 3, 2026 Phase II closure archive. It contains 3,316 rows with unique stable IDs. The annual files in `annual/` omit YEAR and RECORD_ID columns, as in the source archive. Five normalized 1843 annual dates incorrectly read 2043; these have been synchronized with the master, and the original annual file has been preserved under corrections.

The website uses an identical copy in `docs/data/marriages.csv`. Update both copies together.

| Field | Meaning |
| --- | --- |
| YEAR | Indexed historical year |
| RECORD_ID | Stable index-entry identifier |
| LASTNAME1, FIRSTNAME1 | Indexed spouse |
| FIRSTNAME2, LASTNAME2 | Other spouse |
| MARRIAGE_DATE_ORIGINAL | Original transcribed date |
| MARRIAGE_DATE_NORMALIZED | ISO date for searching and analysis |
| DATE_REVIEW_FLAG | Review or conflict status |
| OFFICIAL_ORIGINAL | Original officiant text |
| OFFICIAL_NORMALIZED | Normalized officiant name |
| SUFFIX | Officiant suffix as recorded |

Rows are historical index entries, not necessarily distinct marriages. No blanket reuse license has been established.
