# Member 6 status

Update at the end of every work session (newest entry on top). Only Member 6 edits this file.

## 2026-11-29

- **Done:** Full real-data run, 1974-01..2024-12 (612 months), main forecast `mu_rf`, hedged K = 50. Committed
  `table6.csv`, `table6_events.csv`, `table6_weekly.csv`, `costs.csv`, Figures 6-9 (run first on a 1990-94 slice).
  - 1974-2021 annualized Sharpe: mkt 0.52 / ls_main 0.69 / bn_main 1.86 (paper 0.52 / 0.84 / 2.31).
  - 1974-99: ls 1.86, bn 3.47. 2000-21: ls 0.05, bn 0.41. So the gap to the paper comes almost entirely after 2000.
  - Post-publication (2020-06 on, 55 months): ls -0.02, bn 0.58.
  - bn_main market beta -0.03 (NW t -1.9), alpha 0.82%/month (t 9.0).
  - Sharpe vs K (RF): 1.57 / 1.75 / 1.86 / 1.86 / 1.74 for K = 5/10/25/50/100. OLS forecasts give 2.65 at K = 50.
  - Weekly-beta bn 1.68; quarterly bn 1.14.
  - Costs (1974-2024): monthly turnover ls 0.94, bn 1.05. Break-even ls 52 bp, bn 37 bp; quarterly books 63 bp / 57 bp.
  - Found that `mu_lasso` is the same for every stock in 276 of 660 months (all of 1970, 1977, 1985, and 2004-2024
    except 2005), so the Lasso rows mean little after 2004. To flag to Member 5. `mu_hat` is non-NaN from 1970-01.
- **Next:** Deliver `portfolios.parquet` and `portfolio_weights.parquet` to the shared folder for Members 4 and 7;
  report sections 07b/07c/08a/08d; slides.
- **Blocked on:** none.
- **Files delivered to the shared folder:** none yet (`portfolios`: 612 rows, 1974-01..2024-12; `portfolio_weights` ready locally).
- **Decisions / deviations:** rows 3-4 now done; new row 10 on the Sharpe gap vs the paper.

## 2026-11-24

- **Done:** On fake data: `portfolio_returns`, `main_weights`, `build_portfolios` (ls/bn per model and K, weekly-beta and
  quarterly books), `table6`, `table6_events`, `table6_weekly`, Figures 6-9; `costs.py` (drift-adjusted turnover,
  returns after 5-50 bp, break-even cost, monthly and quarterly). Tests: constraints, realization-month timing,
  look-ahead, turnover bounds. On fake data hedging cuts volatility ~60% (3.96% -> 1.57%/month) and roughly triples the Sharpe.
- **Next:** Run on the real 1990-1994 slice once crsp_monthly, betas_svd and mu_hat (OLS) are in the shared folder;
  then full sample, deliver `portfolios` and `portfolio_weights` to Members 4 and 7.
- **Blocked on:** real `crsp_monthly`/`market` (Member 2), `betas_svd` (Member 3), `mu_hat` (Member 5). Fake data meanwhile.
- **Files delivered to the shared folder:** none yet.
- **Decisions / deviations:** equal weighting (Omega = I); turnover indexed by realization month, first month excluded;
  quarterly books formed at calendar quarter-ends and held buy-and-hold 3 months. K > available betas is skipped.

## YYYY-MM-DD

- **Done:**
- **Next:**
- **Blocked on:**
- **Files delivered to the shared folder:** (name, rows, first-last month)
- **Decisions / deviations:** (also add them to docs/DEVIATIONS.md)
