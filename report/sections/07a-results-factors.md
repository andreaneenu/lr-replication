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
stocks a month); `results/tables/table2.csv` also reports the extension window through 2024-12 and
the post-paper window on its own, and covers ten factors where the paper's Table 2 reports five.

Monthly means and standard deviations in percent, Sharpe ratios annualized, ours against the paper's
Table 2 (1974-2021):

| | | Factor 1 | Factor 2 | Factor 3 | Factor 4 | Factor 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Mean | paper | 0.08 | 0.08 | -0.01 | 0.09 | -0.05 |
| | ours | 0.01 | 0.31 | -0.33 | 0.15 | -0.18 |
| t-statistic | paper | 0.35 | 0.75 | -0.17 | 0.99 | -0.55 |
| | ours (NW 12) | 0.06 | 2.08 | -1.99 | 1.23 | -1.30 |
| Std. dev | paper | 5.39 | 2.66 | 2.11 | 2.12 | 2.17 |
| | ours | 3.90 | 4.18 | 3.61 | 3.04 | 2.90 |
| Sharpe ratio | paper | 0.05 | 0.11 | -0.02 | 0.14 | -0.08 |
| | ours | 0.01 | 0.26 | -0.32 | 0.17 | -0.21 |

The paper's central claim for Section 2.3 survives: no latent factor earns a premium of the size APT
needs. Every sign matches the paper's, the first factor is almost exactly zero in both (0.05 against
our 0.01), and the fourth matches closely (0.14 against 0.17). Set against the market's 0.68% a
month over the same window, means of ±0.3% are economically negligible.

Two honest differences. Our exposure portfolios are more volatile than the paper's for factors 2-5
(standard deviations of 2.9-4.2 against 2.1-2.7) and less volatile for factor 1, which is what one
would expect from hedging with month-*t* SVD betas rather than the paper's forecast betas
(deviation #3). And where none of the paper's five t-statistics exceeds one in absolute value, two
of ours are marginally significant: factor 2 at +2.08 and factor 3 at -1.99. They point in opposite
directions, so they do not add up to a factor premium — and a positive *and* a negative mispriced
direction is harder to square with risk compensation than with noise in a 48-year sample — but we
should not claim, as the paper can, that every exposure portfolio is statistically indistinguishable
from zero. Ours are not quite.

Figure 4 makes the economic point visually: a dollar in any of the first five exposure portfolios
ends the sample at or below where it started, while a dollar in the market grows roughly thirty-fold.

Extending to 2024-12 barely moves the estimates (factor 1: 0.02, factor 4: 0.18). The 36 months
after the paper's sample are far too short to read anything into: Sharpe ratios across the first ten
factors range from -1.08 to +0.90 purely on three years of noise, and no t-statistic there reaches
two.

## 7.3 Fama-MacBeth: does the forecast survive controlling for betas? (Table 8) — Member 4

Each formation month *t* we regress the cross-section of month *t+1* excess returns on a constant
and the return forecast, then add the first 5 and all 50 latent betas as controls, and average the
slopes over time with Newey-West (12 lag) t-statistics. The main forecast is the random forest
(`mu_rf`), as in the paper; `results/tables/table8.csv` also reports LASSO and OLS.

| Specification (1974-2021, `mu_rf`) | Forecast slope | NW t | Avg R² | Stocks |
| --- | --- | --- | --- | --- |
| forecast only | 0.558 | 4.98 | 0.017 | 1,981 |
| forecast only, same stocks as below | 0.566 | 4.90 | 0.018 | 1,889 |
| forecast + 5 betas | 0.527 | 6.17 | 0.096 | 1,889 |
| forecast + 50 betas | 0.524 | 7.23 | 0.163 | 1,889 |

All three of the paper's findings hold. The slope is positive and well below one, so the forecasts
are directionally right but too large in magnitude. Adding the latent betas leaves the slope almost
unchanged, which says the predictability is not factor exposure in disguise. And the forecast
becomes *more* significant as betas are added, because the betas absorb cross-sectional return
variance that is noise from the forecast's point of view.

The second row exists to rule out an artefact. Stocks need all 50 betas to enter the beta
specifications, which drops about 5% of the stock-months (52,941 of 1,141,115), so the rise in the
t-statistic could in principle be a change in sample rather than a change in model. It is not:
holding the sample fixed at the stocks the beta specifications use, the forecast-only t-statistic is
4.90 rather than 4.98, so the sample accounts for -0.08 of a move from 4.90 to 7.23. The pattern
repeats for LASSO (slope 0.73 → 0.83) and OLS (0.38 → 0.45).

The extension is where the story changes: over 2022-01 to 2024-12 the `mu_rf` slope falls to 0.29
(t = 2.18) with no controls and to 0.12 (t = 1.54) with 50 betas. The intercept is slightly negative
in every post-paper specification (-0.0004 to -0.0081) but never significant (t between -0.05 and
-1.61), so it is the decay in the slope, not a negative intercept, that carries the result. Three
years is thin evidence, but it points the same way as the post-publication decay in Section 7c.
