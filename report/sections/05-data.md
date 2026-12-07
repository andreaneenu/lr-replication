# 5. Data Sources and Summary Statistics

## 5.1 Data Sources and Sample Period

Our analysis uses daily and monthly U.S. equity returns obtained from the Center for Research in Security Prices (CRSP), accessed through Wharton Research Data Services (WRDS). We use the CRSP CIZ monthly (`msf_v2`) and daily (`dsf_v2`) stock files, supplemented with historical security classifications from the legacy CRSP `msenames` table. Market excess returns and risk-free rates are obtained from the Kenneth R. French Data Library.

The available CRSP sample spans January 1965 through December 2024, providing 60 years of historical observations. The original replication period follows the paper's sample, ending in December 2021. The additional historical observations support the estimation of rolling factor exposures and the evaluation of the methodology beyond the paper's original sample.

The monthly dataset contains **4,671,509 stock-month observations** across 38,153 unique securities, while the daily dataset contains **47,897,659 stock-day observations**. The investment-universe selection criteria identify 1,349,751 eligible stock-month observations.

## 5.2 Investment Universe Construction

We construct the investment universe following the paper's eligibility criteria. Securities must satisfy the following conditions at the end of each month:

1. The security is an ordinary common share, identified by historical CRSP share codes 10 or 11.
2. The security trades on the NYSE, AMEX, or Nasdaq, corresponding to historical exchange codes 1, 2, or 3.
3. Its market capitalization is at least the 20th percentile of the NYSE reference distribution for that month.

The size threshold is recalculated monthly using contemporaneously available information. Market capitalization is expressed in millions of U.S. dollars.

Historical share and exchange classifications are matched to monthly observations using their effective validity dates. This avoids assigning a security a classification from a different historical period.

We retain observations outside the eligible universe, marking them with `in_universe = False`, rather than deleting them from the underlying monthly panel.

The resulting investment universe contains approximately **1,875 stocks per month**, ranging from 1,056 to 3,197 stocks across the sample.

## 5.3 Return Construction and Data Cleaning

Monthly CRSP CIZ total returns are used directly. Unlike the legacy CRSP format, the CIZ total-return field incorporates the applicable delisting-return methodology, so separate legacy delisting returns are not compounded again.

Monthly excess returns are calculated by subtracting the contemporaneous risk-free rate from the stock's monthly total return. Daily excess returns are constructed analogously using daily risk-free rates.

Missing stock returns are not replaced with artificial values. In the monthly dataset, missing returns are retained as missing observations. For the daily dataset, observations without valid stock returns are excluded from the processed return panel.

Historical security classifications are matched using the validity periods of the legacy CRSP records. Of the monthly observations, 25,746 could not be assigned valid historical classifications and are excluded from the eligible universe while remaining in the underlying dataset.

Among the 1,349,751 eligible stock-month observations, 286 have missing monthly returns. These observations are preserved rather than imputed.

The processed daily dataset contains no missing returns, risk-free rates, or excess returns. Daily excess-return calculations were also checked for numerical consistency.

## 5.4 Summary Statistics

Table 5.1 reports descriptive statistics by decade for the eligible investment universe. The table summarizes the number of eligible stocks per month, cross-sectional excess-return statistics, market capitalization, and total eligible stock-month observations.

**Table 5.1. Summary Statistics of the CRSP Investment Universe, 1965–2024**

| Decade | Avg. stocks/month | Min. stocks | Max. stocks | Mean excess return (%) | SD excess return (%) | Median market cap ($m) |
|---|---:|---:|---:|---:|---:|---:|
| 1965–1969 | 1,109 | 1,056 | 1,181 | 1.09 | 9.78 | 153.75 |
| 1970s | 1,577 | 1,159 | 1,844 | 0.86 | 11.47 | 132.42 |
| 1980s | 1,817 | 1,684 | 1,963 | 1.38 | 11.20 | 300.93 |
| 1990s | 2,366 | 1,851 | 3,030 | 2.04 | 14.28 | 587.82 |
| 2000s | 2,059 | 1,768 | 3,197 | 1.45 | 16.94 | 1,372.03 |
| 2010s | 1,826 | 1,733 | 1,965 | 1.64 | 12.04 | 2,546.77 |
| 2020–2024 | 2,095 | 1,853 | 2,354 | 1.57 | 17.80 | 3,287.86 |

