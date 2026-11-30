# 8. Weekly-return betas, quarterly rebalancing

_Owner: Member 3, 6. Draft by day 6; final by 12/12._

## 8d.1 Betas from weekly returns — Member 3

Our betas come from daily returns. Daily data give many observations, but can distort betas: thinly
traded stocks react to market news a day late, so their daily co-movement understates their true
exposure. The paper varies the length of its estimation window and reports similar results (its
footnote 7). We vary the frequency instead.

**Construction.** At each month-end *t* we compound daily returns and the risk-free rate into weekly
returns (Thursday to Wednesday), take the last 104 weeks up to *t*, and run the same SVD and
normalization as Section 6.1. The last week is cut at *t*, so it may be partial, but it never uses data
after *t*. A stock needs at least 99 of the 104 weeks, the same 95% coverage as the daily rule. That
gives a median of 1,728 stocks a month over 1974-2021. The weekly and daily betas are close but not
identical: the cross-sectional correlation of the first beta is 0.85 in the median month. Member 6
then rebuilds the main beta-neutral portfolio (`mu_rf`, 50 factors hedged) with the weekly betas.

**Result.** The hedged portfolio's return is unchanged, and its volatility rises slightly
(`results/tables/table6_weekly.csv`; mean and standard deviation in % a month, Sharpe ratio annualized):

| Hedged with | Period | Mean | Std. dev. | Sharpe |
| --- | --- | --- | --- | --- |
| Daily betas | 1974-2021 | 0.80 | 1.48 | 1.86 |
| Weekly betas | 1974-2021 | 0.79 | 1.64 | 1.68 |
| Daily betas | 1974-1999 | 1.33 | 1.32 | 3.47 |
| Weekly betas | 1974-1999 | 1.34 | 1.37 | 3.38 |
| Daily betas | 2000-2021 | 0.17 | 1.41 | 0.41 |
| Weekly betas | 2000-2021 | 0.15 | 1.70 | 0.31 |

The average return moves by at most 0.02% a month in any period, so the predictability the hedged
portfolio earns does not depend on how the betas are measured. What changes is how well the hedge
removes risk. With 104 weekly observations instead of 252 daily ones, the betas are estimated less
precisely, so the weekly-hedged portfolio keeps more factor exposure and is about 11% more volatile
over the full sample. Daily data therefore hedge better here, and any bias from late-reacting stocks
is smaller than the extra estimation noise in weekly data.

The conclusion survives either way. With weekly betas the hedged Sharpe ratio is 1.68, still more than
twice the unhedged long-short portfolio (0.69) and three times the market (0.52).

## 8d.2 Quarterly rebalancing — Member 6

_TODO Member 6._
