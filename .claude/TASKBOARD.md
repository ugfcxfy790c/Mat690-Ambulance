# Taskboard

## To do
- [ ] Model goal 4 (catastrophic event): how many patients three ambulances can serve over time.
- [ ] Choose a tie-breaker among 3-ambulance placements that cover everyone (see open questions).
- [ ] Read the problem statement and agree on modeling goals.

## In progress
- [ ] Hospital location model (`models/hospital/`). Claimed by Claude (claude/wizardly-mayer-rabrtr).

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

## Open questions
- Q1 (A1). Which way should Table 1 be read: row = ambulance's post, or column = ambulance's post? The answers for 1 and 2 ambulances differ.
- Q2 (A2). Does a travel time of exactly 8 minutes count as "within 8 minutes"? It changes 2-ambulance coverage by 50,000 people.
- Q3. Eleven 3-ambulance placements cover everyone. Which tie-breaker should pick among them: backup coverage (people covered by two or more ambulances), robustness to added delay, shorter response times (for example, a survival function), or something else?
- Q4. For goals 2 and 3, do the remaining ambulances move to new posts, or stay where they were in the 3-ambulance plan?
