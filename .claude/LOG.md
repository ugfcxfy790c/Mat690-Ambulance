# Log

| Date | Who | Work done |
|------|-----|-----------|
| 2026-12-14 | Claude | Created AGENTS.md with team rules, CLAUDE.md pointing to it, README.md, and this taskboard and log. |
| 2026-12-14 | Claude | Added rule 7 to AGENTS.md: work on your own branch and open a PR to main. |
| 2026-12-14 | Claude | Added problem/ with the Problem A statement (copied from the COMAP page) and Tables 1 and 2 as CSV. Only the problem page was read. |
| 2026-12-14 | Claude | Added report/ LaTeX skeleton (section headings only, empty APA bibliography) and rule 8 to AGENTS.md. |
| 2026-12-15 | Claude | Switched report bibliography from biblatex-apa/biber to apacite with the standard bibtex program. |
| 2026-12-15 | Claude | Merged team-supplied expanded rules into AGENTS.md, adapted from a HiMCM 2017 Problem B template to this repo: kept PR-only workflow, .claude/ taskboard and log, LaTeX report with rule 8, minimal comments. Added docs/ASSUMPTIONS.md and docs/DECISIONS.md. |
| 2026-12-15 | Claude | Coverage model for goals 1-3: models/coverage/ (script, README, results CSVs), A1-A7 in docs/ASSUMPTIONS.md, open questions Q1-Q4 and new open tasks in TASKBOARD.md, README entry. Used only the problem statement and its tables. |
| 2026-12-15 | Claude | Added docs/PLAN.md: outline of the approach and status for each goal, with goal 4 marked as proposed. README entry. |
| 2026-12-16 | Claude | Omitted the memo (goal 5) at the team's request: removed it from docs/PLAN.md, the taskboard, and the report (08_memo.tex); recorded the decision in docs/DECISIONS.md. |
| 2026-12-16 | Claude | Hospital location model at the team's request: models/hospital/ (script, README, results CSV), A8-A9 in docs/ASSUMPTIONS.md, docs/PLAN.md goal 4 updated, README entry. Zone 3 is best under A1. |
| 2026-12-16 | Claude | Recorded the team's decision that Table 1 runs from the row zone to the column zone: reworded A1 in docs/ASSUMPTIONS.md, added it to docs/DECISIONS.md, closed Q1 in the taskboard and plan, updated the coverage and hospital READMEs. Added to PR 8 because the session can push only to one branch. |
| 2026-12-16 | Claude | Planned goal 4 at the team's request (no model built): rewrote the goal 4 section of docs/PLAN.md (objective, model outline, data to find, open questions Q5-Q7) and added tasks 4a-4k to the taskboard. |
| 2026-12-17 | Claude | Recorded the team's goal 4 decisions on paramedics and ambulance load in docs/DECISIONS.md; updated the goal 4 model outline and data item 4 in docs/PLAN.md (arrive full of paramedics, leave full of patients plus required crew); closed Q5; updated task 4d. |
| 2026-12-17 | Claude | Added notes to docs/PLAN.md comparing two goal 4 survival models (the team's continuous severity with exponential survival, and time windows), with no choice made; added Q8 and marked 4a and 4c as depending on it. |
| 2026-12-17 | Claude | Corrected Option A in the goal 4 survival comparison (docs/PLAN.md) after the team clarified that severity sets the risk of dying per minute (decay rate), not the amplitude; Option A now writes off hopeless patients through the urgency score. |
| 2026-12-17 | Claude | Applied the team's tie-breaker (lowest population-weighted mean response time) to the coverage model: coverage.py, results CSV (new mean_response_time_min and chosen columns), README; added A10; recorded the tie-breaker and the goal 4 starting stations in DECISIONS.md; closed Q3 and Q7 in the plan and taskboard. Chosen 3-ambulance stations: zones 1, 2, 5 (2.37 min). |
