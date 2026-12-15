# AGENTS.md

Read this whole file before doing any work. It applies to every AI agent
(Claude, Codex, Copilot, Gemini, etc.) that touches this repo. `CLAUDE.md`
points here.

## Purpose

This repo is a four-person class project (MAT690) building a model for
**HiMCM 2013, Problem A: Emergency Medical Response**:
https://www.contest.comap.org/highschool/contests/himcm/2013problems.html

The full problem statement is in
[`problem/problem_statement.md`](problem/problem_statement.md), copied verbatim
from the official page, with its tables in `problem/*.csv`. Read it before you
start. It is the authoritative copy of the problem: don't paraphrase it in a way
that changes the requirements, and don't add requirements it doesn't contain.

## Rules

1. **No past solutions.** The contest has already been run, and published
   solutions exist. We are not allowed to look at them, and neither are you.
   Do not search for, open, read, summarize, or reproduce:
   - Outstanding or Meritorious papers, finalist papers, or any team's
     submission for this problem
   - Judges' commentary, problem-author commentary, or COMAP's published
     solution discussions for this problem
   - Blog posts, videos, forum threads, GitHub repos, slide decks, or course
     materials that discuss solving this specific problem
   - Your own recollection of how others solved it. If you remember a past
     approach, do not use or mention it. Work from first principles.

   You may use the problem statement and data the team provides, general
   references that are not about this problem (textbooks, documentation, public
   data on emergency response, travel times, population, and so on), and
   standard modeling techniques.

   When you search the web, write queries about the underlying subject, never
   about the contest (no "HiMCM 2013" or "2013 problem A solution"). If a search
   result or page turns out to be about solving this contest problem, stop
   reading it, don't use anything from it, alert the team, and record what
   happened in `.claude/LOG.md`.

2. **Human-readable work.** Every result must be readable by a person without
   running anything.
   - Keep a `README.md` that explains the project and how to run it.
   - Write notes, reasoning, assumptions, and model writeups in Markdown.
   - Write tabular data and results as CSV with a header row, and describe its
     columns in a nearby `README.md` or in the doc that uses it.
   - Code must be runnable from a documented command, and its outputs must be
     written to `.md`/`.csv`/`.png` so a reader never has to run it. Explain in
     words what each script does and what its results mean.
   - Show equations in Markdown with LaTeX (`$...$`). Define every variable and
     give its units.
   - Every figure gets a caption that says what it shows and how it was made.
   - Don't leave work only in binary formats (`.xlsx`, `.pdf`, notebooks
     without rendered output, pickles). If you take data from a binary file,
     export it to CSV and note where it came from.
   - Write plainly. Avoid filler and inflated language.

3. **Minimal comments, no edit history.** Every function gets a brief comment
   defining what it does. Beyond that, comments are for human readers, not for
   AI: keep them to the absolute minimum. Never record edit history,
   changelogs, or "changed X to Y" notes in code comments; that belongs in git
   and in `.claude/LOG.md`.

4. **Simplest model that works.** See "Standards for modeling work" below.

5. **No mass data scraping.** See "Standards for modeling work" below.

6. **Auditable AI use.** Keep a running taskboard (`.claude/TASKBOARD.md`) of
   work to be done and a log (`.claude/LOG.md`) of work that has been done.
   Update both in the same commit as the work they describe.

7. **Branches and pull requests.** Every developer, human or AI, works on their
   own branch, pushes only to that branch, and opens a pull request to `main`.
   Never push directly to `main`. See "Coordination" below.

8. **No AI-written report prose.** In `report/`, AI agents do not write prose
   rationale. They may add formulas, figures, tables, short factual captions,
   and bibliography entries. Prose goes in only when the team supplies a prose
   block, and then exactly as given.

## Coordination

Several agents may work on this repo independently. The shared files below are
how you stay in sync; read them as they are on `main`, since your own branch may
be out of date.

| File | Purpose | How to edit |
|---|---|---|
| `problem/` | Problem statement (verbatim) and its tables | Humans only |
| `.claude/TASKBOARD.md` | Open, claimed, and done tasks, plus open questions | Claim a task before starting it; mark it done when finished |
| `.claude/LOG.md` | Running log of what each agent did and found | **Append only.** Never edit or delete earlier entries |
| `docs/ASSUMPTIONS.md` | Every assumption and modeling decision, numbered (A1, A2, ...), with a justification | Add new ones with the next number; don't silently change existing ones. Propose changes in the log |
| `docs/DECISIONS.md` | Decisions the team has made (model choice, scope, and so on) | Humans decide; agents may record a decision a human stated |

### Branch workflow

Each agent session gets its own working branch (cloud sessions are given one
automatically, such as `claude/<name>`). If you aren't given one, create
`agent/<short-task-name>`.

1. **Start from the latest `main`:** `git fetch origin main`, then merge it into
   your branch (`git merge origin/main`).
