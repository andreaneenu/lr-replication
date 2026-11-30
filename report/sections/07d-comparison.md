# 7. Comparison with the paper and the literature

_Owner: Member 7. Final by 12/12. Source: `results/tables/comparison.csv`
(`python -m lrrep.pipeline --stage comparison`), which lines up each headline number of the paper
with ours and the difference. Paper values come from the tables of the February 2023 version, not
the in-text numbers on pp. 31–32, which come from an older draft._

## 7.4.1 Headline: Table 6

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

## 7.4.2 Factors explain variance but are not priced: Figure 1 and Table 2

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

## 7.4.3 Alphas: Tables 10–11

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

## 7.4.4 Relation to the literature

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
