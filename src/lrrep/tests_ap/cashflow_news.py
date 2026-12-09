"""Cash-flow news vs discount-rate news: do the hedged portfolio's returns arrive at earnings announcements?

Owner: Member 4. Reads: portfolio_weights (Member 6), earnings_dates (Member 2), crsp_daily.
Writes: results/tables/cashflow_news.csv. Spec: docs/members/member-4.md

Guideline robustness item: "Discount rate vs. cash flow news. What drives the returns in your study?"
Approach (in the spirit of Engelberg, McLean and Pontiff 2018, "Anomalies and News"):
 - For each formation month t, take the weights w_bn (and w_ls) from portfolio_weights.
 - Over the holding month t+1, split each stock's daily returns into announcement days (within
   CFG['extension']['announcement_window'] trading days of an rdq) and other days.
 - Portfolio return from announcement days = sum_i w_i * (sum of exret of stock i on its
   announcement days); same for non-announcement days. (Using a sum of daily returns is fine.)
 - Report: average monthly return from announcement days vs other days, the share of the total that
   comes from announcement days, and the share of trading days that are announcement days
   (about 3 of 63 per quarter, ~5%). Newey-West t-stats with lrrep.stats.nw_mean_test.
Interpretation: if far more than ~5% of the hedged return arrives on ~5% of days, the return is
concentrated in cash-flow news (earnings surprises the market didn't expect): evidence for mispricing
corrected when news arrives, rather than compensation for risk (discount rates).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

from lrrep.io import load, path_for, save_table
from lrrep.portfolios.factor_exposure import sample_windows
from lrrep.stats import nw_mean_test


def _pm_key(df: pd.DataFrame) -> np.ndarray:
    """(permno, month) packed into one int64, so set membership stays cheap on ~48 m rows."""
    return df["permno"].to_numpy().astype(np.int64) * 10_000 + \
        (df["month"].dt.year.to_numpy() * 12 + df["month"].dt.month.to_numpy())


def trading_calendar(fake: bool = False) -> np.ndarray:
    """Sorted array of every trading day in crsp_daily (needed when the file is read in blocks)."""
    col = pq.read_table(path_for("crsp_daily", fake), columns=["date"]).column("date")
    return np.unique(col.to_numpy(zero_copy_only=False))


def announcement_flags(crsp_daily: pd.DataFrame, earnings_dates: pd.DataFrame, window: tuple[int, int],
                       cal: np.ndarray | None = None) -> pd.Series:
    """Boolean Series aligned with crsp_daily: True if the day is within `window` trading days of an rdq
    for that permno (rdq on a non-trading day maps to the next trading day).

    `cal` is the full trading calendar; pass it when crsp_daily is only a block of the file, so that
    positions mean the same thing in every block. Default: take the calendar from crsp_daily itself.
    """
    lo, hi = window
    cal = np.sort(crsp_daily["date"].unique()) if cal is None else cal  # trading calendar
    pos_of_row = np.searchsorted(cal, crsp_daily["date"].to_numpy())

    ed = earnings_dates.dropna(subset=["rdq"])
    e_pos = np.searchsorted(cal, ed["rdq"].to_numpy(), side="left")  # first trading day on/after rdq
    ok = e_pos < len(cal)  # drop announcements after the last trading day
    permno = ed["permno"].to_numpy()[ok]
    e_pos = e_pos[ok]

    # (permno, calendar position) packed into one int64 key. A MultiIndex .isin over the real
    # crsp_daily (~48 m rows) needs several GB; this is the same set membership on sorted integers.
    stride = np.int64(len(cal) + abs(lo) + abs(hi) + 2)
    offsets = np.arange(lo, hi + 1, dtype=np.int64)
    ev = (permno.astype(np.int64)[:, None] * stride + (e_pos[:, None] + offsets))
    ev = ev.ravel()
    ev = np.unique(ev[(ev % stride >= 0)])  # drop positions pushed before the calendar start
    rows = crsp_daily["permno"].to_numpy().astype(np.int64) * stride + pos_of_row
    return pd.Series(np.isin(rows, ev), index=crsp_daily.index, name="is_announcement_day")


def split_returns(weights: pd.DataFrame, crsp_daily: pd.DataFrame, flags: pd.Series) -> pd.DataFrame:
    """Per holding month: columns ret_ann_bn, ret_other_bn, ret_ann_ls, ret_other_ls, share_days_ann."""
    d = crsp_daily[["permno", "date", "exret"]].copy()
    d["is_ann"] = flags.reindex(d.index).fillna(False).astype(bool).to_numpy()
    d["hold"] = d["date"] + pd.offsets.MonthEnd(0)             # month the return is realized
    d["month"] = d["hold"] - pd.offsets.MonthEnd(1)             # formation month t whose weights apply
    # keep only the stock-months the weights actually cover; the merge below drops the rest anyway,
    # and grouping all ~48 m daily rows of the real file first would not fit in memory.
    d = d[np.isin(_pm_key(d), np.unique(_pm_key(weights)))]
    d["ann"] = d["exret"].where(d["is_ann"], 0.0)
    d["oth"] = d["exret"].where(~d["is_ann"], 0.0)
    g = (d.groupby(["permno", "month", "hold"])
          .agg(ann=("ann", "sum"), oth=("oth", "sum"), n_ann=("is_ann", "sum"), n_days=("is_ann", "size"))
          .reset_index())
    return _combine_with_weights(weights, g)


def _combine_with_weights(weights: pd.DataFrame, g: pd.DataFrame) -> pd.DataFrame:
    """Weight the per-stock-month sums into portfolio returns per holding month."""
    m = weights[["permno", "month", "w_ls", "w_bn"]].merge(g, on=["permno", "month"])
    out = pd.DataFrame(index=sorted(m["hold"].unique()))
    out.index.name = "month"
    for tag in ("bn", "ls"):
        w = m[f"w_{tag}"]
        out[f"ret_ann_{tag}"] = (w * m["ann"]).groupby(m["hold"]).sum()
        out[f"ret_other_{tag}"] = (w * m["oth"]).groupby(m["hold"]).sum()
    grp = m.groupby("hold")
    out["share_days_ann"] = grp["n_ann"].sum() / grp["n_days"].sum()
    return out


def _stock_month_sums(d: pd.DataFrame) -> pd.DataFrame:
    """Per (permno, formation month t, holding month t+1): announcement and other-day return sums."""
    d = d.assign(ann=d["exret"].where(d["is_ann"], 0.0), oth=d["exret"].where(~d["is_ann"], 0.0))
    return (d.groupby(["permno", "month", "hold"], sort=False)
             .agg(ann=("ann", "sum"), oth=("oth", "sum"), n_ann=("is_ann", "sum"), n_days=("is_ann", "size"))
             .reset_index())


def split_returns_streamed(weights: pd.DataFrame, earnings_dates: pd.DataFrame, window: tuple[int, int],
                           fake: bool = False, batch_size: int = 4_000_000) -> pd.DataFrame:
    """Same output as split_returns, reading crsp_daily in blocks.

    The real daily file is ~48 m rows; flagging and grouping it in one piece needs far more memory
    than the machine has. The per-stock-month sums and counts are additive, so blocks give the same
    answer (asserted against split_returns on fake data in tests/test_member_4.py).
    """
    cal = trading_calendar(fake)
    pf = pq.ParquetFile(path_for("crsp_daily", fake))
    parts = []
    for batch in pf.iter_batches(batch_size=batch_size, columns=["permno", "date", "exret"], use_threads=False):
        d = batch.to_pandas()
        d["is_ann"] = announcement_flags(d, earnings_dates, window, cal=cal).to_numpy()
        d["hold"] = d["date"] + pd.offsets.MonthEnd(0)
        d["month"] = d["hold"] - pd.offsets.MonthEnd(1)
        d = d[np.isin(_pm_key(d), np.unique(_pm_key(weights)))]
        if len(d):
            parts.append(_stock_month_sums(d))
        del d
    g = pd.concat(parts, ignore_index=True) if parts else _stock_month_sums(
        pd.DataFrame({"permno": [], "month": [], "hold": [], "exret": [], "is_ann": []}))
    g = (g.groupby(["permno", "month", "hold"], sort=False)
          .agg(ann=("ann", "sum"), oth=("oth", "sum"), n_ann=("n_ann", "sum"), n_days=("n_days", "sum"))
          .reset_index())
    return _combine_with_weights(weights, g)


def summarize_split(split: pd.DataFrame) -> pd.DataFrame:
    """Table: for the beta-neutral (bn) and unhedged (ls) portfolios, average monthly return (% ) from
    announcement days vs other days with NW t-stats, and the share of the return on announcement days."""
    rows = {}
    for tag, label in (("bn", "Hedged (beta-neutral)"), ("ls", "Unhedged long-short")):
        a, o = split[f"ret_ann_{tag}"], split[f"ret_other_{tag}"]
        ma, ta = nw_mean_test(a)
        mo, to = nw_mean_test(o)
        mt, tt = nw_mean_test(a + o)
        rows[label] = {
            "Announcement days: mean % / month": ma * 100, "NW t (ann.)": ta,
            "Other days: mean % / month": mo * 100, "NW t (other)": to,
            "Total: mean % / month": mt * 100, "NW t (total)": tt,
            "Share of return on announcement days": ma / mt if mt else np.nan,
            "Share of trading days that are announcement days": split["share_days_ann"].mean(),
            "N months": len(split),
        }
    return pd.DataFrame(rows).T


def run(fake: bool = False) -> None:
    """Stage `cashflow_news`: split the main portfolios' daily returns into earnings-announcement and
    other days, summarize by sample window, save results/tables/cashflow_news.csv."""
    from lrrep.config import CFG

    ed, w = load("earnings_dates", fake), load("portfolio_weights", fake)
    window = tuple(CFG["extension"]["announcement_window"])
    split = split_returns_streamed(w, ed, window, fake)
    panels = {}
    for label, start, end in sample_windows():
        idx = pd.DatetimeIndex(split.index)
        sub = split[(idx >= pd.Timestamp(start)) & (idx <= pd.Timestamp(end) + pd.offsets.MonthEnd(0))]
        if len(sub):
            panels[label] = summarize_split(sub)
    out = pd.concat(panels, names=["window", "portfolio"]) if panels else summarize_split(split)
    save_table(out, "cashflow_news")
