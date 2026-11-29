# Member 5 status

Update at the end of every work session (newest entry on top). Only Member 5 edits this file.

## 2026-11-28

- **Done:**
  - `forecast/characteristics.py`: reads the Chen-Zimmermann signed predictors (Oct 2026 release) for universe stock-months 1965-01..2024-12, adds Size and STreversal from CRSP, keeps the 115 signals that reach 90% coverage in some 60-month window, ranks each to [-1, 1] per month. Writes `chars_clean`, `summary_chars`, `summary_chars_coverage`.
  - `forecast/models.py`: OLS, LASSO (alpha by TimeSeriesSplit CV), random forest (500 trees, depth 5); yearly retraining on the trailing 60 months; per-window 90% coverage rule; training targets winsorized 1/99% per month; RF on cross-sectionally demeaned targets; saves after each model; per-year cache. Writes `mu_hat`, `forecast_quality`.
  - `forecast/flowchart.py`: `results/figures/pipeline_flow.png` (slide 3).
  - Forecast quality, formation months 1973-12..2024-11 (612): top-minus-bottom decile spread OLS 1.27%/mo (t = 6.3), LASSO 1.08%/mo (t = 6.4), RF 1.29%/mo (t = 5.4).
- **Next:** rerun on the 1965-2025 CRSP files if the sample end moves to 2025-12; slide 3 text to Member 7.
- **Blocked on:** nothing.
- **Files delivered to the shared folder:**
  - `mu_hat.parquet`: 1,349,751 rows (forecasts from 1970-01), formation months 1965-01..2024-12; mu_ols, mu_lasso, mu_rf.
- **Decisions / deviations:** DEVIATIONS rows 1, 2, 10, 11. Chen-Zimmermann data are complete through 2025-12; rows after that in the file are carried-forward leftovers and are dropped.

## YYYY-MM-DD

- **Done:**
- **Next:**
- **Blocked on:**
- **Files delivered to the shared folder:** (name, rows, first-last month)
- **Decisions / deviations:** (also add them to docs/DEVIATIONS.md)
