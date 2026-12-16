# MAT690 Ambulance

Class project modeling HiMCM 2013 Problem A
(https://www.contest.comap.org/highschool/contests/himcm/2013problems.html).

- `AGENTS.md`: rules for AI agents working in this repository.
- `.claude/TASKBOARD.md`: work to be done.
- `.claude/LOG.md`: record of work done with AI assistance.
- `problem/`: the problem statement (`problem_statement.md`) and its tables as CSV (`travel_times.csv`, `population.csv`).
- `docs/PLAN.md`: outline of the plan and status of each goal.
- `docs/`: numbered assumptions (`ASSUMPTIONS.md`) and team decisions (`DECISIONS.md`).
- `models/coverage/`: coverage model for goals 1-3 (where to post 3, 2, or 1 ambulances). Run with `python3 models/coverage/coverage.py`.
- `models/hospital/`: where to put the hospital for goal 4 (the zone ambulances reach fastest from the rest of the county). Run with `python3 models/hospital/hospital.py`.
- `report/`: LaTeX report built in sections, with an APA bibliography (`references.bib`).
