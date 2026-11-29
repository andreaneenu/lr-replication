# Member 3 status

Update at the end of every work session (newest entry on top). Only Member 3 edits this file.

## 2026-11-28

- **Done:** real-data run on Member 2's `crsp_daily` / `crsp_monthly` 1965-2025 (identical to the 1965-2024
  files on every shared row). 1990-1994 slice first (60 months, 5 s), then the full sample (~3 min).
  Figure 1 committed (`results/figures/figure1.png`, average over 1974-2021).
- **Files delivered to the shared folder:**
  - `betas_svd.parquet`: 1,294,235 rows, 1965-12 to 2025-12 (721 months), beta_1..beta_100, median 1,784 stocks/month
  - `betas_svd_weekly.parquet`: 1,217,223 rows, 1967-01 to 2025-12 (708 months), median 1,722 stocks/month
  - `eigen.parquet`: 181,692 rows, 1965-12 to 2025-12
- **Comparison with the paper (for sections 07a / 07d):** average cumulative variance share 1974-2021 is
  22% / 29% / 33% / 54% / 72% at k = 1 / 5 / 10 / 50 / 100, versus about 8% / 10% / 20% / 47% / 67% in the
  paper's Figure 1. The first factor is much stronger in ours. Checked: not the risk-free rate (ret and exret
  give the same shares), and the first factor's share matches the average R² of stocks on the equal-weighted
  market (9% in 1985, 29% in 2015). Without the NYSE 20th-percentile size filter the shares drop toward the
  paper's (1985: 4.9% for k = 1), so the paper's figure looks like it used a broader universe than its caption
  says. Time pattern matches the paper's Figure 3 (low in the 1990s, high after 2008).
- **Caveat:** 2025 betas use Member 2's provisional 2025 universe (about 24% more stocks per month than 2024;
  DEVIATIONS row 7). Rerun if that mapping changes. 1965-2024 betas are unaffected.
- **Next:** betas paragraph for section 6, weekly-betas part of 08d, Figure 1 slide; optional Figure 3.
- **Blocked on:** nothing.

## 2026-11-23

- **Done:** `betas_for_month`, `compute_betas`, `figure1`, `compute_betas_weekly` implemented in
  `src/lrrep/betas/svd.py`. `python -m lrrep.pipeline --stage betas --fake` runs (~4 s) and writes
  `betas_svd`, `eigen`, `betas_svd_weekly`, Figure 1. 4 tests pass (shapes/signs, contract + no look-ahead
  for daily and weekly betas, missing-row vs NaN invariance). DEVIATIONS row 5 filled in.
- **Next:** run on the real 1990-1994 slice once `crsp_daily` / `crsp_monthly` are in the shared folder,
  check Figure 1 against the paper (~10% at k = 5, ~50% at k = 50), then the full sample.
- **Blocked on:** real `crsp_daily` and `crsp_monthly` from Member 2 (Elisabetta). Fake data meanwhile.
- **Files delivered to the shared folder:** none yet.
- **Decisions / deviations:** missing days -> 0 after demeaning (row 5). Weekly betas use Thu-Wed weeks,
  the last week cut at month-end t, min 99 of 104 weeks (row 5).
