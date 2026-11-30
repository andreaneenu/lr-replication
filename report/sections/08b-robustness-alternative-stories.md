# 8. Alphas vs CAPM, FF3, FF5+UMD, q5, SY

_Owner: Member 7. Final by 12/12. Source: `results/tables/table10.csv`, `table10_post.csv`,
`results/figures/table10_alphas.png` (`python -m lrrep.pipeline --stage alphas`)._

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
