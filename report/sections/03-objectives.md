# 3. Research objectives: what is new or interesting

_Owner: Member 1._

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
