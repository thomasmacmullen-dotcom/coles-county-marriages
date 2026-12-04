# 1839 Phase 2 focused reciprocal audit

Source: latest 1836-closed Phase 2 archive. Review only, no source records modified.

- Index entries: **229**
- Candidate reciprocal marriages: **114** (113 from the database-wide audit, plus Leland/Wiley manually recovered based on reversed name fields)
- Unpaired index entries: **1**
- Different electronic dates among paired entries: **12** (11 previously reported plus Leland/Wiley)
- Candidate surname/field-boundary cases to check: **34** (heuristic, includes historical name variations and false positives)

## Key findings

1. **Leland/Wiley** (`CCM-1839-0130`, `CCM-1839-0220`): Leland-first currently indexes `Sarah M. Leland / Wiley Amos` (spouse fields reversed). Wiley-first indexes `Amos Wiley / Sarah M. Leland`. Electronic dates are **July 2 vs June 2, 1839**. Verify both published entries before correcting fields or date flags.
2. **Norrison/Allison** (`CCM-1839-0163`): indexed `James H. Norrison / Sarah Caroline Allison`, August 22, 1839, officiant John M. McDonald, VDM. **No corresponding Allison-first entry identified in 1839 electronic records**. Check original publication under both surnames before adding an index entry.
3. **11 other reciprocal date differences** remain unverified; see CSV. A date difference alone is not grounds to overwrite a published date.
4. Several candidate surname issues are evident in the name-variation report, including `Treston/Preston`, `Belcher/Colcher`, `Hibbenbotham/Higgenbotham`, and `Vestil/Vestii`. Check source before changing.

## Priority source checks

First verify both entries for **James H. Norrison / Sarah Caroline Allison** (the sole unpaired record), then **Sarah M. Leland / Amos Wiley** (known field reversal and a date disagreement). After those, review the meaningful surname differences and 12 date discrepancies. Ignore minor punctuation and officiant abbreviations.

**Caveat:** 1839 has an odd number of records (229), so one missing or extra record is expected if every marriage should have exactly two indexed entries. The matching is algorithmic plus a deliberate manual recovery for Leland/Wiley; it is not independently verified against the book.
