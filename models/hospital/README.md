# Hospital location model (input to goal 4)

## Purpose

The problem names no hospital, but goal 4 (a catastrophic event) needs one,
because ambulances must carry patients there. This model picks the zone for a
single hospital that ambulances can reach quickly from the rest of the county.

## Assumptions and decisions

A1, A3, A4 (from the coverage model), and A8-A9 in `docs/ASSUMPTIONS.md`.

## Variables

| Symbol | Meaning | Units |
|---|---|---|
| $t_{jh}$ | Travel time from zone $j$ to the hospital in zone $h$ (Table 1, A1) | minutes |
| $p_j$ | Population of zone $j$ (Table 2) | people |
| $h$ | Hospital zone | - |
| $T$ | Time limit, 8 | minutes |

## Method

This is the 1-ambulance coverage model (goal 3) with the direction of travel
reversed: instead of an ambulance driving from its post to each zone, it drives
from each zone to the hospital. For each candidate zone $h$ the script computes

$$C(h) = \sum_{j=1}^{6} p_j \cdot \mathbf{1}\left[t_{jh} \le T\right],$$

the number of people whose zone is within 8 minutes of the hospital, and picks
the $h$ with the largest $C(h)$. As a check on the choice of objective (A9), it
also reports the population-weighted mean time
$\bar{t}(h) = \sum_j p_j t_{jh} / \sum_j p_j$ and the longest time
$\max_j t_{jh}$.

## Results

Reading Table 1 as row = origin (A1):

| Hospital zone | Within 8 min | Beyond 8 min | Mean time (min) | Longest time (min) |
|---|---|---|---|---|
| 1 | 130,000 | 140,000 | 10.67 | 18 |
| 2 | 130,000 | 140,000 | 10.04 | 18 |
| **3** | **185,000** | **85,000** | **6.57** | **12** |
| 4 | 90,000 | 180,000 | 10.87 | 18 |
| 5 | 85,000 | 185,000 | 10.93 | 16 |
| 6 | 85,000 | 185,000 | 11.00 | 16 |

Zone 3 is best by all three measures. From zone 3 the hospital is within 8
minutes of zones 2, 3, 4, and 6; zone 5 takes 10 minutes and zone 1 takes 12.

## Sensitivity

- **Objective (A9):** under A1, coverage, mean time, and longest time all pick
  zone 3, so the choice does not depend on which of the three is used.
- **Reading of Table 1 (A1, open question Q1):** with the reverse reading,
  zone 2 is best by coverage (160,000) and zone 1 by mean time (9.22 min). The
  hospital site depends on Q1.
- Every candidate zone is listed above and in `results/hospital_sites.csv`, so
  goal 4 can be rerun with any hospital site if the team prefers a different
  one.

## Sanity checks

- Times in the table were checked by hand against column 3 of Table 1 for
  zone 3.
- Within-8 and beyond-8 populations add up to 270,000 in every row.

## Limitations

- One hospital, with unlimited capacity (A8).
- Travel times are averages under semi-perfect conditions (A3); transport
  during a catastrophic event may be slower.

## How to run

```bash
python3 models/hospital/hospital.py
```

Uses the loaders from `models/coverage/coverage.py`. Writes
`results/hospital_sites.csv`: for each reading of Table 1 (`direction`) and
each candidate hospital zone, the population within and beyond 8 minutes of
the hospital, and the population-weighted mean and longest travel time to it,
in minutes.
