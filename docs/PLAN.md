# Plan

An outline of how the project answers each goal of
[HiMCM 2013 Problem A](../problem/problem_statement.md), and where each piece
stands. Nothing here is a team decision until it is recorded in
[`DECISIONS.md`](DECISIONS.md); items marked *proposed* still need the team's
agreement.

## Status at a glance

| Goal | Question | Approach | Status |
|---|---|---|---|
| 1 | Best posts for 3 ambulances; uncovered people | Coverage model | Done; tie-breaker open (Q3) |
| 2 | Best posts for 2 ambulances; uncovered people | Coverage model | Done; depends on Q1, Q2, Q4 |
| 3 | Best post for 1 ambulance; uncovered people | Coverage model | Done; depends on Q1, Q2, Q4 |
| 4 | Can the ESC handle a catastrophic event? How do counties plan for one? | Hospital location model; capacity model (*proposed*) | Hospital site done (depends on Q1); capacity model not started |

## Goals 1-3: coverage model

Where: [`models/coverage/`](../models/coverage/README.md).

1. Treat each zone as one point, with travel times from Table 1 and
   populations from Table 2.
2. For every possible set of 3, 2, or 1 posts, count the people within 8
   minutes of at least one post.
3. Keep the sets that cover the most people; report who is left uncovered.
4. Check how the answer changes with the reading of Table 1, whether exactly 8
   minutes counts, and 1-2 minutes of added delay.

Base-case results: 3 ambulances cover all 270,000 people (11 tied sets);
2 ambulances at zones 2 and 5 cover all 270,000; 1 ambulance at zone 2 covers
160,000 and leaves 110,000 uncovered.

Open before these results are final:

- **Q1.** Which way to read Table 1 (row or column = ambulance's post).
- **Q2.** Whether exactly 8 minutes counts as "within 8 minutes".
- **Q3.** Which tie-breaker picks among the 11 full-coverage 3-ambulance sets.
- **Q4.** For goals 2 and 3, whether the remaining ambulances move or stay
  where the 3-ambulance plan put them.

## Goal 4: catastrophic event (*proposed*)

The question is about capacity (how many patients, how fast), not about which
zones can be reached, so it needs a separate model.

1. Define the event: number of patients and location. The hospital is placed
   by the [hospital location model](../models/hospital/README.md): zone 3
   under A1 (A8, A9).
2. Estimate the time for three ambulances to transport all patients, using
   round trips from Table 1.
3. Compare that with what the ESC could reasonably promise, and note how
   many people elsewhere in the county are left without coverage meanwhile.
4. Describe how counties and cities plan for rare large events (for example,
   mutual aid with neighboring counties), using a small number of cited
   general sources. No sources about this contest problem (`AGENTS.md`, rule 1).

## Goal 5: memo (omitted)

The team decided to omit the memo; see [`DECISIONS.md`](DECISIONS.md).

## Report

The LaTeX report in [`report/`](../report/README.md) has one file per section.
AI agents add formulas, figures, tables, and citations; the team writes the
prose (`AGENTS.md`, rule 8).

| Report section | Content from |
|---|---|
| Assumptions | [`ASSUMPTIONS.md`](ASSUMPTIONS.md) |
| Model | Coverage model; hospital location model; capacity model |
| Results | Goals 1-3 |
| Catastrophic Event | Goal 4 |

## Where things are tracked

- Tasks and open questions: [`.claude/TASKBOARD.md`](../.claude/TASKBOARD.md)
- Work log: [`.claude/LOG.md`](../.claude/LOG.md)
- Assumptions and modeling decisions: [`ASSUMPTIONS.md`](ASSUMPTIONS.md)
- Team decisions: [`DECISIONS.md`](DECISIONS.md)
