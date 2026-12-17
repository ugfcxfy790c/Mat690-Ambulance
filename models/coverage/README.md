# Coverage model (goals 1-3)

## Purpose

Find where to post 3, 2, and 1 ambulances to maximize the number of residents
reachable within 8 minutes, and how many are left uncovered (goals 1, 2, and 3
of `problem/problem_statement.md`).

## Assumptions and decisions

A1-A7 and A10 in `docs/ASSUMPTIONS.md`. A1 (Table 1 runs from the row zone to the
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

When several sets tie for the largest coverage, the one with the lowest
population-weighted mean response time is chosen (A10, team decision):

$$\bar{t}(S) = \frac{1}{\sum_j p_j} \sum_{j=1}^{6} p_j \min_{i \in S} (t_{ij} + d),$$

the average time, over all residents, for the nearest ambulance to reach them
(minutes).

## Results

Base case: A1 (row of Table 1 is the station), A2 (8 minutes counts), $d = 0$.

| Ambulances | Station zones | Covered | Uncovered | Mean response time (min) |
|---|---|---|---|---|
| 3 | {1, 2, 5} | 270,000 | 0 | 2.37 |
| 2 | {2, 5} | 270,000 | 0 | 3.67 |
| 1 | {2} | 160,000 | 110,000 (zones 4, 5, 6) | 9.37 |

Two ambulances at zones 2 and 5 already cover everyone, so every 3-ambulance
set containing zones 2 and 5 covers everyone with one ambulance to spare.

With 3 ambulances, 11 sets cover everyone. The tie-breaker ranks them by mean
response time:

| Station zones | Mean response time (min) |
|---|---|
| **{1, 2, 5}** | **2.37** |
| {2, 4, 5}, {2, 4, 6} | 2.83 |
| {2, 3, 5} | 3.17 |
| {2, 3, 4} | 3.22 |
| {2, 5, 6} | 3.44 |
| {1, 4, 5}, {1, 4, 6} | 3.61 |
| {1, 3, 5} | 3.94 |
| {1, 3, 4} | 4.00 |
| {1, 5, 6} | 4.22 |

{1, 2, 5} is chosen. With 2 and 1 ambulances there is no tie.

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
  covers everyone with 1 or 2 minutes of added delay, and the only optimal set
  if exactly 8 minutes does not count. So the 3-ambulance choice is the same
  under every reading of A2 and every delay checked, with or without the
  tie-breaker.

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
  of station zones with the largest coverage, the zones it covers, the
  population covered and uncovered, the mean response time in minutes, and
  whether the tie-breaker chooses it (`chosen`).
