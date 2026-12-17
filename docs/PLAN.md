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
| 2 | Best posts for 2 ambulances; uncovered people | Coverage model | Done; depends on Q2, Q4 |
| 3 | Best post for 1 ambulance; uncovered people | Coverage model | Done; depends on Q2, Q4 |
| 4 | Can the ESC handle a catastrophic event? How do counties plan for one? | Hospital location model; triage and transport model (*proposed*) | Hospital site done; triage model planned (tasks 4a-4k) |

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

- **Q2.** Whether exactly 8 minutes counts as "within 8 minutes".
- **Q3.** Which tie-breaker picks among the 11 full-coverage 3-ambulance sets.
- **Q4.** For goals 2 and 3, whether the remaining ambulances move or stay
  where the 3-ambulance plan put them.

## Goal 4: catastrophic event (*proposed*)

**Objective (team):** for a single event with many patients, choose the order in
which the three ambulances carry patients to the hospital so that the expected
number of survivors is as large as possible. The most severe patients go
first, unless they cannot be saved in time anyway.

### Model outline

- **Event.** $N$ patients in event zone $e$. The hospital is in zone 3
  ([hospital location model](../models/hospital/README.md), A8, A9).
  Ambulances start from a 3-ambulance placement from goal 1.
- **Severity classes.** Patients fall into classes $k = 1, \dots, K$ (for
  example, triage categories), with fraction $f_k$ of patients in class $k$.
- **Survival.** For class $k$, $S_k(t)$ is the probability of surviving if
  hospital care starts $t$ minutes after the event. A paramedic can stabilize
  a patient, which takes $\tau_k$ minutes and changes the curve to
  $S_k^{\text{stab}}(t)$ (for example, a longer time window). Start with the
  simplest form: survival probability $p_k$ if care starts before a deadline
  $D_k$ ($D_k^{\text{stab}}$ once stabilized), and near zero after it. Use a
  smooth curve only if the step form demonstrably fails (`AGENTS.md`, rule 4).
  Two options are compared under "Survival model: two options" below; the
  team has not chosen yet (Q8).
- **Ambulances and paramedics (team decision, `DECISIONS.md`).** An
  ambulance cannot be full of paramedics and full of patients at once. Each
  ambulance first arrives at the scene carrying its maximum load of $m$
  paramedics. It leaves for the hospital with its maximum load of $c$ patients
  plus the $r$ paramedics needed to drive and to care for those patients; the
  other paramedics stay at the scene. So after all three ambulances arrive,
  $3(m - r)$ paramedics are at the scene stabilizing waiting patients, one
  patient at a time each. Each later trip: hospital, back to the scene, load,
  hospital again (times from Table 1).
- **Urgency score.** For patient $i$, the expected survival gained by taking
  them on this trip instead of the next one:
  $u_i = S_i(t_{\text{this}}) - S_i(t_{\text{next}})$. A patient who cannot
  reach care before their deadline, or who will survive either way, has
  $u_i \approx 0$ and waits. This gives "severe first, but not if impossible
  to save".
- **Policy.** On each trip, load the $c$ patients with the largest $u_i$.
  Compare with two simple baselines: most severe first, and first come first
  served.
- **Output.** Expected survivors $E = \sum_i S_i(t_i)$, where $t_i$ is when
  patient $i$ reaches the hospital; survivors by class; time to clear the
  scene; and how many residents elsewhere are left without 8-minute coverage
  while all three ambulances are busy.

### Survival model: two options

Notes for the team and for agents. Neither option is decided (Q8).

