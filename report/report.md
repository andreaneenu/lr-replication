# Do Common Factors Really Explain the Cross-Section of Stock Returns?

### A replication of Lopez-Lira and Roussanov (2023), and an extension to publication, trading costs and earnings news

**MGT 6078, Fall 2026**

**Group 1**

Andrea Neenu Jose
Elisabetta Melacini
Eshrit Saroop Tiwary
Naveen Kumar Singh
Sri Rama Siddhartha Palavajjhala
Snehal Sinha
Sriya Nelluri

_Names in alphabetical order. Code and data pipeline: github.com/andreaneenu/lr-replication_

_Replication sample 1974-2021, as in the paper. Extension sample through December 2024._

# 2. Introductory comments


## 2.1 The question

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

## 2.2 What we do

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

## 2.3 What we find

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

## 2.4 Caveats stated up front

The post-publication window is 55 months, which is short for inference about a Sharpe ratio, and we
treat it as suggestive rather than decisive. Our characteristics come from the Chen-Zimmermann
open-source set rather than the paper's proprietary one, our forecasting models are retrained yearly
rather than monthly, and we hedge using contemporaneous betas rather than forecast betas. Every such
choice, and our best estimate of its effect, is recorded in Appendix A and in `docs/DEVIATIONS.md` in
the code repository. All results come from our own pipeline and our own data; every table and figure
in this report can be regenerated with a single command.

# 3. Research objectives: what is new or interesting


Replicating a result is worth doing, but it is not by itself a contribution. This section states what
we set out to learn beyond confirming that the paper's code would run on our data.

## 3.1 Objective one: does the result survive a genuinely independent rebuild?

