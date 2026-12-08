# 7. Results: Table 6, Figures 6-9, significance, surprises

_Owner: Member 6. Drafted by Member 1 from committed real-data output; Member 6 to review and sign off._

## 7.4 The headline result (Table 6)

This is the paper's central test and ours. Three portfolios, formed monthly over the 576 months from
January 1974 to December 2021, the paper's own sample.

| Annualized Sharpe ratio | Paper | Ours |
| --- | --- | --- |
| Market | 0.52 | **0.52** |
| Long-short, unhedged | 0.84 | **0.69** |
| Beta-neutral, hedged against 50 factors | 2.31 | **1.86** |

The market row matches the paper to two decimals. That is the first thing to look at, because the
market portfolio is the one object both teams build from the same CRSP universe with the same
filters: if our data pull, our size screen or our return timing were wrong, the discrepancy would
show up here. It does not.

**What hedging does.** The unhedged long-short portfolio earns 0.96% a month with a standard
deviation of 4.79%. Hedging it against all fifty latent factors costs 0.16% of the monthly return
and removes 3.31 points of monthly volatility:

| 1974-2021 | Mean %/mo | SD %/mo | Sharpe | Newey-West t |
| --- | --- | --- | --- | --- |
| Market | 0.683 | 4.56 | 0.52 | 3.55 |
| Long-short, unhedged | 0.959 | 4.79 | 0.69 | 4.60 |
| Beta-neutral, hedged | 0.795 | 1.48 | **1.86** | **7.52** |

The hedge keeps 83% of the return and removes 69% of the volatility. That asymmetry is the finding.
Under the Arbitrage Pricing Theory the hedged portfolio holds no priced risk at all and should earn
approximately zero; it earns 0.795% a month with a Newey-West t-statistic of 7.52 over 48 years.

**Statistical significance.** All three means are significant, but the hedged portfolio is the most
significant of the three despite having the smallest mean, because its volatility is so much lower.
A t-statistic of 7.52 on 576 monthly observations is not a marginal result, and Section 8b shows it
is not an artifact of the Newey-West correction either.

## 7.5 How much hedging is enough? (Figure 6)

![Figure 6](../results/figures/figure6.png)

Figure 6 plots the annualized Sharpe ratio against the number of factors hedged, for each of our
three forecasting models, over 1974-2021.

| Factors hedged | 0 (unhedged) | 5 | 10 | 25 | 50 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| OLS | 0.87 | 2.28 | 2.56 | 2.64 | **2.65** | 2.50 |
| LASSO | 0.54 | 2.02 | 2.22 | 2.21 | 2.14 | 2.00 |
| Random forest (main) | 0.69 | 1.57 | 1.75 | 1.86 | **1.86** | 1.74 |

Three things stand out. First, **hedging helps immediately and enormously**: going from no hedge to
five factors roughly triples the Sharpe ratio for every model. Second, **the gain flattens by about
twenty-five factors** and is essentially complete at fifty, which is why fifty is the main
specification. Third, **hedging a hundred factors is slightly worse than hedging fifty** for all
three models. That is not a puzzle: the smallest factors are estimated from the thinnest eigenvalues,
so their betas are noisy, and constraining the portfolio against noise costs more in lost forecast
exposure than it buys in risk reduction. The paper reports the same flattening.

## 7.6 The shape of the returns (Figures 7-9)

![Figure 7](../results/figures/figure7.png)

Figure 7 plots the growth of one dollar on a log scale over the full replication sample; Figures 8
and 9 split it at 2000.

| Growth of $1 | Market | Long-short | Hedged |
| --- | --- | --- | --- |
| 1974-2021 (576 months) | $27.6 | $128.1 | $90.0 |
| 1974-1999 (312 months) | $7.2 | $160.2 | $59.4 |
| 2000-2021 (264 months) | $3.8 | $0.8 | $1.5 |

The unhedged portfolio ends the full sample ahead of the hedged one in raw dollars, which is the
wrong way to read these charts: it gets there through swings the hedged portfolio never takes. The
risk difference is stark:

| 1974-2021 | Worst month | Worst drawdown |
| --- | --- | --- |
| Market | −23.2% | −54.2% |
| Long-short, unhedged | −22.9% | −51.6% |
| Beta-neutral, hedged | **−5.2%** | **−12.9%** |

The hedged portfolio's worst month over 48 years is a 5.2% loss, and its deepest peak-to-trough
decline is 12.9%, against more than 50% for the other two. Removing exposure to the fifty factors
removes essentially all of the catastrophic risk, which is exactly what one would expect, since the
market crashes of 1987, 2000-02, 2008 and 2020 are common-factor events. What it does not remove is
the return.

## 7.7 Surprises

**The first surprise is the direction of the hedging effect.** Hedging is subtractive: constraining
a portfolio ought to make it worse, and a reader meeting this result for the first time should
expect the hedged Sharpe ratio to fall below the unhedged 0.69. It nearly triples instead. The only
way that happens is if the return forecast contains information that is orthogonal to every one of
the fifty factors, which is precisely the claim the paper is making.

**The second is that the effect is concentrated before 2000.** Figures 8 and 9 make this visible and
Section 8a quantifies it: the hedged Sharpe ratio is 3.47 in 1974-1999 and 0.41 in 2000-2021. The
hedge itself does not stop working (monthly volatility is 1.32% then 1.41%); what collapses is the
average return, from 1.33% to 0.17% a month. The weakening is in the predictability, not the
hedging, and Section 7c takes it up.

**The third is that OLS beats the random forest.** With OLS forecasts the hedged Sharpe ratio is
2.65, above the paper's 2.31, while our main random-forest specification gives 1.86. We report the
random forest as the main model because that is what the paper uses, and switching after seeing the
results would be a choice made on the outcome. But it does mean our shortfall against the paper is a
property of our forecasting step rather than of the hedge, which Section 7d develops.
