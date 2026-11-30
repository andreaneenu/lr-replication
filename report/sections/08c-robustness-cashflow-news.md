# 8. Discount rate vs cash-flow news

_Owner: Member 4. Draft by day 6; final by 12/12._

## The question

If the hedged portfolio's return is compensation for risk, it should accrue steadily, a little every
day. If it is mispricing that gets corrected when information arrives, it should be concentrated in
the few days around earnings announcements. This is the guideline's robustness item (c), and it
follows Engelberg, McLean and Pontiff (2018).

## Method

For each formation month *t* we take Member 6's portfolio weights (`w_bn` hedged, `w_ls` unhedged),
and over the holding month *t+1* we split every stock's daily excess returns into announcement days
— within one trading day either side of a Compustat `rdq`, with an announcement on a non-trading day
mapped to the next trading day — and all other days. The weighted sums give a monthly return earned
on announcement days and a monthly return earned on the rest, which add to the month's total. We
report both with Newey-West (12 lag) t-statistics, together with the share of the total return
earned on announcement days and the share of trading days that are announcement days. The test is
whether the first share is far larger than the second.

## Announcement-day coverage

Over the real CRSP daily file (47.9 m stock-days, 15,102 trading days, 1965-2024) and 722,933
Compustat announcement dates, the ±1-day window marks 2.8% of all stock-days, and 3.3% of the
stock-days we actually hold in 1974-2021, against the 4.8% (3 of 63) a fully covered quarter would
give. Two things cause the shortfall. The larger one is the gvkey→permno link: without CRSP-Compustat
Merged access, Member 2 matched announcements by 8-digit CUSIP, which links 53% of all Compustat
announcements (deviation #9). The smaller one is Compustat's own coverage, which thickens over time:
1.3% of stock-days flagged in the 1970s, 2.9% in the 1990s, 4.2% in the 2020s. Both are data
limitations rather than modelling choices, and both bias the test **against** finding concentration,
because a day we cannot flag is counted as an ordinary day.

## Result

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

## Extension: the post-publication period

Over 2022-01 to 2024-12 the sign flips: the hedged portfolio *loses* 0.17% a month on announcement
days (t = -2.10) while still earning 0.47% a month on the rest. The ratio of shares is not
meaningful once the numerator is negative, so we do not report it. With 36 months this is thin
evidence, but it points the same way as the rest of our extension: whatever was being corrected at
earnings dates before 2022 is no longer being corrected in our favour.
