# Member 1 status

Update at the end of every work session (newest entry on top). Only Member 1 edits this file.

## 2026-11-29

- **Done:**
  - Team review of everything on `main` (all 12 PRs merged; #11 merged during the review). `main` is
    green: ruff clean, 52 tests pass with 0 skipped, `pipeline --all --fake --keep-going` completes
    every stage except `importance` (Member 5, optional). No data, credentials or `.env` in git
    history; every committed table checked to be from a real-data run.
  - All 13 contract files confirmed in the shared folder, every one ending 2024-12
    (`portfolio_weights` 2024-11, correct). `LRREP_DATA_DIR` is not set by default: set it before
    any real run.
  - `docs/TEAM.md` filled in: names in First-Middle-Last form, members numbered alphabetically by
    first name. Emails deliberately left out (public repo). Three GitHub handles still unknown.
  - **Fixed: a `--fake` run overwrote the committed real tables and figures.** `save_table` and
    `figure_path` ignored the fake flag, so `make run-fake` rewrote `table2`, `table8`,
    `cashflow_news`, `figure1`, `figure4` and more with synthetic numbers; `make test` did the same
    to `table10`, `table10_post` and `comparison`. Fake runs and tests now write to `results/fake/`
    (gitignored). No member module changed.
- **Next:** renumber the duplicate DEVIATIONS rows 10/11; add a deviation row for the formation
  panel requiring `exret` at t+1 (my spec, `docs/members/member-6.md` line 34); full real run; draft
  report sections 2 and 3.
- **Blocked on:** nothing. Member 7's `table10`, `table10_post`, `comparison` and `table10_alphas.png`
  are the last missing outputs; every input they need is in the shared folder.
- **Files delivered to the shared folder:** none (integration only).
- **Decisions / deviations:** `sample.end` stays at 2024-12 for the presentation (CRSP ends 2024-12;
  characteristics reach 2025-12) -- proposed, not yet confirmed with Member 2.

## YYYY-MM-DD

- **Done:**
- **Next:**
- **Blocked on:**
- **Files delivered to the shared folder:** (name, rows, first-last month)
- **Decisions / deviations:** (also add them to docs/DEVIATIONS.md)
