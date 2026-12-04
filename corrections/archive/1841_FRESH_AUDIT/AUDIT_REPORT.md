# 1841 Phase 2 fresh reciprocal audit

Audited October 29, 2026 against latest working archive `coles_county_phase2_1846_closed.zip`.

## Summary

- 1841 electronic index entries: **204**
- Candidate reciprocal pairs: **101**
- Unmatched electronic entries: **2**
- Pairs with conflicting electronic date values: **77**, all unverified against the publication in this audit
- Pairs with exact-name differences after removing case and punctuation: **29**
- Pairs with normalized officiant text differences: **12**, low priority
- Pairs with differing suffix text: **25**, low priority

The matching algorithm uses reciprocal names and similarity, with supporting date/officiant agreement. Treat pairs as candidates until source verification; no records were modified.

## Immediate source checks

1. **Hampton, William E. / Matilda Eastin** (`CCM-1841-0174`), September 23, 1841, no recovered Eastin-first reciprocal.
2. **Larue, Margaret R. / Washington Eastin** (`CCM-1841-0198`), July 30, 1841, no recovered Eastin-first reciprocal.
3. Review misallocated name segments and surname variants in `name_differences_to_check.csv`.
4. Review date mismatches by published entries; no date changes should be made without original evidence.

## Source integrity

- All original and normalized fields have been left untouched.
- No entries were inserted, deleted, or auto-corrected.
- Date differences may be transcription errors, genuine published inconsistencies, or indexing issues; they must not automatically receive `SOURCE_DATE_CONFLICT_VERIFIED`.
- Previously recovered 1841 E–K index section contributed 52 entries. The surviving unmatched entries both require an Eastin-index check.
