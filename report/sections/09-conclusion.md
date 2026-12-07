# 9. Concluding remarks

_Owner: Member 1._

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
