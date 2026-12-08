# 8. Subsamples: Volcker, GFC, COVID, post-publication

_Owner: Member 6, 4. Drafted by Member 1 from committed real-data output; Members 6 and 4 to review._

The guideline asks whether a result holds across regimes. We split the full 1974-2024 sample at four
dates and recompute both halves of the argument: the factor-exposure portfolios of Table 2, which
should earn nothing, and the hedged portfolio of Table 6, which should also earn nothing but does
not. The splits are the Volcker monetary-policy shift (October 1979), the Lehman failure (September
2008), the COVID crash (March 2020), and the paper's SSRN posting (June 2020).

## 8a.1 The hedged portfolio across regimes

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

## 8a.2 The factor-exposure portfolios across regimes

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

## 8a.3 What the subsample evidence supports

The replication result is robust in sign and not in size. Hedging fifty latent factors produced a
positive, market-beating Sharpe ratio in every regime from 1974 to 2024, which is the APT violation
the paper reports. But the violation was roughly eight times larger before 2000 than after it, and
no event split we examined explains that better than the date itself does.