A replication is informative only if it can fail. Ours could, in several ways: different
characteristics (Chen-Zimmermann rather than the paper's set), independently written code, a
different CRSP vintage, and a factor structure re-estimated from scratch. We treat the replication as
a test of robustness to the many undocumented choices that sit between a paper's description and its
numbers.

What makes this interesting rather than mechanical is that we can separate the parts of the result
that are robust from the parts that are not. Our hedged Sharpe ratio is 1.86 against the paper's
2.31, but the ratio of hedged to unhedged performance, which is what the theory is about, matches to
within 3%. Our first latent factor explains 22% of return variance against the paper's 8%, a gap we
trace in Section 7.1 to the size filter rather than to an error. Distinguishing "the finding is
fragile" from "one input differed" is a substantive result, and it is only available to someone who
rebuilt the thing.

## 3.2 Objective two: is the anomaly still there, and did publication change anything?

McLean and Pontiff (2016) show that published anomalies decay by roughly a third out of sample and
another third after publication, as capital arrives to trade them. The paper was posted publicly in
May 2020, and its sample ends in 2021, so it cannot speak to its own afterlife. We extend the sample
through December 2024 and report the post-publication period separately.

The interesting part is what the decomposition shows. The hedged Sharpe ratio falls from 3.47 in
1974-1999 to 0.41 in 2000-2021, and then sits at 0.58 in the 55 months after publication. The naive
reading of a fall from 1.86 to 0.58 is a publication effect; the correct reading is that the strategy
had already decayed two decades before the paper was written, and that publication is not visibly
associated with any further decline. Our objective here is therefore not to confirm McLean and
Pontiff but to ask the sharper question of *when* the decay happened, which requires the long sample
that the subperiod split gives us.

## 3.3 Objective three: is a Sharpe ratio of two an investment opportunity or an accounting identity?

The portfolios in the paper, as in most of this literature, are frictionless. A strategy that
rebalances its entire book every month and holds roughly two thousand names is not obviously
implementable, and a Sharpe ratio computed without costs does not tell you whether anyone could have
earned it.

We therefore measure turnover directly from the realised weights, recompute performance net of 5, 10,
25 and 50 basis points per dollar traded, and solve for the break-even cost that drives the net
return to zero. We also build a quarterly-rebalanced version, trading a third as often, to see
whether the strategy can be made cheaper without destroying it.

This matters for interpretation, not just for practice. The APT is a no-arbitrage argument, and
arbitrage is only compelling to the extent that the trade is actually available. A factor-neutral
return that disappears at 40 basis points is a weaker violation of the theory than one that survives
at 100.

## 3.4 Objective four: risk or mispricing?

The paper establishes that the hedged return is not compensation for exposure to the latent factors.
It does not establish what the return *is*. Two interpretations remain: compensation for some risk
the factor structure does not capture, or mispricing that the market eventually corrects.

These have different observable signatures. Risk compensation accrues with the passage of time, more
or less evenly. Correction of mispricing arrives in concentrated bursts, when information forces
prices to move, and earnings announcements are the cleanest scheduled instance of such information
(Engelberg, McLean and Pontiff, 2018). We therefore measure what share of the hedged portfolio's
return is earned on the small number of trading days around the earnings announcements of the stocks
it holds, and compare it to the share of days those represent.

This is the objective that speaks most directly to the asset pricing question. Showing that the APT
fails is one thing; providing evidence about why it fails is another.

## 3.5 What we are not doing

We hedge the fifty leading latent factors and not the paper's additional five characteristic-based
betas, we do not forecast betas forward, and we treat the optional analysis of which characteristic
families drive the forecasts as out of scope. These choices are recorded with their likely effects in
Appendix A. None of them is central to the four objectives above.

# 4. Short literature review


Lopez-Lira and Roussanov (2023) combine three strands of the asset pricing literature: estimating
the latent factors that drive common variation in returns, predicting returns from firm
characteristics, and separating the roles of characteristics and factor exposures in expected returns.
Our extension adds a fourth: what happens to return predictability after publication, after trading
costs, and around news.

**Arbitrage pricing and latent factors.** The arbitrage pricing theory (Ross, 1976) states that if
returns follow a factor structure, only exposure to common, undiversifiable factors can earn a premium.
A well-diversified portfolio hedged against all of them should therefore earn approximately zero.
Chamberlain and Rothschild (1983) extend the argument to an "approximate" factor structure in which
idiosyncratic shocks may be weakly correlated, and show that the factors can be recovered from the
eigenvectors of the covariance matrix. Connor and Korajczyk (1986, 1988) make this practical with
asymptotic principal components for large cross-sections, and Pelger (2020) shows that high-frequency
data identify the factors more precisely. Lopez-Lira and Roussanov build on this line: the singular
value decomposition of a year of daily returns gives every stock's betas on all latent factors without
estimating the full covariance matrix. Following Lewellen and Nagel (2006), betas are re-estimated
over short windows so that they can vary over time. The key empirical point is that the cross-section
is high-dimensional: in the paper's Figure 1, about 50 factors are needed to explain half of the
variance of individual stock returns, so testing the APT requires hedging many factors, not three
or five.

**Characteristics versus covariances.** Daniel and Titman (1997) argue that characteristics, not
covariances with risk factors, explain the cross-section of average returns. Kozak, Nagel and Santosh
(2018) counter that, without near-arbitrage opportunities, a few principal components of
characteristic portfolios must explain expected returns. Kelly, Pruitt and Su (2019) and Lettau and
Pelger (2020) instead estimate factors whose loadings depend on characteristics or that are chosen to
price the cross-section as well as explain its variation. They find a trade-off between explaining the
time series and the cross-section of returns. Kim, Korajczyk and Neuhierl (2021) build arbitrage
portfolios from characteristics. Lopez-Lira and Roussanov use individual stocks, hedge exposure to
all latent factors at once, and find that the hedged portfolio keeps its average return while its
volatility roughly halves, which is evidence on the characteristics side of this debate.

**Return prediction with machine learning.** Gu, Kelly and Xiu (2020) show that flexible methods,
especially tree-based models and neural networks, predict stock returns out of sample better than
linear models, because they capture nonlinearities and interactions among predictors. Chen and
Zimmermann (2022) provide the open-source set of over 200 published characteristics that the paper
(and our replication) uses. The paper's random forest, trained on rolling windows, follows this
approach and keeps every forecast out of sample, which limits data snooping.

**Anomaly decay, news and trading costs (our extension).** McLean and Pontiff (2016) find that
anomaly returns are about 26% lower out of sample and about 58% lower after academic publication,
consistent with investors learning from published research. This motivates our test of whether the
factor-neutral portfolio still earns a premium after the paper was posted in May 2020. Engelberg,
McLean and Pontiff (2018) find that anomaly returns are concentrated on earnings announcement and
other news days. That pattern suggests mispricing that corrects when cash-flow news arrives, rather
than compensation for risk. We test whether the hedged portfolio's returns are similarly concentrated
around earnings announcements. Novy-Marx and Velikov (2016) show that trading costs eliminate the
profits of many high-turnover anomalies, so we report the hedged portfolio's returns net of costs.

## 4.1 References

- Chamberlain, G., and M. Rothschild (1983). Arbitrage, factor structure, and mean-variance analysis on large asset markets. *Econometrica* 51(5), 1281-1304.
- Chen, A. Y., and T. Zimmermann (2022). Open source cross-sectional asset pricing. *Critical Finance Review* 11(2), 207-264.
- Connor, G., and R. A. Korajczyk (1986). Performance measurement with the arbitrage pricing theory: A new framework for analysis. *Journal of Financial Economics* 15(3), 373-394.
- Connor, G., and R. A. Korajczyk (1988). Risk and return in an equilibrium APT: Application of a new test methodology. *Journal of Financial Economics* 21(2), 255-289.
- Daniel, K., and S. Titman (1997). Evidence on the characteristics of cross sectional variation in stock returns. *Journal of Finance* 52(1), 1-33.
- Engelberg, J., R. D. McLean, and J. Pontiff (2018). Anomalies and news. *Journal of Finance* 73(5), 1971-2001.
- Gu, S., B. Kelly, and D. Xiu (2020). Empirical asset pricing via machine learning. *Review of Financial Studies* 33(5), 2223-2273.
- Kelly, B. T., S. Pruitt, and Y. Su (2019). Characteristics are covariances: A unified model of risk and return. *Journal of Financial Economics* 134(3), 501-524.
- Kim, S., R. A. Korajczyk, and A. Neuhierl (2021). Arbitrage portfolios. *Review of Financial Studies* 34(6), 2813-2856.
- Kozak, S., S. Nagel, and S. Santosh (2018). Interpreting factor models. *Journal of Finance* 73(3), 1183-1223.
- Lettau, M., and M. Pelger (2020). Factors that fit the time series and cross-section of stock returns. *Review of Financial Studies* 33(5), 2274-2325.
- Lewellen, J., and S. Nagel (2006). The conditional CAPM does not explain asset-pricing anomalies. *Journal of Financial Economics* 82(2), 289-314.
- Lopez-Lira, A., and N. Roussanov (2023). Do common factors really explain the cross-section of stock returns? Working paper, SSRN 3628120.
- McLean, R. D., and J. Pontiff (2016). Does academic research destroy stock return predictability? *Journal of Finance* 71(1), 5-32.
- Novy-Marx, R., and M. Velikov (2016). A taxonomy of anomalies and their trading costs. *Review of Financial Studies* 29(1), 104-153.
- Pelger, M. (2020). Understanding systematic risk: A high-frequency approach. *Journal of Finance* 75(4), 2179-2220.
- Ross, S. A. (1976). The arbitrage theory of capital asset pricing. *Journal of Economic Theory* 13(3), 341-360.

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

# 6. Empirical strategy


## 6.1 Latent-factor betas (paper Section 2.1)

To hedge "all common factors" we first need every stock's exposure to every latent factor. Following
the paper, we get these from the singular value decomposition (SVD) of the daily return matrix, which
avoids estimating an N x N covariance matrix from far fewer than N days.

At each month-end *t* we build **R**, a T x N matrix of daily excess returns over the last T = 252
trading days ending at *t*. It contains every stock that is in our universe at *t* (share codes 10/11,
NYSE/AMEX/NASDAQ, market cap at or above the NYSE 20th percentile) and has at least 240 of the 252
days. That leaves a median of 1,794 stocks a month over 1974-2021. We then:

1. **Demean with the grand mean**, one number across all stocks and days, not stock by stock: with daily
   data individual means are estimated very poorly (Merton, 1980).
2. **Winsorize** the demeaned matrix at its pooled 1st and 99th percentiles.
3. **Fill missing days with 0.** This is the grand mean, so after demeaning a filled day is neutral. The
   paper does not say how it treats missing days, so this is our choice (DEVIATIONS row 5); the
   240-day rule caps the filled days at 12 per stock.
4. **Decompose** R = U S V'. The covariance matrix is then C = R'R / T = V (S²/T) V', so the columns of
   V are its eigenvectors and, as the paper shows (eq. 4), each stock's betas on the principal-component
   factors. The k-th eigenvalue is λ_k = s_k² / T, and λ_k / Σλ is the share of variance factor *k*
   explains (Figure 1).
5. **Normalize** as in the paper: each beta column is V_k divided by ω₁ = 1 / sum(V₁), so the first
   factor reads as a portfolio, and its sign is flipped so its cross-sectional mean is positive. Scaling
   and sign changes do not change which portfolios are beta-neutral.

We keep the first K = 100 betas each month; the main hedged portfolio uses the first 50. Betas formed
from data up to *t* hedge returns in *t+1*, and a test in our code checks that adding data after *t*
leaves the month-*t* betas unchanged. Unlike the paper (Section 2.2), we hedge with these month-*t*
betas directly instead of first forecasting next month's betas (DEVIATIONS row 3). The full sample,
1965-12 to 2024-12 (709 months), runs in about three minutes.

# 7. Results


## 7.1 How much do the latent factors explain? (Figure 1)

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

## 7.2 Are the latent factors priced? (Table 2, Figure 4)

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

## 7.3 Fama-MacBeth: does the forecast survive controlling for betas? (Table 8)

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

## 7.11 Comparison with the paper: Table 6

Annualized Sharpe ratios (monthly mean and standard deviation in % in brackets for 1974–2021).

| | 1974–2021 paper | ours | 1974–1999 paper | ours | 2000–2021 paper | ours |
| --- | --- | --- | --- | --- | --- | --- |
| Market | 0.52 (0.68 / 4.57) | 0.52 (0.68 / 4.56) | 0.48 | 0.56 | 0.46 | 0.47 |
| Long-short, unhedged | 0.84 (1.05 / 4.33) | 0.69 (0.96 / 4.79) | 1.49 | 1.86 | 0.29 | 0.05 |
| Beta-neutral, hedged | 2.31 (0.93 / 1.40) | 1.86 (0.80 / 1.48) | 2.32 | 3.47 | 0.91 | 0.41 |

**What replicates.** The market row matches the paper to two decimals, which confirms that our CRSP
sample, universe filter and return timing line up with the authors'. The paper's central result also
holds: a zero-cost portfolio hedged against the 50 largest latent factors earns a Sharpe ratio of 1.86,
3.6 times the market's, where the APT predicts roughly zero. Hedging keeps most of the unhedged mean
(0.80% against 0.96% a month) while cutting volatility by more than two thirds (1.48% against 4.79%),
the same pattern as in the paper.

**Where we differ.** Our hedged Sharpe ratio is 0.45 lower than the paper's over the full sample, and the
gap sits entirely after 2000: before 2000 we are stronger than the paper (3.47 against 2.32), after 2000
weaker (0.41 against 0.91). The hedge behaves the same in both halves (monthly volatility 1.32%, then
1.41%); what falls is the average return (1.33%, then 0.17% a month), so the difference lies in the
forecasts, not the hedge. The likeliest causes are recorded in docs/DEVIATIONS.md: yearly rather than
monthly retraining of the forecasting models (row 1) and Chen-Zimmermann characteristics in place of the
paper's characteristic set (row 2); row 15 summarizes the gap. With OLS forecasts our hedged Sharpe ratio
is 2.65, above the paper's, so the size of the result depends on the forecasting model more than on the
hedge.

## 7.12 Comparison with the paper: Figure 1 and Table 2

| | paper | ours |
| --- | --- | --- |
| Variance share of the first 5 factors | ≈ 10% | 29% |
| Variance share of the first 50 factors | ≈ 50% | 54% |
| Sharpe ratio, exposure to factor 1 | 0.05 | 0.01 |
| Sharpe ratio, exposure to factor 4 | 0.14 | 0.17 |

The qualitative result replicates: returns are high-dimensional (it takes 41 factors to explain half
the variance), and portfolios with pure exposure to a single factor earn no meaningful premium. Our first
factor is much stronger than the paper's (22% against about 8% of variance). Member 3 traced this to the
universe: without the NYSE size filter the share falls close to the paper's, which suggests the paper's
Figure 1 used a broader universe than its caption states (Section 7.1).

## 7.13 Comparison with the paper: Tables 10-11

| Alpha, % per month (NW t) | Unhedged, paper | ours | Hedged, paper | ours |
| --- | --- | --- | --- | --- |
| CAPM | 1.24 (7.25) | 1.10 (5.42) | 0.92 (14.09) | 0.82 (7.63) |
| FF5 + momentum | 0.57 (3.51) | 0.86 (4.91) | 0.82 (13.04) | 0.77 (6.98) |
| q5 | 0.38 (1.72) | 0.76 (3.39) | 0.72 (10.18) | 0.71 (6.30) |
| Stambaugh-Yuan | 0.33 (1.54) | 0.71 (3.24) | 0.84 (12.36) | 0.83 (7.06) |
| UMD loading (FF5 + momentum) | 0.58 (7.12) | 0.60 (7.37) | 0.07 (3.53) | 0.10 (3.71) |

The hedged alphas replicate closely (within about 0.1% a month under every model), as does the
momentum loading. Our t-statistics are lower because we use Newey-West errors; with OLS errors they are
within about one of the paper's (DEVIATIONS row 17). Our unhedged alphas survive q5 and Stambaugh-Yuan
where the paper's do not. Details in Section 8b.

## 7.14 Relation to the literature

Anomaly decay is well documented: McLean and Pontiff (2016) find that anomaly returns fall by about a
third out of sample and by a further third after publication. Our strategy does decay, but the timing
does not line up with this paper's publication. The hedged Sharpe ratio is 3.47 before 2000, 0.41 over
2000-2021, and 0.58 in the 55 months after the May 2020 SSRN posting, which is slightly *higher* than
the two decades that preceded it. Measuring the fall against the whole 1974-2020 average of 1.90 would
overstate it, because that average is dominated by the strong pre-2000 years. Whatever caused the
decline was in place long before the paper was public, so we report it as decay rather than as a
publication effect. The unhedged portfolio earns nothing after 2020 (Section 7c).

The concentration of returns around earnings announcements (2.8 times an even spread, Section 8c) is
in line with Engelberg, McLean and Pontiff (2018), who find that anomaly returns cluster on news days,
which fits mispricing corrected when cash-flow news arrives better than compensation for risk.

# 8. Robustness checks


The guideline asks whether a result holds across regimes. We split the full 1974-2024 sample at four
dates and recompute both halves of the argument: the factor-exposure portfolios of Table 2, which
should earn nothing, and the hedged portfolio of Table 6, which should also earn nothing but does
not. The splits are the Volcker monetary-policy shift (October 1979), the Lehman failure (September
2008), the COVID crash (March 2020), and the paper's SSRN posting (June 2020).

## 8.1 Subsamples: the hedged portfolio across regimes

| Split | Months | Market | Unhedged | **Hedged** | Hedged mean %/mo |
| --- | --- | --- | --- | --- | --- |
| Before Volcker (to 1979-09) | 69 | 0.19 | 1.76 | **3.27** | 1.30 |
| After Volcker | 543 | 0.55 | 0.64 | **1.62** | 0.70 |
| Before GFC (to 2008-08) | 416 | 0.41 | 1.03 | **2.49** | 1.05 |
| After GFC | 196 | 0.71 | 0.01 | **0.38** | 0.15 |
| Before COVID (to 2020-02) | 554 | 0.47 | 0.81 | **1.92** | 0.82 |
| After COVID | 58 | 0.80 | −0.12 | **0.47** | 0.20 |
| Before publication (to 2020-05) | 557 | 0.47 | 0.78 | **1.90** | 0.82 |
| After publication | 55 | 0.86 | −0.02 | **0.58** | 0.23 |

Annualized Sharpe ratios. Full-sample figures are in Section 7.4.

**The sign never changes.** In all eight subperiods the hedged portfolio earns a positive Sharpe
ratio, so the APT prediction of approximately zero is rejected in every regime we look at. That is
the robustness claim this section exists to make. It beats the market in five of the eight, and the
three where it does not are precisely the three most recent windows — after the GFC, after COVID and
after publication — which is the post-2000 weakening showing up again rather than three separate
findings.

**The magnitude changes a great deal, and the four splits are not telling four stories.** They are
telling one. The Volcker, GFC, COVID and publication splits all separate an early period from a late
one, and they are nested: every "after" window is contained in the one before it. What they have in
common is that each later window starts further past 2000. The underlying pattern is the subperiod
break reported in Section 7.4 — hedged Sharpe 3.47 in 1974-1999 against 0.41 in 2000-2021 — and the
event dates are mostly picking that up rather than identifying anything about Volcker, Lehman or
COVID specifically.

The after-GFC window makes the point. It runs from September 2008 and gives a hedged Sharpe of 0.38,
slightly *worse* than the post-publication window's 0.58 that starts twelve years later. If each
event were doing its own damage, the most recent window would be the weakest. It is not.

**A constant hedge, a falling return.** Across all four splits the hedged portfolio's monthly
volatility stays between 1.35% and 1.49%, before and after each event. The hedge does its job in
every regime. What falls is the mean: 1.30% before Volcker, 1.05% before the GFC, 0.15% after it,
0.23% after publication. Whatever has weakened is the predictive content of the characteristics,
not the factor-neutrality machinery.

## 8.2 Subsamples: the factor-exposure portfolios

The other half of the argument is that exposure to the latent factors earns nothing. If that failed
in some regime, the Table 6 result would be easier to explain as unhedged risk.

| Split | Factor 1 | Factor 2 | Factor 3 | Factor 4 | Factor 5 |
| --- | --- | --- | --- | --- | --- |
| Before Volcker | 0.60 | 1.01 | −0.04 | −0.07 | −0.18 |
| After Volcker | −0.05 | 0.26 | −0.37 | 0.21 | −0.14 |
| Before GFC | −0.07 | 0.23 | −0.46 | 0.04 | −0.17 |
| After GFC | 0.28 | 0.43 | −0.06 | 0.49 | −0.09 |
| Before COVID | −0.04 | 0.28 | −0.36 | 0.14 | −0.20 |
| After COVID | 0.63 | 0.49 | −0.08 | 0.51 | 0.22 |
| Before publication | −0.05 | 0.26 | −0.34 | 0.16 | −0.19 |
| After publication | 0.76 | 0.66 | −0.19 | 0.38 | 0.17 |

Annualized Sharpe ratios of the zero-cost factor-exposure portfolios.

**No factor earns a stable premium.** Factor 1 runs from −0.07 to +0.76 depending on the window and
changes sign four times; factor 3 is negative in all eight. A genuine risk premium should be
positive and reasonably stable. This is not that.

**The one caveat we should state plainly.** In the three short, recent windows — after the GFC, after
COVID and after publication — the factor Sharpe ratios are noticeably higher than in the long
windows, reaching 0.76 for factor 1 after publication. Two readings are available and we cannot
separate them with 55 to 196 months: either factor risk started being compensated after 2008, or
these are the sampling noise one expects from short windows on portfolios whose long-run premium is
zero. The second seems more likely, since the signs are not stable even across these three nested
windows, but we flag it rather than explain it away. It does cut the same way as the rest of our
evidence: in the recent period, factor exposure pays a little more and the factor-neutral strategy
pays a lot less.

## 8.3 What the subsample evidence supports

The replication result is robust in sign and not in size. Hedging fifty latent factors produced a
positive, market-beating Sharpe ratio in every regime from 1974 to 2024, which is the APT violation
the paper reports. But the violation was roughly eight times larger before 2000 than after it, and
no event split we examined explains that better than the date itself does.

## 8.4 Alternative stories: alphas against standard factor models


**Question.** Is the hedged portfolio's return just compensation for known risk factors or anomalies?
If it were, its alpha would shrink toward zero once those factors are controlled for.

**Method.** We regress the monthly excess returns of the long-short (unhedged) and beta-neutral (hedged)
portfolios on five factor models over 1974–2021: CAPM; Fama-French three factors (FF3, not in the paper,
added because the course guideline asks for it); Fama-French five factors plus momentum (FF5+UMD);
the q5 model of Hou, Mo, Xue and Zhang (2021); and the mispricing model of Stambaugh and Yuan (2017).
Standard errors are Newey-West with 12 lags. Factors come from Ken French's library, global-q.org and
Robert Stambaugh's website; portfolio and factor returns are aligned on the month in which they are realized.
The Stambaugh-Yuan factors end in December 2016, so that regression covers 1974–2016 (516 months, as in the paper).

**Results.** Alpha in % per month, Newey-West t-statistic in brackets.

| Model | Unhedged, paper | Unhedged, ours | Hedged, paper | Hedged, ours |
| --- | --- | --- | --- | --- |
| CAPM | 1.24 (7.25) | 1.10 (5.42) | 0.92 (14.09) | 0.82 (7.63) |
| FF3 | | 1.20 (5.83) | | 0.83 (7.55) |
| FF5 + momentum | 0.57 (3.51) | 0.86 (4.91) | 0.82 (13.04) | 0.77 (6.98) |
| q5 | 0.38 (1.72) | 0.76 (3.39) | 0.72 (10.18) | 0.71 (6.30) |
| Stambaugh-Yuan | 0.33 (1.54) | 0.71 (3.24) | 0.84 (12.36) | 0.83 (7.06) |

![Alphas by model](../results/figures/table10_alphas.png)

**No model explains the hedged return.** The hedged alpha is 0.71% to 0.83% a month under every model,
within about 0.1 of the paper's value in each case and at most 11% below the raw mean of 0.80%, so the factor
models absorb almost none of it. The adjusted R² never exceeds 0.09. This is what the hedge implies: a
portfolio that is neutral to the 50 largest statistical factors has little exposure left to traded factors,
which are themselves combinations of common variation.

**The factor loadings match the paper's story.** Momentum is the only standard factor both portfolios
load on significantly (UMD 0.60, t = 7.4 unhedged, against the paper's 0.58, t = 7.1; 0.10, t = 3.7 hedged,
against 0.07, t = 3.5). Both also load on the expected-growth factor of q5 (hedged 0.09, t = 2.2) and on
PERF (hedged 0.06, t = 2.8), as in the paper. The unhedged portfolio loads negatively on the market and on
RMW (−0.44, t = −2.0); the paper reports a negative RMW loading for the hedged portfolio, which we find
with the same sign but not significant (−0.09, t = −1.7).

**Where we differ.** Two differences, neither of which changes the conclusion.

1. *Our unhedged alphas stay significant against q5 and Stambaugh-Yuan* (t = 3.4 and 3.2), where the paper's
   do not (1.7 and 1.5). Our unhedged portfolio loads less on these models (adjusted R² 0.08 and 0.19 against
   the paper's 0.28 and 0.38), so less of its return is spanned. This fits the forecasts being built from a
   different characteristic set (DEVIATIONS row 2): ours overlap less with the investment, profitability and
   growth signals behind q5 and SY.
2. *Our t-statistics are about half the paper's at similar alphas.* We use Newey-West errors with 12 lags;
   the paper's appear to be plain OLS. With OLS errors our hedged t-statistics are 13.1 (CAPM) and 12.3
   (FF5+UMD), against the paper's 14.1 and 13.0 (DEVIATIONS row 17). Every alpha is significant under
   either estimator.

**Extension: after publication (June 2020 to December 2024, 55 months).** The hedged alpha falls to 0.18%–0.27%
a month and stays significant against CAPM (0.27, t = 2.7), FF3 (0.23, t = 2.4) and q5 (0.25, t = 2.1), but not
against FF5+UMD (0.18, t = 1.3). The unhedged alpha is indistinguishable from zero under every model (t below
0.4). With 55 months these tests have little power, and no Stambaugh-Yuan regression is possible because those
factors end in 2016. The pattern matches Table 6's post-publication panel: the hedged strategy keeps a smaller
positive return, the unhedged one does not.

**Caveats.** We use the Fama-French SMB in the SY model (the paper uses SY's own size factor). All factors are
in decimals, while the paper's SY loadings (≈0.01) suggest it mixed percent returns with decimal factors, so our
SY loadings are much larger than the paper's; alphas and t-statistics are unaffected (DEVIATIONS row 8).

## 8.5 Discount rate versus cash-flow news


### 8.5.1 The question

If the hedged portfolio's return is compensation for risk, it should accrue steadily, a little every
day. If it is mispricing that gets corrected when information arrives, it should be concentrated in
the few days around earnings announcements. This is the guideline's robustness item (c), and it
follows Engelberg, McLean and Pontiff (2018).

### 8.5.2 Method

For each formation month *t* we take Member 6's portfolio weights (`w_bn` hedged, `w_ls` unhedged),
and over the holding month *t+1* we split every stock's daily excess returns into announcement days
— within one trading day either side of a Compustat `rdq`, with an announcement on a non-trading day
mapped to the next trading day — and all other days. The weighted sums give a monthly return earned
on announcement days and a monthly return earned on the rest, which add to the month's total. We
report both with Newey-West (12 lag) t-statistics, together with the share of the total return
earned on announcement days and the share of trading days that are announcement days. The test is
whether the first share is far larger than the second.

### 8.5.3 Announcement-day coverage

Over the real CRSP daily file (47.9 m stock-days, 15,102 trading days, 1965-2024) and 722,933
Compustat announcement dates, the ±1-day window marks 2.8% of all stock-days, and 3.3% of the
stock-days we actually hold in 1974-2021, against the 4.8% (3 of 63) a fully covered quarter would
give. Two things cause the shortfall. The larger one is the gvkey→permno link: without CRSP-Compustat
Merged access, Member 2 matched announcements by 8-digit CUSIP, which links 53% of all Compustat
announcements (deviation #9). The smaller one is Compustat's own coverage, which thickens over time:
1.3% of stock-days flagged in the 1970s, 2.9% in the 1990s, 4.2% in the 2020s. Both are data
limitations rather than modelling choices, and both bias the test **against** finding concentration,
because a day we cannot flag is counted as an ordinary day.

### 8.5.4 Result

1974-01 to 2021-12, monthly returns in percent, Newey-West (12 lag) t-statistics:

| | Hedged (beta-neutral) | Unhedged long-short |
| --- | --- | --- |
| Announcement days | 0.069 (t = 5.15) | 0.077 (t = 4.78) |
| Other days | 0.672 (t = 6.86) | 0.828 (t = 4.19) |
| Total | 0.741 (t = 7.44) | 0.904 (t = 4.44) |
| Share of the return on announcement days | **9.3%** | 8.5% |
| Share of trading days that are announcement days | 3.3% | 3.3% |

The hedged portfolio earns 9.3% of its return on 3.3% of trading days — **2.8 times** what an even
spread would give, and the announcement-day piece is strongly significant on its own (t = 5.15).
The unhedged portfolio is slightly less concentrated (2.6×), which is what one would expect if the
hedging strips out factor exposure and leaves relatively more of the stock-specific mispricing.

Our total of 0.741% a month for the hedged portfolio is a little below the 0.795% that Table 6
reports for the same 576 months. The difference is construction, not data: this test *sums* daily
excess returns within the holding month so that the announcement-day and other-day pieces add
exactly to the total, while Table 6 compounds the monthly return. The two series correlate 0.989
and differ by 5.4 bp a month on average (annualized Sharpe 1.78 here against 1.86 in Table 6). No
stock-months are lost in the process — every stock-month carrying portfolio weight has daily data.
The shares below are unaffected either way, because numerator and denominator use the same
construction.

We read this as evidence on the cash-flow news side: a disproportionate share of the return arrives
exactly when earnings news does, which fits the mispricing-corrected-by-information story rather
than a steadily accruing risk premium. Two honest qualifications. First, 2.8× is real but well below
the roughly six-fold concentration Engelberg, McLean and Pontiff (2018) report for published
anomalies, so most of the return — 91% of it — still arrives on ordinary days, and this test does
not show that the whole strategy is mispricing. Second, the incomplete announcement
coverage above means the true multiple is, if anything, higher than 2.8×, so 2.8× should be read as
a lower bound rather than a point estimate.

### 8.5.5 Extension: the post-publication period

Over 2022-01 to 2024-12 the sign flips: the hedged portfolio *loses* 0.17% a month on announcement
days (t = -2.10) while still earning 0.47% a month on the rest. The ratio of shares is not
meaningful once the numerator is negative, so we do not report it. With 36 months this is thin
evidence, but it points the same way as the rest of our extension: whatever was being corrected at
earnings dates before 2022 is no longer being corrected in our favour.

## 8.6 Frequency of observation


### 8.6.1 Betas from weekly returns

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

### 8.6.2 Quarterly rebalancing

Our portfolios are rebuilt every month. Monthly rebalancing is the paper's choice and it is what the
forecasts are designed for, but it is also what makes the strategy expensive (Section 7.9), and a
result that only exists at monthly frequency would be a fragile one. We therefore rebuild both books
at calendar quarter-ends instead and hold them buy-and-hold for three months, so that two months in
three are spent holding forecasts that are already stale.

| Annualized Sharpe ratio | Hedged, monthly | Hedged, quarterly | Unhedged, monthly | Unhedged, quarterly |
| --- | --- | --- | --- | --- |
| 1974-2021 | 1.86 | **1.14** | 0.69 | 0.34 |
| 1974-1999 | 3.47 | 1.95 | 1.86 | 1.13 |
| 2000-2021 | 0.41 | 0.21 | 0.05 | -0.20 |

**The result survives at a third of the trading frequency.** The hedged portfolio keeps a Sharpe
ratio of 1.14 over the replication sample, more than double the market's 0.52, and it stays above
the unhedged monthly book. The ordering of the three portfolios is unchanged in every subperiod. So
the finding is not an artifact of rebalancing monthly.

**What is lost is return, not risk control.** Quarterly rebalancing cuts the hedged portfolio's mean
from 0.795% to 0.474% a month while its standard deviation barely moves, 1.48% to 1.44%. The beta
constraints still bind: a book formed in March is still close to factor-neutral in May, because the
estimated factor structure moves slowly. What decays over the quarter is the forecast.

**After costs the ranking reverses.** Quarterly rebalancing cuts monthly turnover from 1.045 to
0.417, a reduction of 60%, and pushes the break-even trading cost from 36.5 to 57.0 basis points.
Combined with the cost schedule of Section 7.9, the quarterly book is worse gross and better net
once costs exceed roughly 20 basis points: at 25 bp it earns a Sharpe ratio of 0.65 against the
monthly book's 0.57. An investor facing realistic frictions should trade this strategy quarterly,
which is a practical conclusion the paper's frictionless setting cannot reach.

# 9. Concluding remarks


## 9.1 What we learned

**The paper's central claim survives an independent rebuild.** We wrote our own code, used a
different characteristic set, and pulled a different vintage of CRSP. A portfolio hedged against the
fifty largest latent factors still earns an annualized Sharpe ratio of 1.86 against the market's
0.52, with a Newey-West t-statistic of 7.52 over 576 months, where the Arbitrage Pricing Theory
predicts approximately zero. Exposure to those same fifty factors earns nothing: the ten
factor-exposure portfolios have Sharpe ratios between −0.32 and 0.26. Factors explain how stocks
move together and are not what stocks are paid for.

**The mechanism replicates more precisely than the magnitude.** Our hedged Sharpe ratio is 1.86
against the paper's 2.31, which looks like a sizeable miss until one notices that the ratio of
hedged to unhedged performance — the quantity the theory is actually about — is 2.68 for us and 2.75
for them. Our market Sharpe matches theirs to two decimals, which tells us the universe and the
return timing are right, so the shortfall is in the forecasting step rather than the hedge. With OLS
forecasts our hedged Sharpe ratio is 2.65, above the paper's. The size of this result depends more
on how well you predict returns than on how you hedge them.

**Most of the violation is historical.** The hedged Sharpe ratio is 3.47 before 2000 and 0.41 after.
Across four event splits the hedge itself never stops working — monthly volatility stays between
1.35% and 1.49% in every window — while the average return falls by 87%, from 1.33% to 0.17% a month. What has decayed is
the predictive content of characteristics, not the ability to neutralize factor risk.

**The return behaves like mispricing rather than risk.** Two pieces of evidence point the same way.
It arrives with news: 9.3% of the hedged return is earned on the 3.3% of trading days around
earnings announcements, a concentration of 2.8 times, and our incomplete announcement coverage makes
that a lower bound. And it is bounded by frictions: the strategy breaks even at 36.5 basis points of
one-way trading cost, so it was never available to anyone paying retail spreads. A risk premium
should not care when earnings are announced, nor what your broker charges.

## 9.2 What we would have done differently

**Hedge forecast betas, and add the characteristic betas.** These are deviations 3 and 4, and they
are the two places where we knowingly did less than the paper. Both should cost us, and together
they are the most likely explanation for the gap in Table 6 after the forecasting step is accounted
for. With more time we would have estimated next-month betas rather than using month-*t* betas.

**Retrain the forecasting models monthly.** We retrain yearly on a sixty-month window to fit the
project into a week of compute. That weakens the forecasts, and since we have just concluded that
the result depends mainly on forecast quality, it is the deviation most likely to matter.

**Diagnose the forecasts before running the pipeline on them.** Our LASSO forecasts turn out to be
identical across all stocks in 276 of 660 months, which makes every LASSO result after 2004
meaningless. We discovered this only when a downstream member noticed the portfolios behaved
strangely. A simple cross-sectional dispersion check on each forecast, before building anything on
it, would have caught it in minutes.

**Settle data access first.** Our WRDS accounts cannot read the CRSP-Compustat Merged link table, so
we matched earnings announcements to CRSP by CUSIP and linked only 53% of them. That turns our
cash-flow news result into a lower bound rather than an estimate. This was discoverable on day one
and we found it on day four.

**Specify the holding set without reference to the future.** Our formation panel required a stock to
have a return in month *t+1*, which means a stock in its final month of CRSP coverage is never held.
We measured the effect and it is negligible — 830 of 1,160,408 stock-months, 0.072% — but it is a
look-ahead condition that should not have been in the specification, and we only noticed it on
review rather than when writing it.

## 9.3 Contribution

Our first contribution is the replication itself. The paper's result is not an artifact of one
research team's code or one particular characteristic set: it survives being rebuilt from scratch
with different inputs, and the agreement on the hedged-to-unhedged ratio is close to exact.

Our second, and the one we think is genuinely new, concerns **when the anomaly decayed**. McLean and
Pontiff (2016) establish that published anomalies weaken after publication, and the obvious extension
of this paper is to ask whether its own result decayed once it became public in May 2020. It did
not, in the sense that matters: the hedged Sharpe ratio over the 55 months since publication is
**0.58**, slightly *higher* than the **0.41** it earned over 2000-2021. Measuring the fall against
the full pre-publication average of 1.90 would suggest a large publication effect, but that average
is dominated by the strong pre-2000 years. The decay happened around 2000, two decades before anyone
could have traded on this paper. For a literature that attributes anomaly decay substantially to
publication, a case where the decay clearly precedes publication is worth having on the record.

Our third is to put a number on how large the violation really is. The arbitrage opportunity the APT
says cannot exist does exist — but it survives only below 36.5 basis points of trading cost, and it
pays mostly on days when earnings are announced. That is a smaller and more fragile anomaly than a
Sharpe ratio of 1.86 suggests, and it points toward limits to arbitrage rather than a standing
rejection of no-arbitrage pricing.

**What we cannot settle.** We cannot distinguish mispricing from a risk factor nobody has named.
This is the joint hypothesis problem, and no amount of data resolves it: an alpha is always either
mispricing or a deficient model of risk. Hedging fifty empirically extracted factors rather than
three named ones makes the second explanation expensive — the missing factor would have to be priced
while barely contributing to common variation, which is a strange kind of systematic risk — but it
does not eliminate it. Our announcement-day evidence tilts the reading toward mispricing; it does
not close the question, and 91% of the return still arrives on ordinary days.

# Appendix


## Appendix A. Deviations from the paper

Every choice we made that differs from Lopez-Lira and Roussanov (2023) is recorded in
`docs/DEVIATIONS.md` in the project repository, with the reason for it and our estimate of its
effect. There are seventeen. The table is reproduced in full below; the ones that matter for reading
our results are these five.

| # | Deviation | Likely effect on our numbers |
| --- | --- | --- |
| 1 | Forecasting models retrained yearly on a trailing 60 months, not monthly | Weaker forecasts, so a lower hedged Sharpe ratio. The largest single contributor to our gap against the paper |
| 2 | Chen-Zimmermann open-source characteristics in place of the paper's set | Different but overlapping signals; 115 of ours qualify at some point. Deviation 2 records the comparison with the paper's set |
| 3 | Hedged with month-*t* SVD betas rather than forecast betas | Some residual factor exposure; higher hedged volatility |
| 4 | No characteristic-based betas (the paper adds five) | The paper reports that hedging these raises the Sharpe ratio, so ours should be lower |
| 9 | Earnings dates linked to CRSP by CUSIP, not the CCM table, which our WRDS accounts cannot read | Only 53% of announcements link, so the cash-flow news concentration of 2.8× is a lower bound |

Two further rows are worth flagging because they are ours rather than inherited. **Row 16** records
that our formation panel required a stock to have a return in month *t+1*, a look-ahead condition in
the specification; we measured it at 830 of 1,160,408 stock-months (0.072%) and it cannot account
for any material part of our results. **Row 17** records that our *t*-statistics use Newey-West
standard errors with twelve lags while the paper's appear to be ordinary least squares, which is why
our *t*-statistics are roughly half the paper's at similar alphas; under OLS errors our hedged
CAPM *t*-statistic is 13.1 against the paper's 14.1.

**Row 13 is the only one still open.** Announcement-day coverage for the cash-flow news test is
incomplete: the ±1-day window flags 3.3% of the stock-days we hold against roughly 4.8% under full
coverage. The unflagged days are counted as ordinary days, which biases the measured concentration
downward.

## Appendix B. Extra tables and figures

The following outputs were produced by the pipeline and are referenced in the main text but not
reproduced there, to keep the report within its page limit. All are in `results/` in the repository.

| Output | Contents |
| --- | --- |
| `table2_events.csv` | Factor-exposure portfolios split at Volcker, the GFC, COVID and publication |
| `table6_events.csv` | The three main portfolios under the same four splits |
| `table6_weekly.csv` | Weekly-beta and quarterly-rebalanced variants (Section 8d) |
| `table8.csv` | Fama-MacBeth regressions, three forecasting models × three specifications |
| `table10.csv` | Alphas and factor loadings under five models, both portfolios |
| `table10_post.csv` | The same regressions over the post-publication window |
| `comparison.csv` | Every headline number of the paper beside ours, with the difference |
| `costs.csv` | Turnover and net returns at 0, 5, 10, 25 and 50 bp, four books |
| `summary_chars.csv`, `summary_chars_coverage.csv` | Characteristic coverage by signal and by decade |
| `forecast_quality.csv` | Out-of-sample R², cross-sectional R² and decile spreads for all three models |
| `figure4.png`, `figure6.png`, `figure8.png`, `figure9.png` | Factor-exposure cumulative returns; Sharpe against factors hedged; the two subperiod panels |
| `universe.png` | The eligible universe over time |

## Appendix C. Code

The complete source of the pipeline is printed in `report/appendix_code.md`, generated from the
repository by:

```
python -m lrrep.report.code_appendix
```

It is produced from the committed source rather than transcribed, so it cannot drift from the code
that generated our results.

## Appendix D. Reproducing our results

The analysis is a single pipeline of fourteen stages. With the data directory set, every table and
figure in this report is regenerated by:

```
python -m lrrep.pipeline --all
```

Settings that affect results — the sample window, the estimation windows, the number of factors
hedged, the trading-cost grid, the event dates — are all read from `config.yaml` and are never
hard-coded. Random seeds come from the same file. Running the pipeline against synthetic data
(`--fake`) exercises every stage without any licensed data, and writes its output to a separate
directory so that results from real data can never be overwritten by a test run.

CRSP and Compustat are licensed through WRDS and are not redistributable, so no data files are in
the repository. The code, the configuration, and all result tables and figures are.
