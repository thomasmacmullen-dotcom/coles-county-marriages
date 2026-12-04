# 1845 Final Reciprocal Audit (1831–1850 Coles County Marriages)

Audit conducted October 30, 2026, on `coles_county_phase2_1845_three_date_conflicts_verified.zip`.

## Results

- **178 1845 index entries** in both annual and master CSV; row-for-row consistent.
- **89 one-to-one reciprocal candidate marriage pairs**. All 178 records assigned once, **0 unpaired**.
- **71 exact reciprocal name pairs** after case/punctuation-only normalization; **18 strong reciprocal pairs requiring spelling/field review**. All 18 have strong reverse-person evidence; these are not missing entries.
- **4 reciprocal date disagreements**, with both records of each pair already flagged `SOURCE_DATE_CONFLICT_VERIFIED`: Allgood/Patterson, Parker/Clark, Whitley/Fuller, Gobin/Wells. No additional date conflicts.
- **Prior duplicate records `CCM-1845-0175` (Wilson/Michael) and `CCM-1845-0180` (Ballow/Mouser)** are absent from active master and annual datasets and preserved in the removal log. Legitimate reciprocal pairs exist for both couples.
- No fully duplicate ordered-name pair keys remain. No data modified.

## Remaining substantive name checks

The 18 reciprocal pairs with nontrivial name variations need not all be corrected. The most important are:

1. Brown/Burt: `CCM-1845-0028` contains `Harriet-calvin L.` as the spouse given name; the counterpart `CCM-1845-0032` identifies `Calvin L. Burt` and `Elizabeth Harriet Brown`. This may be a field-placement/concatenation error. **Check original source first.**
2. Brocket/Sanders: `CCM-1845-0026` attaches `Mrs` to Frederick Brocket rather than Margaret Sanders. Confirm printed placement.
3. Donica/Hannon: `CCM-1845-0089` has `Gi.Washington` while the other record uses `Washington`.
4. Anderson/Catlin: `Mary` versus `Mary Elizabeth`.
5. Donelson/Sullivan: `Mary dane` versus `Mary Jane`.
6. Cannedy/Gregg: `Grege` / `Gregg`, `Maria` / `Meria`.
7. Dowing/Downing; Barnés/Barnes; Matthews/Mathews: surname spelling variations potentially affecting search.
8. Ashmore/Carter: spouse designation `Mrs.` appears attached to different individuals.

The CSV `18_name_variation_pairs.csv` includes the complete list, while `priority_name_source_checks.csv` gives a concise recommended sequence.

## Closure assessment

**Not yet ready for Phase 2 closure** under the user's emphasis on substantive names and misplaced fields. Reciprocal completeness, duplicate removal and known date conflicts pass, but the Brown/Burt and Brocket/Sanders source-check candidates should be resolved first. Minor punctuation and officiant abbreviations are not closure blockers.

Method: name-oriented bidirectional matching (dates excluded), normalized punctuation for exact matching, then mutual high-similarity one-to-one candidate pairing. Source verification has not been performed for new name variations in this audit; no original spelling inferred as authoritative.
