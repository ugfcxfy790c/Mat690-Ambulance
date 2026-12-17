# Assumptions

Every assumption and modeling decision, numbered A1, A2, ..., each with a justification. See `AGENTS.md`.

**A1. Travel times in Table 1 are from the zone in the row to the zone in the column: $t_{ij}$, in row $i$ and column $j$, is the time from zone $i$ to zone $j$.**
Justification: team decision (see `DECISIONS.md`), consistent with Table 1's caption, "travel times from Zone i to Zone j", whose rows are labeled by zone $i$. Table 1 is not symmetric, so the reverse reading would give different answers for 1 and 2 ambulances and for the hospital site; those results are kept as a sensitivity check in `models/coverage/README.md` and `models/hospital/README.md`.

**A2. A resident is covered if travel time is at most 8 minutes, including exactly 8.**
**Unverified.** The problem says "within 8 minutes" without saying whether the limit is included. Sensitivity: with 8 excluded, the best 2-ambulance coverage falls from 270,000 to 220,000 (row reading). Open question for the team.

**A3. Response time is the Table 1 travel time; dispatch and preparation time are ignored.**
Justification: the problem defines the goal using Table 1 travel times and gives no other times. Sensitivity: adding 1 or 2 minutes to every travel time is reported in `models/coverage/README.md`.

**A4. Every resident of zone $j$ is reached in the same time, $t_{ij}$.**
**Unverified.** Table 1 gives only zone-to-zone averages, so finer travel times are not available. Residents far from a zone's center may take longer; the added-delay check in A3 shows the effect of uniformly longer times.

**A5. At most one ambulance is posted per zone.**
Justification (derivation): a second ambulance in the same zone reaches exactly the same zones as the first, so it cannot increase coverage. Allowing it cannot change the best coverage.

**A6. Posted ambulances are available when a call arrives.**
Justification: the problem handles unavailable ambulances by reducing the number posted (goals 2 and 3), so each goal is modeled with the stated number of available ambulances.

**A7. Optimal placements are found by checking every set of station zones.**
Justification: there are only 41 sets (20 + 15 + 6), so checking all of them is fast and gives the exact optimum. It is simpler than any optimization algorithm.

**A8. The county has one hospital, with enough capacity for all patients, located in the zone that ambulances reach fastest from the rest of the county.**
**Unverified.** The problem gives no hospital, but goal 4 needs a place to take patients. Locating it with the model gives the best case for the ESC, so goal 4 results are an upper bound on what the ESC can handle. Sensitivity: every candidate zone is scored in `models/hospital/results/hospital_sites.csv`, so goal 4 can be rerun with any site.

**A9. The best hospital zone is the one that puts the most people within 8 minutes of the hospital.**
Justification: this reuses the coverage objective from goals 1-3. Under A1, the population-weighted mean travel time and the longest travel time pick the same zone (zone 3), so the result does not depend on which of these objectives is used.

**A10. When several placements cover the same largest number of people, the one with the lowest population-weighted mean response time is chosen.**
Justification: team decision (see `DECISIONS.md`). Coverage alone leaves 11 tied 3-ambulance placements. Sensitivity: under every reading of A2 and with 1-2 minutes of added delay, {1, 2, 5} is the only optimal placement anyway, so the 3-ambulance choice does not depend on this tie-breaker.
