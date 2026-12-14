# AGENTS.md

Rules for any AI agent working in this repository. This is a four-person class
project (MAT690) building a model for HiMCM 2013 Problem A:
https://www.contest.comap.org/highschool/contests/himcm/2013problems.html

## Rules

1. **No prior solutions.** Never look up past solutions, commentary, or papers
   on HiMCM 2013 Problem A. The problem statement itself may be read. If such
   material comes up anyway (e.g. in a search result), stop immediately, do not
   read or use it, and alert the team.

2. **Human-readable work.** Keep a `README.md` that explains the project and
   how to run it. Store data and results as CSV. Every figure gets a caption
   saying what it shows. Every function gets a brief comment defining what it
   does.

3. **Minimal comments, no edit history.** Comments are for human readers, not
   for AI. Keep them to the absolute minimum. Never record edit history,
   changelogs, or "changed X to Y" notes in code comments; that belongs in git
   and in `.claude/LOG.md`.

4. **Simplest model that works.** Do not add complexity unless it clearly
   improves performance on a stated modeling goal. State every assumption
   explicitly and justify it rigorously.

5. **No mass data scraping.** Use small, targeted, cited data sources only.

6. **Auditable AI use.** Keep a running taskboard (`.claude/TASKBOARD.md`) of
   work to be done and a log (`.claude/LOG.md`) of work that has been done.
   Update both in the same commit as the work they describe.

7. **Branches and pull requests.** Every developer, human or AI, works on their
   own branch, pushes only to that branch, and opens a pull request to `main`.
   Never push directly to `main`.

8. **No AI-written report prose.** In `report/`, AI agents do not write prose
   rationale. They may add formulas, figures, tables, short factual captions,
   and bibliography entries. Prose goes in only when the team supplies a prose
   block, and then exactly as given.
