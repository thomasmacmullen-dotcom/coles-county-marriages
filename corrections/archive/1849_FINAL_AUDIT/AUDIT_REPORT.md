> **Update 2026-10-28:** Cobin/Colston source verification and Robert S. Mills transcription correction supersede the counts in this historical audit. See `1849_COBIN_COLSTON_VERIFICATION.md`. Normalized officiant differences now 8 (not 9), original officiant text differences now 41 (not 42), and 20 suffix discrepancies remain, including confirmed JF/JP.

# Coles County 1849 Final Source-Consistency Audit

## Outcome
- Source archive: `coles_county_phase2_1849_henry_kelly_verified.zip`.
- 1849 index entries: 270, with 135 reciprocal pairs and 0 unmatched.
- Substantive reciprocal name differences: 0.
- Date differences: 10, all flagged SOURCE_DATE_CONFLICT_VERIFIED in both records. Printed dates preserved.
- Normalized officiant text differences: 9. These are abbreviations, case, or punctuation discrepancies, not established different identities.
- Original officiant field text differences: 42 (including some whitespace differences).
- Suffix differences: 20. One (Wells/Lamb) has already been confirmed as a genuine source difference. Other differences need source checks before correction.
- Master/annual 1849 rows match as multisets (order differs).
- Overall master records: 3310.
- No records have been modified in this audit.

## Recommendation
**1849 reciprocal matching and date-conflict documentation pass Phase 2. Full source-consistency closure remains conditional** until suffix differences have been source-verified and remaining normalized officiant formatting is reviewed. In particular, conflicting suffixes like JP vs JF, MG vs ECC, and MG vs ECC/CPC may convey substantive distinctions rather than simply formatting. Do not automatically harmonize these.

## Remaining normalized officiant variants
- Cobin, Bethenia / Samuel Colston (CCM-1849-0012, CCM-1849-0042): `Robert S. Mills` vs `R. S. Mills`.
- Gruwell, Mary / Malden Janes (CCM-1849-0101, CCM-1849-0135): `Not Given` vs `not given`.
- Hall, Jabece / Sophia Walker (CCM-1849-0103, CCM-1849-0215): `Not given` vs `not given`.
- Hart, John C. / Rosa Ann Linder (CCM-1849-0111, CCM-1849-0249): `W. W Bishop` vs `W. W. Bishop`.
- Moore, Amanda Jane / John K. Louthan (CCM-1849-0152, CCM-1849-0250): `James Adams` vs `Jas. Adams`.
- Rennels, Edmund / Martha Waltrip (CCM-1849-0179, CCM-1849-0216): `John Goodman` vs `John. Goodman`.
- Rennels, Henry / Mary Walker (CCM-1849-0180, CCM-1849-0214): `John Goodman` vs `J. Goodman`.
- Roberts, Ann E. / Robert A. Mitchell (CCM-1849-0186, CCM-1849-0263): `J. McDonald` vs `John McDonald`.
- Skidmore, John / Susan McKinzy (CCM-1849-0195, CCM-1849-0260): `R. S. Mills` vs `Robert S. Mills`.

## Contents
- all_135_reciprocal_pairs.csv: complete reciprocal comparison.
- officiant_normalization_review.csv: nine normalized text differences.
- suffix_source_check.csv: 20 suffix differences, with original officiant strings.
- verified_date_conflicts.csv: ten documented conflicts.
- original_officiant_text_variations.csv: original text differences, including spacing.

This audit includes the unchanged full dataset in the associated ZIP for convenient continuation.