**Option A: continuous severity (team's original idea).** Each disaster type
has a normal distribution of severity, $s_i \sim \mathcal{N}(\mu_{\text{type}},
\sigma_{\text{type}}^2)$, truncated to a valid range. Severity sets the decay
rate of an exponential survival curve for each patient,
$S_i(t) = e^{-\lambda(s_i)\, t}$, where $\lambda$ (per minute) is the
patient's risk of dying per minute while waiting: more severe patients have a
larger $\lambda$, so a higher chance of dying in any given time. (The
amplitude, the value at $t = 0$, is a separate parameter; it would be below 1
only for patients who might die even with immediate care, and can be left at
1.) Stabilization lowers $\lambda$. The urgency score is the expected
survival gained by going now rather than one trip later.

**Option B: time windows (deadlines).** Patients fall into a few classes with
fractions $f_k$. A patient in class $k$ survives if they reach the hospital
before deadline $D_k$ ($D_k^{\text{stab}}$ once stabilized), and does not
otherwise. If the survival probability before the deadline is 1, the
objective becomes simply the number of patients delivered before their
deadlines, with no probabilities.

| | Option A: continuous severity | Option B: time windows |
|---|---|---|
| What is maximized | Expected survivors, $\sum_i S_i(t_i)$ | Patients delivered before their deadline (expected survivors if $p_k < 1$) |
| "Impossible to save" | Emerges smoothly from the urgency score. Taking a patient now (arrival $t_1$) instead of next trip ($t_2$) gains $u = e^{-\lambda t_1}(1 - e^{-\lambda (t_2 - t_1)})$. This is largest at $\lambda^* = \ln(t_2/t_1)/(t_2 - t_1)$ and near zero for much larger $\lambda$ (too far gone) or much smaller $\lambda$ (will survive either way). Example, $t_1 = 20$, $t_2 = 40$ min: $\lambda^* \approx 0.035$/min gives $u = 0.25$; $\lambda = 0.2$/min gives $u = 0.018$ | Built in: if the next possible arrival is after $D_k$, the patient cannot be saved and is skipped |
| Stabilization | Lowers $\lambda$ | Moves the deadline later ($D_k \to D_k^{\text{stab}}$) |
| Disaster type | Sets $\mu$ and $\sigma$ | Sets the class fractions $f_k$, so the idea of disaster types still fits |
| Parameters to source | $\mu, \sigma$ per disaster type, and how severity maps to $\lambda$; hard to find in general sources | $f_k$ and $D_k$ per class; triage categories are usually described this way |
| Loading logic | Compare expected gains; any order may be best, so the greedy rule needs checking against trying every order | Feasibility check per patient (can they still make the deadline?), then most urgent feasible first |
| Randomness | Patients are drawn at random, so results are averages over many simulated events | Deterministic for given $N$ and $f_k$; no simulation needed |
| Weak points | More parameters, each an assumption to justify; results depend on the curve shape | Cliff edge: one minute late counts as a death, so results can jump when a time changes; sensitivity checks on $D_k$ are essential |
| Rule 4 (simplest model) | Use only if Option B demonstrably fails a stated goal | Simpler; the default starting point |

**How they relate.** Both write off patients who can't be saved in time:
Option A gradually, through a small urgency score, and Option B sharply, at the
deadline. Option B is the limit of Option A when survival falls very steeply
near a deadline: a step instead of a smooth curve. A middle ground is
Option B with $p_k < 1$ (a fixed chance of survival before the deadline), which
keeps the simple loading logic while still reporting expected survivors.

### Data to find

Small, targeted, cited general sources only (`AGENTS.md`, rules 1 and 5). No
sources about this contest problem.

1. Triage categories used in mass-casualty incidents, and the fraction of
   patients in each ($f_k$).
2. Survival probability against time to hospital care for each category
   ($p_k$, $D_k$).
3. How paramedic stabilization changes those numbers, and how long it takes
   ($\tau_k$, $D_k^{\text{stab}}$).
4. Paramedics per ambulance at maximum load ($m$), patients per ambulance at
   maximum load ($c$), and paramedics needed to drive and care for those
   patients ($r$).
5. Time to load patients at the scene and unload at the hospital.
6. How counties and cities plan for rare large events (for example, mutual
   aid with neighboring counties, surge plans), for the second half of goal 4.

### Tasks

Tracked in [`.claude/TASKBOARD.md`](../.claude/TASKBOARD.md) as 4a-4k.

### Open questions

- **Q6.** Event size and location: one scenario, or a range of $N$ and every
  event zone?
- **Q7.** Which 3-ambulance placement do the ambulances start from? This
  depends on the tie-breaker (Q3).
- **Q8.** Which survival model: continuous severity (Option A) or time windows
  (Option B)? See "Survival model: two options".

## Goal 5: memo (omitted)

The team decided to omit the memo; see [`DECISIONS.md`](DECISIONS.md).

## Report

The LaTeX report in [`report/`](../report/README.md) has one file per section.
AI agents add formulas, figures, tables, and citations; the team writes the
prose (`AGENTS.md`, rule 8).

| Report section | Content from |
|---|---|
| Assumptions | [`ASSUMPTIONS.md`](ASSUMPTIONS.md) |
| Model | Coverage model; hospital location model; triage and transport model |
| Results | Goals 1-3 |
| Catastrophic Event | Goal 4 |

## Where things are tracked

- Tasks and open questions: [`.claude/TASKBOARD.md`](../.claude/TASKBOARD.md)
- Work log: [`.claude/LOG.md`](../.claude/LOG.md)
- Assumptions and modeling decisions: [`ASSUMPTIONS.md`](ASSUMPTIONS.md)
- Team decisions: [`DECISIONS.md`](DECISIONS.md)