*Notes:* Returns are monthly decimal returns converted to percentages for presentation. Mean and standard deviation are calculated over eligible stock-month observations with available excess returns. Market capitalization is measured in millions of nominal U.S. dollars. The first and last decades contain five years each. The table describes the full CRSP panel we built; no result in this report uses data before January 1974. Observations from 1965 to 1973 serve only as the warm-up required by the rolling beta windows and the forecasting models.

The number of eligible securities increases substantially between the 1960s and 1990s, reaching an average of approximately 2,366 stocks per month during the 1990s. The universe subsequently contracts during the 2000s and 2010s before expanding again in the early 2020s.

Median market capitalization increases considerably over the sample, reflecting changes in the size composition of the eligible universe and the nominal valuation of publicly traded companies.

The standard deviation of individual stock excess returns is particularly elevated during the 2000s and the 2020–2024 period. These statistics describe the distribution of individual stock-month observations rather than the volatility of an aggregate market portfolio.

The evolution of the eligible investment universe is shown below.

![Eligible investment universe, 1965-2024](../results/figures/universe.png)

## 5.5 Data Validation and Limitations

The monthly dataset was validated against the project's shared file contract, including required variables, data types, unique security-month keys, and calendar month-end dates.

Additional screening identified 31 monthly returns exceeding 1,000%, of which five belong to the eligible investment universe. The daily dataset contains two returns exceeding the same threshold. No returns below −100% were identified. These observations were retained rather than automatically winsorized or removed, pending source-level verification.

A daily-history screening identified 496 within-year intervals longer than ten calendar days, with a maximum interval of 334 days. Such gaps may reflect trading suspensions, interruptions in trading, or source-data coverage. They are not automatically interpreted as errors.

The daily dataset was processed and validated in annual batches to reduce memory requirements. The available checks found no missing processed daily returns or inconsistencies in excess-return calculations. A full global duplicate-key check across all daily observations remains an additional verification item.

The main replication sample uses historical CRSP classifications through December 2024. Although a separate 2025 extension was constructed, it uses CIZ-native classification proxies and is excluded from the team's frozen official sample to preserve comparability.

Quarterly earnings-announcement dates are obtained from Compustat. Because direct access to the CRSP–Compustat Merged linking tables was unavailable, the project uses a CUSIP-based matching procedure to associate Compustat announcements with CRSP securities. This alternative introduces potential coverage limitations, particularly for companies whose identifiers changed historically. The methodology and its implications are documented in the project's deviations register.

## 5.6 Characteristics

The return forecasts of Section 6 are built from the Chen-Zimmermann open-source signed predictors
(October 2026 release), supplemented with Size and short-term reversal rebuilt from `crsp_monthly`
because they are not in the public file. The signals are already lagged at source, so a value dated
month *t* is known at the end of *t*.

**Which signals enter.** We apply the paper's coverage rule rather than a fixed list: a signal is
admitted to a training window only if it is at least 90% non-missing across that window's sixty
months. That admits between 55 and 115 signals depending on the window, and 115 qualify at some
point in the sample. The rule is applied per window rather than once globally, so a signal that only
becomes well populated in the 1990s contributes from then on instead of being dropped outright.

**Standardization.** Within each month every admitted signal is ranked across stocks and mapped to
the interval [-1, 1]; missing values are set to 0, the median rank. Ranking rather than
standardizing by standard deviations makes the forecasts insensitive to outliers in the raw signals,
which matters for the linear models and is irrelevant to the random forest.

**Coverage over time.** Signal availability improves markedly across the sample. The average share
of qualifying signals present for a stock in a given month rises from 46% in the late 1960s to 72%
in the 2010s:

| Decade | 1960s | 1970s | 1980s | 1990s | 2000s | 2010s | 2020s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Share of signals present | 46% | 54% | 62% | 64% | 70% | 72% | 69% |

Coverage for ten well-known predictors, over the full sample, gives a sense of the spread:

| Signal | Size | IdioVol3F | Mom12m | ShareIss1Y | AssetGrowth | Accruals | BM | EP | GP | OperProf |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Coverage | 1.00 | 1.00 | 0.95 | 0.92 | 0.86 | 0.85 | 0.80 | 0.79 | 0.76 | 0.63 |

Two of these, gross profitability and operating profitability, never reach the 90% threshold in any
window and so never enter the forecasts. Full per-signal statistics are in
`results/tables/summary_chars.csv` and `summary_chars_coverage.csv`; the construction choices are
deviations 2, 10 and 11 in Appendix A.