2. **Claim the task right away.** Mark it claimed in `.claude/TASKBOARD.md` on
   your branch, push, and open a draft pull request to `main` before doing the
   work, so other agents can see the claim. Check open pull requests first so
   you don't claim a task someone else already has.
3. **Do the work on your branch** in small commits with clear messages.
4. **Finish with the pull request.** Merge the latest `main` into your branch,
   resolve conflicts, check that you haven't overwritten anyone else's work,
   mark the task done in `TASKBOARD.md`, add a `LOG.md` entry, and mark the
   pull request ready for review. A human merges it.
5. **One task, one pull request.** Don't hold finished work on your branch
   waiting for the end of a session. For the next task, start your branch again
   from the latest `main` (`git fetch origin main && git checkout -B
   <your-branch> origin/main`).
6. **If you stop partway through a task,** push your progress to your branch,
   leave the claim in place, and add a `LOG.md` entry saying what's done and
   what's left. Leave the pull request as a draft.
7. **After your pull request is merged,** delete your branch
   (`git push origin --delete <branch>`). Delete only your own branch.
8. **Never force-push to `main`,** never rewrite its history, and never delete
   files another agent made.

### Working rules

1. **Stay in scope.** If you notice something outside your task, add it to
   `TASKBOARD.md` as a new open task instead of doing it.
2. **Don't overwrite other agents' work.** Don't rewrite or delete files another
   agent made unless your task says to. If you disagree with their work, write
   down why in `LOG.md` and open a task.
3. **Log when you finish.** Add one entry to `LOG.md` with the date, who you
   are, the task, what you did, the files you touched, and any open questions.
4. **Ask when unsure.** Put questions for the humans under "Open questions" in
   `TASKBOARD.md` and don't guess at them.
5. **Keep the repo tidy.** Put files in the folders listed below, use clear
   lowercase names with underscores or hyphens, and don't leave scratch or
   temporary files in the repo.

## Repository layout

```
AGENTS.md / CLAUDE.md   agent instructions (this file)
README.md               human overview: where everything is
.claude/                taskboard and log
problem/                problem statement and its tables (keep unchanged)
docs/                   assumptions and decisions
data/                   derived data (CSV), each with a README describing columns and source
models/                 one subfolder per model or approach: a README.md writeup plus any code
figures/                generated figures (PNG/SVG), one subfolder per model
report/                 the final LaTeX report, one file per section (see rule 8)
```

Make folders as you need them. Leave `problem/` unchanged, and write anything
derived from it into `data/`. When you add a model or a major output, add it to
`README.md`.

## Standards for modeling work

### Keep models as simple as possible

A good model is the simplest one that does the job.
- Add a variable, term, parameter, data source, or algorithm only when it
  serves a specific modeling goal: a requirement in
  `problem/problem_statement.md` or a decision recorded in `docs/DECISIONS.md`.
- In the writeup, say which goal each part of the model serves. If you can't
  name one, leave that part out.
- Prefer a simple method over an elaborate one, unless the simple one
  demonstrably fails. If it fails, record how. Simple doesn't have to mean done
  by hand: code is fine, as long as the method it implements is simple and
  explained in words.
- Don't add "nice to have" features, extra objective terms, or extra outputs on
  your own initiative. Put them in `TASKBOARD.md` as suggestions instead.
- When you review or extend existing work, look for parts that can be removed,
  not just parts to add.

### Don't mass-collect data

This is a modeling competition, not a data-gathering one.
- Gather only the data the model needs: the provided tables plus a small amount
  of targeted research, such as a few facts or one public dataset.
- Don't scrape websites, write crawlers, or collect large tables. Don't pull in
  extra data just because it's available.
- If the model seems to need a lot of outside data, simplify the model or make
  an assumption (stated and justified as below) instead.
- Record every outside data source in the writeup: what it is, where it came
  from, and why the model needs it.

### State every assumption and justify it rigorously

- Every assumption (a claim about the world that the results need to be true)
  and every modeling decision (numbers you picked, simplifications, choices of
  method) goes in `docs/ASSUMPTIONS.md` with its own A-number and
  justification. No unstated assumptions or decisions in code or writeups.
- Each justification has to give a real reason: a cited source, data in the
  repo, a derivation, or a check showing the result doesn't depend much on it.
  "Typical value", "reasonable", or "judgement call" alone is not a
  justification.
- If an assumption can't be justified that way, say so plainly in its entry,
  label it **unverified**, and give a sensitivity check showing how much the
  results change when it changes.
- State each assumption precisely enough that someone could test it or disagree
  with it.

### Other standards

- Every model writeup states its purpose, assumptions and decisions (by
  A-number), variables and units, the method, results, a sensitivity check, and
  its limitations.
- Cite every outside source with a link or reference, say what you took from
  it, and add it to `report/references.bib`.
- Keep facts from sources separate from estimates and assumptions, and label
  which is which.
- Check results for sanity (units, orders of magnitude, edge cases) and record
  the checks.
