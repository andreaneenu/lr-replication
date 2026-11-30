# 6. Empirical strategy + flow chart

_Owner: Member 5 (3 betas, 6 portfolios paragraphs). Draft by day 6; final by 12/12._

## 6.1 Latent-factor betas (paper Section 2.1) — Member 3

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
