# 7. Results: Figure 1, Table 2, Table 8

_Owner: Member 3, 4. Draft by day 6; final by 12/12._

## 7.1 How much do the latent factors explain? (Figure 1) — Member 3

![Figure 1](../results/figures/figure1.png)

Figure 1 averages, over the 576 months from 1974 to 2021, the cumulative share of daily return
variance explained by the first *k* factors from Section 6.1.

| k | 1 | 5 | 10 | 50 | 100 |
| --- | --- | --- | --- | --- | --- |
| Ours (%) | 21.7 | 28.8 | 33.0 | 54.3 | 72.2 |
| Paper (%, read off its Figure 1) | ≈ 8 | ≈ 10 | | ≈ 47 | ≈ 67 |

**The main point replicates.** The cross-section of individual stock returns is high-dimensional: we
need 41 factors to explain half the variance, the paper about 50, and 100 factors still leave over a
quarter unexplained. A test of the APT therefore has to hedge dozens of factors, not the three to six
of standard factor models. That is why the main hedged portfolio neutralizes 50.

**Surprise: our first factor is much stronger.** It explains 22% of variance on average, against about
8% in the paper. We checked that this is not an error:

- It is not the risk-free rate: raw and excess returns give identical shares.
- It matches a direct measure. Regressing each stock on the equal-weighted average of the stocks gives
  an average R² of 9.2% for the window ending 1985-12 and 28.7% for 2015-12, against first-factor shares
  of 9.8% and 27.7%. So our first factor is as strong as the stocks' actual co-movement.
- It depends on the universe. Repeating the SVD on every stock with enough data, without the NYSE
  20th-percentile size filter, drops the first-factor share to 4.9% in 1985 (k = 10: 12.3%; k = 50:
  37.1%), close to the paper. Small stocks carry far more idiosyncratic noise, which lowers the share
  any common factor can explain.

So the paper's Figure 1 looks like it was computed on a broader universe than its caption (which
says stocks below the NYSE 20th percentile are omitted) describes. This does not affect the hedged
portfolio, which uses betas from our filtered universe throughout.

**The factors matter more after 2000.** The first factor's share averages 14.0% in 1974-1999 and 30.8%
in 2000-2021, and the first ten factors' share rises from 23.1% to 44.7%. It peaks in crises: 26% in the
year to 1987-12, 46% to 2008-12 and 44% to 2020-04. The paper's Figure 3 shows the same pattern at a
lower level. This bears on the post-2000 drop in the hedged portfolio's Sharpe ratio (Section 7b):
the hedged portfolio's volatility barely moves (1.32% to 1.41% a month), even though far more of each
stock's risk is common after 2000. The hedge keeps working; it is the average return that falls (1.33%
to 0.17% a month), which points to weaker predictability rather than a failing hedge.

## 7.2 Are the latent factors priced? (Table 2, Figure 4) — Member 4

Each month we form zero-cost pure-play portfolios that carry a beta of one on latent factor *k* and
zero on all other K = 50 factors (paper eqs. 15-18, equal weighting), using the month-*t* SVD betas
and the month-*t+1* excess return. The sample is 1974-01 to 2021-12 (576 months, on average 1,889
stocks a month in the regression universe); `results/tables/table2.csv` also reports the extension
window through 2024-12 and the post-paper window on its own.

Annualized Sharpe ratios, first ten factors (1974-2021):

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sharpe | 0.01 | 0.26 | -0.32 | 0.17 | -0.21 | -0.04 | -0.07 | -0.09 | -0.05 | -0.12 |
| Mean (%/mo) | 0.01 | 0.31 | -0.33 | 0.15 | -0.18 | -0.03 | -0.04 | -0.05 | -0.02 | -0.05 |

This replicates the paper's central point for Section 2.3: exposure to the common latent factors is
essentially unrewarded. The paper quotes 0.08 for the first factor and 0.14 for the fourth; we get
0.01 and 0.17. Factors 2 and 3 carry larger absolute Sharpe ratios than anything in the paper's
table (+0.26 and -0.32), but with opposite signs, so they do not describe a positive factor premium
either — and the mean monthly returns behind them (±0.3%) are small next to the market's 0.68%.
Figure 4 makes the same point visually: a dollar in any of the first five exposure portfolios ends
the sample at or below where it started, while a dollar in the market grows roughly thirty-fold.

Extending to 2024-12 barely moves the estimates (factor 1: 0.02, factor 4: 0.18). The 36 months
after the paper's sample are far too short to read anything into: individual Sharpe ratios there
range from -1.09 to +1.05 purely on three years of noise.

## 7.3 Fama-MacBeth: does the forecast survive controlling for betas? (Table 8) — Member 4

Each formation month *t* we regress the cross-section of month *t+1* excess returns on a constant
and the return forecast, then add the first 5 and all 50 latent betas as controls, and average the
slopes over time with Newey-West (12 lag) t-statistics. The main forecast is the random forest
(`mu_rf`), as in the paper; `results/tables/table8.csv` also reports LASSO and OLS.

| Specification (1974-2021, `mu_rf`) | Forecast slope | NW t | Avg R² |
| --- | --- | --- | --- |
| forecast only | 0.56 | 4.98 | 0.017 |
| forecast + 5 betas | 0.53 | 6.17 | 0.096 |
| forecast + 50 betas | 0.52 | 7.23 | 0.163 |

All three of the paper's findings hold. The slope is positive and well below one, so the forecasts
are directionally right but too large in magnitude. Adding the latent betas leaves the slope almost
unchanged, which says the predictability is not factor exposure in disguise. And the forecast
becomes *more* significant as betas are added (t rises from 5.0 to 7.2), because the betas absorb
cross-sectional return variance that is noise from the forecast's point of view. The pattern repeats
for LASSO (0.73 → 0.83) and OLS (0.38 → 0.45).

The extension is where the story changes: over 2022-01 to 2024-12 the `mu_rf` slope falls to 0.29
(t = 2.18) with no controls and to 0.12 (t = 1.54) with 50 betas, and the intercept turns negative.
Three years is thin evidence, but it points the same way as the post-publication decay in
Section 7c rather than against it.
