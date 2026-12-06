# 7. Results: post-publication, trading costs

_Owner: Member 6, 7. Drafted by Member 1 from committed real-data output; Members 6 and 7 to review._

This section reports the first two parts of our extension. The paper's sample stops in December 2021
and its portfolios are frictionless; we extend the sample through December 2024 and ask whether the
result survives publication and whether it survives trading costs. The third part, whether the
return is cash-flow news, is Section 8c.

## 7.8 After publication

The paper was first posted to SSRN in May 2020. McLean and Pontiff (2016) find that anomaly returns
fall by about a third out of sample and by a further third after publication, so the obvious
question is whether this one decayed once it was public. We split the sample at June 2020.

| Hedged portfolio | Months | Mean %/mo | SD %/mo | Sharpe |
| --- | --- | --- | --- | --- |
| Before (1974-01 to 2020-05) | 557 | 0.816 | 1.49 | 1.90 |
| After (2020-06 to 2024-12) | 55 | 0.233 | 1.38 | **0.58** |

Over the same 55 months the unhedged long-short portfolio earns a Sharpe ratio of −0.02, essentially
nothing, while the market earns 0.86. Section 8b reports the matching alphas: the hedged portfolio
keeps a significant alpha against the CAPM (0.27% a month, t = 2.7), FF3 (0.23%, t = 2.4) and q5
(0.25%, t = 2.1), but not against FF5 plus momentum (0.18%, t = 1.3). The unhedged portfolio's
alphas are indistinguishable from zero under every model.

**The decline is real. Attributing it to publication is not supportable, and we do not.** Two
things get in the way of that reading.

First, **the comparison matters**. Measured against the full pre-publication average of 1.90 the
fall looks dramatic, but that average is dominated by the strong pre-2000 years. The regime that
actually preceded publication is 2000-2021, in which the hedged Sharpe ratio was **0.41**. Against
that benchmark the post-publication 0.58 is slightly *higher*. Whatever caused this strategy to
weaken was in place around 2000, two decades before the paper existed.

Second, **the window is not what it appears**. The paper was posted in May 2020 but its sample runs
to December 2021, so 19 of these 55 months are inside the paper's own sample and only the 36 months
from January 2022 are genuinely new data. The post-publication split is a test of what happened
after the idea became public, not a clean out-of-sample test of the paper.

We therefore report this as **decay that predates publication**, which we think is the more
interesting finding: the effect was already mostly gone before anyone could have traded on this
paper, so whatever eroded it was not this paper becoming public. With 55 months and a strong equity
market over most of them, we treat the post-publication figure as suggestive rather than decisive.

## 7.9 After trading costs

A Sharpe ratio of 1.86 is only meaningful if the portfolio can be traded. Ours rebalances completely
every month across roughly 1,900 names, so turnover is the first thing to measure. Costs are
computed over the full extended sample, 1974-2024, 612 months, so the gross Sharpe ratios in this
subsection are 1.78 for the hedged book and 0.70 for the unhedged one rather than the 1.86 and 0.69
of Table 6, which stop in 2021.

| One-way cost | Hedged Sharpe | Unhedged Sharpe |
| --- | --- | --- |
| 0 bp (gross) | 1.78 | 0.70 |
| 5 bp | 1.54 | 0.63 |
| 10 bp | **1.30** | 0.56 |
| 25 bp | 0.57 | 0.36 |
| 50 bp | −0.67 | 0.02 |
| **Break-even** | **36.5 bp** | **51.7 bp** |

Monthly turnover is 1.045 for the hedged book and 0.935 for the unhedged one: the hedged portfolio
replaces slightly more than its entire book every month, because the beta constraints change as the
estimated factor structure moves.

**The result survives institutional costs and not retail ones.** At 10 basis points a side, a
defensible estimate for a large institution trading liquid US equities, the hedged Sharpe ratio is
still 1.30, comfortably above the market. At 25 basis points it is 0.57, no better than the market's
long-run 0.52 once implementation is taken seriously. The strategy stops making money altogether at
36.5 basis points.

Note the ordering: **the hedged book breaks even at a lower cost than the unhedged one** (36.5
against 51.7 bp), despite its much higher Sharpe ratio, because the break-even depends on the ratio
of return to turnover rather than return to risk. Hedging improves risk-adjusted return without
improving return per dollar traded.

**Trading less helps.** Rebalancing quarterly instead of monthly cuts turnover by 60%, from 1.045 to
0.417. It also cuts the gross Sharpe ratio, from 1.78 to 1.15, because the portfolio spends two
months out of three holding stale forecasts. But the cost sensitivity improves enough that the
ranking reverses once costs are realistic:

| One-way cost | Monthly rebalancing | Quarterly rebalancing |
| --- | --- | --- |
| 0 bp | **1.78** | 1.15 |
| 10 bp | **1.30** | 0.96 |
| 25 bp | 0.57 | **0.65** |
| Break-even | 36.5 bp | **57.0 bp** |

Above roughly 20 basis points the quarterly book is the better portfolio. An investor facing real
frictions would not run the monthly version.

**What this says about the APT result.** A violation of no-arbitrage is only as compelling as the
trade that exploits it. Ours is implementable by an institution and not by anyone paying retail
spreads, which places a bound on how large the free lunch really is and points toward limits to
arbitrage as part of the explanation for why it persisted. Section 9 returns to this.

## 7.10 Feature importance

The optional fourth part of our extension, decomposing the forecasts by characteristic family, was
not completed. We record it here as scope we dropped rather than work we attempted: `importance.py`
in the repository raises `NotImplementedError`, and no result in this report depends on it.
