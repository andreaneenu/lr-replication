# Member 7 status

Update at the end of every work session (newest entry on top). Only Member 7 edits this file.

## 2026-11-30 (later)

- **Done:** real-data run of `alphas` and `comparison`. Committed `table10.csv` (1974-01..2021-12, SY to
  2016-12), `table10_post.csv` (2020-06..2024-12, 55 months), `comparison.csv` (65/65 numbers filled),
  `table10_alphas.png`. Hedged alpha 0.71–0.83%/mo under every model (paper 0.72–0.92); UMD the only
  standard factor loaded on (0.60 / 0.10 vs paper 0.58 / 0.07). Report 08b written, 07d §7.4.3 filled,
  deck slides 9–10 and conclusion filled. Fixed `comparison` Figure 1 rows to average 1974–2021 only.
- **Next:** timed 12-minute rehearsal; final report edits by 12/12.
- **Blocked on:** nothing.
- **Files delivered:** result tables and figure above (in git).
- **Decisions / deviations:** DEVIATIONS row 17: our t-stats are Newey-West (12 lags), the paper's
  appear to be OLS; with OLS errors ours are 13.1 / 12.3 vs the paper's 14.1 / 13.0.

## 2026-11-30

- **Done:** slide deck has real numbers from every other member's results (Table 6, Figure 1, Figure 7,
  Table 2, post-publication, costs, cash-flow news, data, flow chart), 12 slides with speaker notes and
  presenters; report section 07d drafted with real Table 6 / Figure 1 / Table 2 comparisons.
- **Next:** with real `portfolios` and `eigen` in `LRREP_DATA_DIR`, run
  `python -m lrrep.pipeline --stage alphas --stage comparison`; commit `table10.csv`, `table10_post.csv`,
  `comparison.csv`, `table10_alphas.png`; fill 07d §7.4.3, 08b and deck slides 9–10; timed rehearsal.
- **Blocked on:** nothing on the team side. The shared OneDrive folder is not synced on my machine yet,
  so `portfolios.parquet` and `eigen.parquet` are not available locally.
- **Files delivered to the shared folder:** see 2026-11-23 entry.
- **Decisions / deviations:** none new.

## 2026-11-23

- **Done:**
  - `external_factors.py`: `download_raw`, `load_ff`, `load_q5`, `load_sy`, `build_factors`. Real
    `factors_ext` built locally from public downloads (checked: mkt_rf 1974–2021 mean 0.678%/mo vs paper 0.68).
  - `alphas.py`: `table10` (CAPM, FF3, FF5+UMD, q5, SY; alpha %/mo, NW t, loadings, R², adj. R²),
    `table10_post_publication`, `figure_alphas` (slide figure with the paper's alphas as markers).
  - `comparison.py`: `comparison_table` with paper Table 6, Tables 10–11 and Figure 1 values; missing
    inputs show NaN and a note naming the owner.
  - Tests (8) in `tests/test_member_7.py`; slide skeleton `slides/deck.md`; report drafts 07d and 08b;
    DEVIATIONS row 8.
- **Next:** upload raw factor files and `factors_ext.parquet` to the shared folder; when Member 6 delivers
  real `portfolios`, run `--stage alphas --stage comparison` on real data and commit `table10.csv`,
  `table10_post.csv`, `comparison.csv`, `table10_alphas.png`; fill the TODOs in 07d/08b; collect slide
  content from each member; timed rehearsal.
- **Blocked on:** real `portfolios` (Member 6) for Table 10; `table6.csv` (Member 6) and `eigen` (Member 3)
  for the comparison table.
- **Files delivered to the shared folder:** `factors_ext` built locally (765 rows, 1963-01..2026-09;
  FF to 2026-09, q5 to 2025-12, SY to 2016-12), not yet uploaded.
- **Decisions / deviations:** SY model uses FF SMB (DEVIATIONS row 8). SY ends 2016-12, as in the paper.
  `table10_post` includes ls_main as well as bn_main for contrast.
