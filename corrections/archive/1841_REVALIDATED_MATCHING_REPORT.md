# 1841 reciprocal matching: independent algorithm revalidation

## Result

- 206 1841 indexed rows in the master database, corresponding to 103 reciprocal couples.
- 103 mutual-best-name pairs found, with no unmatched entries.
- 74 couples match exactly in all four reversed name fields (after punctuation/case normalization). The remaining 29 match strongly with spelling/field variations.
- 78 of 103 reciprocal pairs have different ISO marriage dates in the current electronic data.
- **56 date-discrepant couples have exact reversed names**. This independently confirms the high discrepancy count is **not primarily a pairing artifact**.
- One of the 78 conflicting pairs (Eastin/Larue) was previously confirmed from the source and is flagged in both records. The other **77 remain unverified** and should NOT be automatically marked as source disagreements or corrected.
- Annual 1841 CSV and master 1841 subset agree on all stored fields.

## Method

Calculate a normalized, symmetrical score for matching record A to reversed record B (38% each surname and 12% each given name). Exclude self matches; require that each record be the other record's highest-scoring candidate (mutual-best), with score above 65/100. This does not use dates as matching keys, so a genuine date conflict cannot prevent a match. All 206 records pair exactly once, with match scores at least 85.

## Interpretation and next action

The prior estimate of 77 unresolved date differences was **not a false positive caused by name pairing**. The 77 are observed differences in the electronic dataset, not yet proven discrepancies in the 1976 publication. This unexpectedly high rate suggests systematic transcription, import, or source-format issues may be present. Do NOT assume they are all printed conflicts; check a compact sample from multiple surname sections first, then decide whether to audit the 77 individually or look for a recurring systematic cause.

Prioritize 1841 *field-placement and surname issues* as separate quality checks. Avoid spending time on innocuous officiant abbreviations and suffix formatting. No database records modified by this revalidation.
