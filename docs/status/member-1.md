# Member 1 status

Update at the end of every work session (newest entry on top). Only Member 1 edits this file.

## 2026-11-30 (evening)

- **Done:**
  - PR #20 merged, so **all 21 result tables and figures now exist from real-data runs**. The
    analysis is complete; what remains is writing.
  - Section 2's Table 10 placeholder replaced with the real finding: no standard factor model
    explains the hedged return (alpha 0.71-0.83%/mo under five models, adjusted R-squared never
    above 0.09). Checked against `table10.csv`.
  - **Corrected a paper number that was wrong in three places.** Member 4 found that the paper's
    Table 2 Sharpe for factor 1 is 0.05, not 0.08; 0.08 is its MEAN. Verified without the PDF by
    checking that the paper's own Table 2 reconciles (Sharpe = mean/sd x sqrt(12)) for all five
    factors as Member 4 transcribed them. Fixed `docs/PAPER_NOTES.md` (the source), the Member 4
    brief, and the comparison table in section 07d. Left `src/lrrep/betas/svd.py` alone: its
    `paper = {1: 0.08, ...}` is the Figure 1 VARIANCE SHARE, a different 0.08.
  - Fixed section 7.4.4, which measured the post-publication fall against the 1974-2020 average of
    1.90 instead of the 0.41 the strategy earned in 2000-2021. Against the right baseline the
    post-publication figure is slightly higher, so there is no publication effect to claim.
  - STATE.md: 20 of 21 PRs merged, 21 of 21 results, analysis complete.
- **Next:** conclusion (09), appendix (10), code appendix, assembly. The report's critical path is
  now Member 6's sections 07b, 07c and 08a.
- **Blocked on:** nothing.
- **Decisions / deviations:** none new.

## 2026-11-30 (later)

- **Done:**
  - `docs/TEAM.md` is complete: the last three GitHub handles came from the repo's collaborator list
    (@ElisabettaMelacini, @sidsince95, @SriyaNelluri). No placeholders left.
  - Merged `main` into `m1/report-intro` after PRs #17, #19 and #21 landed, and re-checked every
    number in report sections 2 and 3 against the updated tables: 23 of 23 still correct, none broken.
  - Section 2 corrected where Member 4's PR #21 changed the picture. Table 2 now carries Newey-West
    t-statistics, and factors 2 and 3 are marginally significant (+2.08, -1.99), so "economically
    indistinguishable from zero" became a more precise sentence that matches Member 4's section 7.2.
    Section 2's Table 8 claim is also stronger now: #21 added a 50-beta-sample spec showing the
    t-statistic rise to 7.23 is the betas, not the sample (forecast-only on the same stocks is 4.90).
  - `docs/STATE.md` refreshed: 19 of 21 PRs merged, 11 of 16 report sections drafted, about 85%
    overall. Members 2 and 3 marked delivered; Member 7's section rewritten around her open PR #20.
  - Reviewed PRs #19 and #20. #19 merged after I applied four review fixes on Elisabetta's behalf.
    #20 has one requested change: section 7.4.4 reads the post-publication fall off the wrong
    baseline.
- **Next:** the alpha sentence in section 2 once #20 merges; conclusion (09) and appendix (10); the
  code appendix; assembly.
- **Blocked on:** nothing. Section 2's alpha sentence waits on #20.
- **Decisions / deviations:** none new.

## 2026-11-30

- **Done:**
  - Report sections 1 (cover), 2 (introduction) and 3 (objectives) drafted. The introduction states
    the extension explicitly, as REQUIREMENTS.md demands, and summarises what we found.
  - Every number quoted in sections 2 and 3 checked against `results/tables/` with a script: 25 of
    25 match. The one unverifiable claim (that we reproduce Table 10) is marked with a draft note,
    because Member 7 has not delivered it yet.
  - Added a framing note to `docs/STATE.md`: the post-publication Sharpe (0.58 over 55 months) is
    HIGHER than 2000-2021 (0.41), so the decay cannot be attributed to publication. It happened
    around 2000. Members 6 and 7 need this before they write 07c, 08a and the extension slide.
  - Cover page uses the team's own ordering (Siddhartha 5, Snehal 6), matching TEAM.md.
- **Next:** full real run once Member 7 has delivered `table10`/`comparison`, so I am not racing her
  for the same four files; then the alpha sentence in section 2, the code appendix, and assembly.
- **Blocked on:** nothing of mine. Section 2's alpha sentence waits on Member 7.
- **Files delivered to the shared folder:** none (report only).
- **Decisions / deviations:** none new. `sample.end` stays 2024-12.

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
    **Corrected afterwards:** I had Members 5 and 6 the wrong way round. Sorting on "Sri" put
    Siddhartha at 6, but the team sorted on "Siddhartha", so he is 5 and Snehal is 6. The repo
    agrees: `docs/status/member-5.md` and `forecast/` are Siddhartha's, `docs/status/member-6.md`
    and `main_portfolios.py`/`costs.py` are Snehal's.
  - **Fixed: a `--fake` run overwrote the committed real tables and figures.** `save_table` and
    `figure_path` ignored the fake flag, so `make run-fake` rewrote `table2`, `table8`,
    `cashflow_news`, `figure1`, `figure4` and more with synthetic numbers; `make test` did the same
    to `table10`, `table10_post` and `comparison`. Fake runs and tests now write to `results/fake/`
    (gitignored). No member module changed.
  - `docs/DEVIATIONS.md` renumbered and sorted: Members 4 and 5 had both claimed rows 10 and 11.
    Member 5 keeps 10-11 (their status file cites those numbers); Member 4's 10/11/12 became
    12/13/14 and Member 6's 13 became 15. Rows 1-9 are untouched, so the two references in the
    report (section 08b "row 8", section 08c "deviation #9") still point at the right rows.
    Member 4's status file needs three fixes, and one of them is mine: its "#8" (mu_rf) and "#10"
    (blocked builds) were already wrong before this change -- their own rebase renumbered the rows
    without updating the prose -- but "my DEVIATIONS rows renumbered to 10-12" was correct until I
    moved them. The collision forced a choice: Members 4 and 5 both cite 10/11, so one status file
    had to go stale either way.
  - New deviation row 16, and it is mine, not Member 6's: `formation_panel` requires a non-missing
    `exret` at t+1, so a stock in its final CRSP month is never held. That is what
    `docs/members/member-6.md` line 34 told Member 6 to build. Measured on the real panel rather
    than left as a worry: 830 of 1,160,408 candidate stock-months dropped (0.072%), per-month mean
    0.069%, max 0.434% (1998-12), 209 of 611 months drop none. Too small to explain any of the gap
    to the paper's Sharpe.
- **Next:** full real run (it also produces Member 7's four missing outputs); draft report
  sections 2 and 3.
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
