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

## Announcement-day coverage (done)

Over the real CRSP daily file (47.9 m stock-days, 15,102 trading days, 1965-2024) and 722,933
Compustat announcement dates, the ±1-day window marks **2.8%** of all stock-days. Coverage grows
steadily with Compustat's: 1.3% in the 1970s, 2.9% in the 1990s, 3.5% in the 2000s, 4.2% in the
2020s, against the 4.8% (3 of 63) a fully covered quarter would give. The shortfall is a data
limitation, not a modelling choice, and it biases the test **against** finding concentration: days
we cannot flag as announcement days are counted as ordinary days. The figure the table reports is
computed over the stocks actually held, not over all of CRSP, so it will sit above 2.8%.

## Result

_Blocked: needs `portfolio_weights.parquet` from Member 6. Everything else in the stage runs on real
data; `cashflow_news.csv` and this section's numbers follow within the hour that file lands._
