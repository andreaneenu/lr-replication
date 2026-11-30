# 2. Introductory comments

_Owner: Member 1._

## The question

The arbitrage pricing theory (Ross, 1976) makes a sharp prediction. If returns follow a factor
structure, then only exposure to common, undiversifiable factors can be compensated. Build a
well-diversified portfolio with zero exposure to every common factor, and it should earn
approximately nothing, because it bears no systematic risk and arbitrage removes anything else.

That prediction is testable, and testing it properly is harder than it sounds. Most of the empirical
literature hedges three to six factors. If the true number is closer to fifty, a portfolio that looks
factor-neutral in a Fama-French sense may simply be loaded on factors nobody put in the regression.

Lopez-Lira and Roussanov (2023) take the prediction at face value. They estimate the latent factor
structure directly from the singular value decomposition of a year of daily returns, which gives every
stock a beta on each of a hundred latent factors without estimating a full covariance matrix. They
then forecast returns from firm characteristics using machine learning, and construct a "pure play"
portfolio: long and short so that it costs nothing, scaled so that its forecast return is one, and
constrained so that its exposure to all fifty leading factors is exactly zero. Under the APT that
portfolio should earn nothing. It earns a Sharpe ratio of 2.31, against 0.52 for the market.

The conclusion is that characteristics predict returns, but not because they proxy for factor risk.
Common factors do not explain the cross-section of stock returns.

## What we do

This report does two things.

**First, we replicate.** We rebuild the pipeline end to end from CRSP, Compustat and the
Chen-Zimmermann open-source characteristics, on our own code, for the paper's 1974-2021 sample. We
reproduce Figure 1 (how many factors the cross-section needs), Table 2 (whether factor exposure is
priced), Table 6 (the headline portfolio result), Table 8 (Fama-MacBeth regressions) and Table 10
(alphas against standard factor models).

**Second, and this is our contribution, we ask whether the result survives contact with the real
world.** The paper's sample stops in 2021 and its portfolios are frictionless. We extend the sample
through December 2024 and ask three questions the paper does not:

1. **Does it survive publication?** The paper was first posted in May 2020. A strategy that is
   public and profitable should attract capital and decay (McLean and Pontiff, 2016). We report the
   period from June 2020 onwards separately.
2. **Does it survive trading costs?** The hedged portfolio rebalances completely every month. We
   measure its turnover, recompute returns net of 5 to 50 basis points per dollar traded, and solve
   for the break-even cost at which the strategy stops making money. We also test quarterly
   rebalancing, which trades less.
3. **Is it risk or is it mispricing?** If the hedged return is compensation for risk, it should
   accrue smoothly. If it is mispricing being corrected, it should arrive disproportionately when
   firm-specific news arrives. We measure the share of the hedged return earned on the few trading
   days around earnings announcements.

## What we find

**The replication succeeds on the argument, and runs lower on the levels.**

| Annualised Sharpe, 1974-2021 | Ours | Paper |
| --- | --- | --- |
| Market | 0.52 | 0.52 |
| Long-short, unhedged | 0.69 | 0.84 |
| **Beta-neutral (hedged against 50 factors)** | **1.86** | **2.31** |

Our hedged portfolio earns less than the paper's, and the comparison in Section 7 traces the gap to our
documented simplifications. But the claim being tested is not the number 2.31. It is that hedging away every
common factor multiplies the Sharpe ratio instead of destroying it. Hedging raises our Sharpe by a
factor of 2.68; in the paper, by 2.75. The mechanism reproduces almost exactly. Table 2 confirms the
other half of the argument: the portfolios that take pure exposure to the leading factors earn
annualised Sharpe ratios between -0.32 and 0.26. Two of the ten carry marginally significant
Newey-West t-statistics (factor 2 at +2.1, factor 3 at -2.0, discussed in Section 7.2), but none is
economically large, and the first factor, which drives most of the common variation, earns a Sharpe
ratio of 0.01. Against that, the portfolio hedged against those same factors earns 1.86. Table 8 reproduces all three of the paper's
Fama-MacBeth findings, including the counterintuitive one: adding fifty betas as controls leaves the
slope on the return forecast essentially unchanged (0.56 to 0.52) and makes it *more* significant,
not less (Newey-West t of 4.98 to 7.23). That rise is the betas and not a change of sample: restricting
the forecast-only regression to the same stocks the beta specifications use leaves it at t = 4.90.

The obvious alternative explanation, that we have simply rediscovered a factor the literature already
knows about, does not survive either. The hedged portfolio's alpha is 0.71% to 0.83% a month against
the CAPM, the Fama-French three-factor and five-factor-plus-momentum models, the q5 model and the
Stambaugh-Yuan model, significant under every one, and the adjusted R-squared never exceeds 0.09.
These factor models absorb almost none of the return, which is what hedging fifty latent factors
implies: the traded factors are themselves combinations of the common variation we have already
removed.

**On the extension, the headline is that costs, not publication, are what bite.**

- **Trading costs are a real constraint.** Monthly turnover is 1.05 for the hedged book. The
  break-even cost is 37 basis points per dollar traded (52 for the unhedged book). At 10 basis
  points, a defensible institutional estimate, the hedged Sharpe is still 1.30; at 25 basis points it
  is 0.57, below the market's long-run 0.52 in risk-adjusted terms once the cost of implementation is
  taken seriously. Quarterly rebalancing cuts gross performance (1.86 to 1.14) but cuts turnover by
  60%, and at 25 basis points the quarterly book actually beats the monthly one (0.65 against 0.57).
  The strategy is implementable by an institution and not by a retail investor.
- **The return is concentrated in news.** The hedged portfolio earns 9.3% of its total return on the
  3.3% of trading days that are earnings announcement days, a concentration of 2.8 times, with a
  Newey-West t of 5.15 on announcement-day returns alone. Incomplete coverage of announcement dates
  (Appendix A, rows 9 and 13) makes 2.8 a lower bound. This points away from compensation for risk and towards
  mispricing that is corrected when firm-specific information arrives.
- **Publication is not what killed it, because it was already dead.** The hedged Sharpe is 3.47 in
  1974-1999 and 0.41 in 2000-2021. After the paper was posted it is 0.58, over 55 months. That is
  *higher* than the two decades before publication. The decay is real and large, but it happened
  around 2000, twenty years before the paper existed, so it cannot be attributed to the paper
  becoming public. We think this is the more interesting finding, and we report it as such rather
  than claiming a publication effect the data do not support.

Taken together: the paper's central claim holds up on our data. Exposure to the latent factor
structure earns nothing, a characteristics-based portfolio hedged against all of it earns a great
deal, and the APT fails as a description of the cross-section. But the economic significance of that
failure is smaller than the gross numbers suggest. Most of it is pre-2000, a meaningful share of what
remains is consumed by trading costs, and the returns look more like corrected mispricing than
compensation for risk.

## Caveats stated up front

The post-publication window is 55 months, which is short for inference about a Sharpe ratio, and we
treat it as suggestive rather than decisive. Our characteristics come from the Chen-Zimmermann
open-source set rather than the paper's proprietary one, our forecasting models are retrained yearly
rather than monthly, and we hedge using contemporaneous betas rather than forecast betas. Every such
choice, and our best estimate of its effect, is recorded in Appendix A and in `docs/DEVIATIONS.md` in
the code repository. All results come from our own pipeline and our own data; every table and figure
in this report can be regenerated with a single command.
