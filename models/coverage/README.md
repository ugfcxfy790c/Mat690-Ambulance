# Coverage model (goals 1-3)

## Purpose

Find where to post 3, 2, and 1 ambulances to maximize the number of residents
reachable within 8 minutes, and how many are left uncovered (goals 1, 2, and 3
of `problem/problem_statement.md`).

## Assumptions and decisions

A1-A7 in `docs/ASSUMPTIONS.md`. A1 (Table 1 runs from the row zone to the
column zone) is a team decision. A2 (whether exactly 8 minutes counts) is an
open question for the team. Results for the other readings are given below as
a sensitivity check.

## Variables

| Symbol | Meaning | Units |
|---|---|---|
| $t_{ij}$ | Travel time from zone $i$ to zone $j$ (Table 1) | minutes |
| $p_j$ | Population of zone $j$ (Table 2) | people |
| $S$ | Set of zones where ambulances are posted, $\lvert S \rvert = k$ | - |
| $T$ | Coverage limit, 8 | minutes |
| $d$ | Delay added to every travel time (sensitivity check only) | minutes |

## Method

Zone $j$ is covered by $S$ if some station reaches it in time:
$\min_{i \in S} (t_{ij} + d) \le T$. The coverage of $S$ is

$$C(S) = \sum_{j=1}^{6} p_j \cdot \mathbf{1}\left[\min_{i \in S} (t_{ij} + d) \le T\right].$$

The script computes $C(S)$ for every set of $k$ zones (20 sets for $k=3$, 15
for $k=2$, 6 for $k=1$) and keeps all sets with the largest coverage. Checking
every set gives the exact optimum, so no optimization algorithm is needed (A7).

Picking the $k$ zones with the largest individual coverage does not work,
because stations near each other cover the same people. For example, zones 1
and 2 individually cover the most people, but together cover only 160,000;
zones 2 and 5 together cover all 270,000.

## Results

Base case: A1 (row of Table 1 is the station), A2 (8 minutes counts), $d = 0$.

| Ambulances | Best station zones | Covered | Uncovered |
|---|---|---|---|
| 3 | 11 tied sets, e.g. {1, 2, 5}, {2, 4, 5}, {2, 5, 6} | 270,000 | 0 |
| 2 | {2, 5} | 270,000 | 0 |
| 1 | {2} | 160,000 | 110,000 (zones 4, 5, 6) |

Two ambulances at zones 2 and 5 already cover everyone, so every 3-ambulance
set containing zones 2 and 5 covers everyone with one ambulance to spare.
With 3 ambulances the coverage objective does not pick a single answer; a
tie-breaker is an open question.

## Sensitivity

Best coverage (people) for each reading of the data. "Row" means the ambulance
travels from the row zone to the column zone of Table 1 (A1); "column" is the
reverse. $d$ is the delay added to every travel time.

| Reading | Threshold | $d$ | 3 ambulances | 2 ambulances | 1 ambulance |
|---|---|---|---|---|---|
| row | $\le 8$ | 0 | 270,000 | 270,000 {2, 5} | 160,000 {2} |
| row | $\le 8$ | 1 | 270,000 {1, 2, 5} | 220,000 {2, 5} | 110,000 {2} or {5} |
| row | $\le 8$ | 2 | 270,000 {1, 2, 5} | 220,000 {2, 5} | 110,000 {2} or {5} |
| row | $< 8$ | 0 | 270,000 {1, 2, 5} | 220,000 {2, 5} | 110,000 {2} or {5} |
| row | $< 8$ | 2 | 240,000 {1, 2, 5} | 190,000 {2, 5} | 110,000 {5} |
| column | $\le 8$ | 0 | 270,000 | 235,000 {1, 3} or {2, 3} | 185,000 {3} |
| column | $\le 8$ | 2 | 270,000 | 235,000 {1, 3} | 185,000 {3} |
| column | $< 8$ | 2 | 235,000 {1, 2, 3} | 185,000 {2, 3} | 105,000 {3} |

Full results, including every tied set, are in `results/optimal_placements.csv`.

- The reverse reading of Table 1 would change the answer for 1 and 2
  ambulances, so A1 matters.
- Whether exactly 8 minutes counts (A2) changes 2-ambulance coverage by 50,000
  people, because zones 1 and 2 are exactly 8 minutes apart.
- Under the row reading, {1, 2, 5} is the only 3-ambulance set that still
  covers everyone with 1 or 2 minutes of added delay.

## Sanity checks

- Coverage never exceeds the total population, 270,000.
- Coverage never decreases when an ambulance is added, and never increases
  when delay is added.
- Single-station coverage in `results/single_station_coverage.csv` was checked
  by hand against Table 1 for zones 2 and 5.

## Limitations

- Each zone is one point (A4): residents far from the zone's center may take
  longer than the average time.
- Ambulances are assumed free when a call comes in (A6); the model does not
  count calls or busy time.
- Goal 4 (a catastrophic event) is about capacity, not coverage, and is not
  covered here.

## How to run

```bash
python3 models/coverage/coverage.py
```

Uses only the Python standard library. Writes:

- `results/single_station_coverage.csv`: for each reading of Table 1
  (`direction`) and each station zone, the zones it covers within 8 minutes
  and their population.
- `results/optimal_placements.csv`: for each reading (`direction`), threshold
  (`<=` or `<`), added delay in minutes, and number of ambulances, every set
  of station zones with the largest coverage, the zones it covers, and the
  population covered and uncovered.
