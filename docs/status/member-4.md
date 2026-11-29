# Member 4 status

Update at the end of every work session (newest entry on top). Only Member 4 edits this file.

## 2026-11-29 (later)

- **Done:** Member 6 delivered `portfolio_weights`, so the cash-flow news test is finished.
  `cashflow_news.csv` written with the same three windows as Tables 2 and 8. Headline (1974-2021):
  the hedged portfolio earns 9.3% of its return on the 3.3% of trading days that are earnings
  announcement days -- 2.8x an even spread, announcement-day mean 0.069%/month at NW t = 5.15. The
  unhedged portfolio is a touch less concentrated at 2.6x. Over 2022-2024 the announcement-day
  return turns negative (-0.17%/month, t = -2.10). Report section 08c written up. Total hedged
  return of 0.74%/month over the paper window is a reasonable match to the paper's 0.93%.
- **Next:** My 1-2 slides (Table 2: factors are not priced; cash-flow news: 2.8x concentration).
- **Blocked on:** nothing.
- **Files delivered to the shared folder:** `factor_portfolios.parquet`, 708 rows, 1966-01..2024-12.
- **Notes:** Rebased onto the team main; my DEVIATIONS rows renumbered to 10-12 because Members 2
  and 7 had taken 8 and 9. Section 08c now attributes the thin announcement coverage mainly to the
  CUSIP link in Member 2's deviation #9 (53% of announcements link), not just to Compustat's own
  coverage. My run used Member 3's 1965-2025 `betas_svd`; Member 3 records that it equals the
  1965-2024 rerun exactly on the overlap, and my formation months stop at 2024-11 anyway because
  that is the last month with a t+1 return, so Table 2 and Table 8 are unaffected.
- **Decisions / deviations:** `cashflow_news.csv` reports the paper window first, then the extension
  and post-paper windows, to match `table2.csv` and `table8.csv`. The share-of-return column is not
  meaningful in the post-paper panel because the announcement-day mean is negative; noted in 08c.

## 2026-11-29

- **Done:** Real-data run of both my stages. `factor_portfolios` built for 1966-01..2024-12 (708
  months, K = 50 constraints) and delivered; `table2.csv` (paper window + extension + post-paper
  panels), `table2_events.csv`, `figure4.png`, `table8.csv` (3 forecast models x 3 specs on the
  paper window, main model on the extension windows) all regenerated from real data. Table 2
  replicates the paper's point: Sharpe 0.01 for factor 1 and 0.17 for factor 4 against the paper's
  0.08 and 0.14, and no factor premium anywhere in the first ten. Table 8 replicates all three of
  the paper's findings: slope positive and below one (0.56), nearly unchanged when betas are added
  (0.52), and MORE significant with them (NW t 4.98 -> 7.23). Cash-flow news: the announcement-day
  flagging now runs on the real 47.9 m-row daily file (2.8% of stock-days in the +/-1 window; 4.2%
  by the 2020s). Report sections 07a and 08c drafted. 9 tests pass, lint clean.
- **Next:** Run `cashflow_news` the moment Member 6 delivers `portfolio_weights` (about a minute of
  compute), then fill in the result in 08c. Slides after that.
- **Blocked on:** `portfolio_weights.parquet` (Member 6) -- the only input of mine still missing.
  Everything else (betas_svd, crsp_monthly, crsp_daily, earnings_dates, mu_hat, market) is in.
- **Files delivered to the shared folder:** `factor_portfolios.parquet`, 708 rows, 1966-01..2024-12.
- **Decisions / deviations:** Table 8 main model switched from `mu_ols` to `mu_rf` now that the
  random forest is populated (DEVIATIONS #8, supersedes the 11-23 note). Table 2 and Table 8 are
  computed per formation-month block and the daily file is streamed, because the real inputs do not
  fit in memory in one piece -- asserted identical to the single-pass build (DEVIATIONS #10).
  Compustat `rdq` coverage caveat recorded as DEVIATIONS #9. Fixed two bugs the real data exposed:
  `build_factor_portfolios` raised `KeyError` instead of returning an empty frame when betas run
  ahead of CRSP (they do, by a year), and the unit tests were overwriting the committed
  `results/tables/table8.csv`.

## 2026-11-23

- **Done:** Code for factor-exposure portfolios (Table 2, table2_events, Figure 4), Fama-MacBeth (Table 8) and the cash-flow news test written; 6 tests pass on fake data.
- **Next:** Run on real data once betas_svd (M3), mu_hat (M5), portfolio_weights (M6), crsp/earnings_dates (M2) are in the shared folder.
- **Blocked on:** Real input files (none yet).
- **Files delivered to the shared folder:** none yet (factor_portfolios after real betas arrive).
- **Decisions / deviations:** Table 8 main model = mu_ols until mu_rf is ready; Table 8 reports const, mu slope, avg R2 (not individual beta slopes).

## YYYY-MM-DD

- **Done:**
- **Next:**
- **Blocked on:**
- **Files delivered to the shared folder:** (name, rows, first-last month)
- **Decisions / deviations:** (also add them to docs/DEVIATIONS.md)
