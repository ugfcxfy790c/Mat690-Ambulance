# Taskboard

## To do
- [ ] Goal 4 tasks (see `docs/PLAN.md`, goal 4). In order:
  - [ ] 4a. Define the event scenario(s): number of patients, event zone, ambulance starting posts (needs Q6-Q8).
  - [ ] 4b. Find triage categories and the fraction of patients in each (data item 1).
  - [ ] 4c. (Depends on Q8.) Find survival probability and time windows for each category, before and after paramedic stabilization, and stabilization time (data items 2-3).
  - [ ] 4d. Find paramedics per ambulance at maximum load, patients per ambulance at maximum load, paramedics needed to drive and care for them, and loading and unloading times (data items 4-5).
  - [ ] 4e. Record 4b-4d as numbered assumptions with sources in `docs/ASSUMPTIONS.md`, and as CSV in `data/goal4/` with a README.
  - [ ] 4f. Build the trip timeline: given a loading order, when each patient reaches the hospital with three ambulances.
  - [ ] 4g. Urgency score and greedy loading policy; compare with most-severe-first and first-come-first-served; check greedy against trying every order for small $N$.
  - [ ] 4h. Sensitivity: number of patients, event zone, class fractions, time windows, ambulance capacity, added delay.
  - [ ] 4i. Residents left without 8-minute coverage elsewhere while all three ambulances are busy.
  - [ ] 4j. How counties and cities plan for rare large events (data item 6).
  - [ ] 4k. Writeup in `models/triage/README.md` with captioned figures (e.g. expected survivors against number of patients, for each policy).
- [ ] Choose a tie-breaker among 3-ambulance placements that cover everyone (see open questions).
- [ ] Read the problem statement and agree on modeling goals.

## In progress
- [ ] Apply the tie-breaker (lowest average response time) to the coverage model; record Q3 and Q7 decisions. Claimed by Claude (claude/wizardly-mayer-rabrtr).

## Done
- [x] Set up AGENTS.md, README.md, taskboard, and log.
- [x] Add branch and pull request rule to AGENTS.md.
- [x] Add problem statement and data tables to `problem/`.
- [x] Set up `report/` skeleton and add rule 8 (no AI-written report prose).
- [x] Switch report bibliography to `apacite` with the standard `bibtex` program.
- [x] Merge expanded agent rules into AGENTS.md and add `docs/ASSUMPTIONS.md` and `docs/DECISIONS.md`.
- [x] Coverage model for goals 1-3 (`models/coverage/`), assumptions A1-A7, and open questions.
- [x] Plan outline for human readers (`docs/PLAN.md`).
- [x] Omit the memo (goal 5): removed from the plan, taskboard, and report.
- [x] Hospital location model (`models/hospital/`), assumptions A8-A9.
- [x] Record the team's decision on reading Table 1 (row = origin, column = destination) as A1; close Q1.
- [x] Plan and task list for goal 4 (`docs/PLAN.md`, tasks 4a-4k).
- [x] Record the paramedic and ambulance-load decisions for goal 4; close Q5.
- [x] Compare survival models for goal 4 (continuous severity vs time windows) in `docs/PLAN.md`; add Q8.

## Open questions
- Q2 (A2). Does a travel time of exactly 8 minutes count as "within 8 minutes"? It changes 2-ambulance coverage by 50,000 people.
- Q3. Eleven 3-ambulance placements cover everyone. Which tie-breaker should pick among them: backup coverage (people covered by two or more ambulances), robustness to added delay, shorter response times (for example, a survival function), or something else?
- Q4. For goals 2 and 3, do the remaining ambulances move to new posts, or stay where they were in the 3-ambulance plan?
- Q6. Goal 4: model one event scenario, or a range of patient counts and every event zone?
- Q7. Goal 4: which 3-ambulance placement do the ambulances start from? Depends on Q3.
- Q8. Goal 4: which survival model, continuous severity (Option A) or time windows (Option B)? See `docs/PLAN.md`, "Survival model: two options".
