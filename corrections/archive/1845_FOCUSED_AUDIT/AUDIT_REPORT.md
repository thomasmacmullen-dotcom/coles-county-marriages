# 1845 Phase 2: focused reciprocal audit

Source: current working archive `coles_county_phase2_1832_closed.zip`, containing 180 1845 rows. This is a read-only audit.

## Key findings

- Prior broad matching pass: 87 automatically paired couples (174 rows) and six unpaired rows.
- Five of six unpaired rows have plausible counterparts among one another or among existing paired entries. Do **not** assume six missing book entries.
- A potentially critical **three-row cluster**: CCM-1845-0103 (Lallow/Elizabeth Mouser, March 15 1845), CCM-1845-0132 (Mouser/Charles Ballew, March 15 1845), CCM-1845-0180 (Ballow/Elizabeth Mousar, original date March 15 **1844**, normalized 1845), with different recorded officiants. The three cannot all be a standard reciprocal pair. Source verification is required before deduplication or year corrections.
- CCM-1845-0166 has `FIRSTNAME2=Sarah` and `LASTNAME2=Elizabeth Low`; likely a field-placement error, counterpart CCM-1845-0110.
- CCM-1845-0168 has `FIRSTNAME2=James B. Gobin` and `LASTNAME2=Jr`; likely name-field error. Counterpart CCM-1845-0083 has a different date (January 22 versus June 22) and possible officiant-initial difference.
- CCM-1845-0174 Wilson/Abraham probably matches CCM-1845-0122 Michael/Mary with surname Willson in spouse field.
- Previous broad audit identified three date-different pairs among its 87 matches: Allgood/Patterson (May 5/6), Clark/Parker (June 19/July 19), and Fuller/Whitley (January 28/June 28). The Gobin/Wells potential pair would add another date difference if confirmed.
- Other meaningful name variations exist (e.g. Barnes/Barnés, Grege/Gregg, Dowing/Downing, Matthews/Mathews). These are lower priority than the field errors and three-row cluster.

## Initial recommended publication checks

1. Search **Ballew, Lallow, Ballow, Mouser/Mousar**, including possible 1844 entries, to determine whether 0103 and 0180 represent a duplicate, a misdated record, or two different marriages.
2. Verify **Gobin/Wells**, to resolve the date and officiant differences alongside the split name.
3. Verify **Low/Watson**, to resolve the split name.
4. Verify **Michael/Willson/Wilson**, to check whether the variation was printed.
5. Then examine the three date conflicts.

No database corrections have been applied.
