"""Zero-cost factor-exposure portfolios: is exposure to the latent factors priced? (paper Section 2.3)

Owner: Member 4. Reads: betas_svd, crsp_monthly. Writes: factor_portfolios.
Outputs: Table 2 (mean, std. dev, Sharpe of each portfolio; paper: Sharpe ratios near 0),
Figure 4 (cumulative returns), table2_events (Table 2 before/after each event).
Spec: docs/members/member-4.md

For each formation month t and each k = 1..K (K = CFG['hedge']['k_main']):
  stocks = in_universe at t with betas at t and exret at t+1
  w_k = factor_exposure_portfolio(B_t[:, :K], k-1)   # beta 1 on k, 0 on others, zero cost
  fexp_k realized in month t+1 = w_k' exret_{t+1}
Use lrrep.portfolios.solver (do not re-implement it). Equal weighting (omega = identity).
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

from lrrep.config import CFG
from lrrep.io import figure_path, load, path_for, save, save_table
from lrrep.portfolios.solver import factor_exposure_portfolio
from lrrep.stats import nw_mean_test, stack_panels, subperiod, summarize, summarize_events


def _beta_slice(betas_svd: pd.DataFrame, bcols: list[str]) -> pd.DataFrame:
    """betas_svd[["permno", "month", *bcols]] without copying ~0.5 GB when it is already that slice."""
    want = ["permno", "month", *bcols]
    return betas_svd if list(betas_svd.columns) == want else betas_svd[want]


def _next_month_panel(crsp_monthly: pd.DataFrame) -> pd.DataFrame:
    """One row per (permno, formation month t): in_universe at t and exret realized at t+1."""
    cur = crsp_monthly[["permno", "month", "in_universe"]]
    nxt = crsp_monthly[["permno", "month", "exret"]].copy()
    nxt["month"] = nxt["month"] - pd.offsets.MonthEnd(1)  # re-index the t+1 return to formation month t
    nxt = nxt.rename(columns={"exret": "exret_next"})
    return cur.merge(nxt, on=["permno", "month"], how="inner")


def build_factor_portfolios(betas_svd: pd.DataFrame, crsp_monthly: pd.DataFrame, k: int) -> pd.DataFrame:
    """Return the factor_portfolios contract frame: month (realization month), fexp_1..fexp_k."""
    bcols = [f"beta_{j}" for j in range(1, k + 1)]
    missing = [c for c in bcols if c not in betas_svd.columns]
    if missing:
        raise ValueError(f"betas_svd has no {missing[0]}: need at least K={k} betas")
    # filter the narrow panel first: merging 50-100 beta columns and then copying the wide frame
    # twice needs several GB on the real data (same rows either way).
    panel = _next_month_panel(crsp_monthly)
    panel = panel[panel["in_universe"].astype(bool)].dropna(subset=["exret_next"])
    d = _beta_slice(betas_svd, bcols).merge(panel, on=["permno", "month"]).dropna(subset=bcols)

    rows = []
    for t, g in d.groupby("month", sort=True):
        if len(g) < k + 2:  # need more stocks than constraints (constant + K betas)
            continue
        B = g[bcols].to_numpy(float)
        r = g["exret_next"].to_numpy(float)
        row = {"month": t + pd.offsets.MonthEnd(1)}  # realized in t+1
        for j in range(k):
            row[f"fexp_{j + 1}"] = float(factor_exposure_portfolio(B, j) @ r)
        rows.append(row)
    if not rows:   # e.g. a block of formation months with no t+1 return yet (betas run ahead of CRSP)
        return pd.DataFrame({"month": pd.Series(dtype="datetime64[ns]"),
                             **{f"fexp_{j + 1}": pd.Series(dtype=float) for j in range(k)}})
    return pd.DataFrame(rows).sort_values("month").reset_index(drop=True)


def _fexp_cols(fp: pd.DataFrame, n: int = 10) -> list[str]:
    """The first n factor-exposure portfolio columns present in `fp`."""
    return [f"fexp_{j}" for j in range(1, n + 1) if f"fexp_{j}" in fp.columns]


def sample_windows() -> list[tuple[str, str, str]]:
    """(label, start, end) for the paper's replication window and the extension windows."""
    s, pe, e = CFG["sample"]["start"], CFG["sample"]["paper_end"], CFG["sample"]["end"]
    post = (pd.Timestamp(pe) + pd.offsets.MonthBegin(1)).strftime("%Y-%m")
    out = [(f"{s}..{pe} (paper)", s, pe)]
    if pd.Timestamp(e) > pd.Timestamp(pe):
        out += [(f"{s}..{e} (extension)", s, e), (f"{post}..{e} (post-paper)", post, e)]
    return out


def _summary_with_tstats(w: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    """summarize() plus a Newey-West t-statistic row, so the panel lines up with the paper's Table 2."""
    out = summarize(w, cols)
    out.loc["NW t-stat"] = {c: nw_mean_test(w[c])[1] for c in cols}
    return out.reindex(["Mean", "NW t-stat", "Std. dev", "Sharpe ratio", "N months"])


def table2(fp: pd.DataFrame) -> pd.DataFrame:
    """Mean (% per month), Std. dev, annualized Sharpe for fexp_1..fexp_10 (use lrrep.stats.summarize).

    Panel 1 is the paper's window (sample.start..sample.paper_end); the extension windows follow.
    Save with lrrep.io.save_table(df, 'table2').
    """
    cols = _fexp_cols(fp, 10)
    panels = {}
    for label, start, end in sample_windows():
        w = subperiod(fp, start, end)
        if len(w):
            panels[label] = _summary_with_tstats(w, cols)
    out = stack_panels(panels) if panels else summarize(fp, cols)
    save_table(out, "table2")
    return out


def table2_events(fp: pd.DataFrame) -> pd.DataFrame:
    """Table 2 before / after each event in config.yaml tests.events (robustness c; extension)."""
    out = stack_panels(summarize_events(fp, _fexp_cols(fp, 10)))
    save_table(out, "table2_events")
    return out


def figure4(fp: pd.DataFrame, fake: bool = False) -> None:
    """Cumulative returns of fexp_1..fexp_5 vs the market. Save to figure_path('figure4')."""
    d = subperiod(fp, CFG["sample"]["start"], CFG["sample"]["end"])
    d = (d if len(d) else fp).sort_values("month").set_index("month")
    mkt = load("market", fake).set_index("month")["mkt_exret"]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for c in _fexp_cols(fp, 5):
        r = d[c].dropna()
        ax.plot(r.index, (1 + r).cumprod(), lw=1.2, label=f"Factor {c.split('_')[1]} exposure")
    m = mkt.reindex(d.index).dropna()
    ax.plot(m.index, (1 + m).cumprod(), color="black", lw=1.6, ls="--", label="Market")
    ax.set_yscale("log")
    ax.set_ylabel("Cumulative return of $1 (log scale)")
    ax.set_title("Factor-exposure portfolios vs the market")
    ax.legend(frameon=False, fontsize=8, ncol=2)
    fig.tight_layout()
    p = figure_path("figure4")
    p.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(p, dpi=200)
    plt.close(fig)


def beta_months(fake: bool = False) -> list[pd.Timestamp]:
    """Formation months present in betas_svd (reads the month column only)."""
    col = pq.read_table(path_for("betas_svd", fake), columns=["month"]).column("month")
    return sorted(pd.DatetimeIndex(pd.Series(col.to_pandas()).unique()))


def load_betas(k: int, fake: bool = False, months: list[pd.Timestamp] | None = None,
               batch_size: int = 200_000) -> pd.DataFrame:
    """betas_svd with only permno, month and beta_1..beta_k, optionally only `months`.

    The real file is ~1 GB of uncompressed float64 in two row groups; pd.read_parquet needs several
    GB of transient copies for it, so read it in batches. Pass `months` in blocks (see `run`) to keep
    the peak near one block; `months=None` reads the whole file and is meant for fake data and tests.
    Values and row order are exactly the file's (sorted by month, then permno).
    """
    cols = [f"beta_{j}" for j in range(1, k + 1)]
    want = set(months) if months is not None else None
    pf = pq.ParquetFile(path_for("betas_svd", fake))
    permno, month, blocks = [], [], []
    for batch in pf.iter_batches(batch_size=batch_size, columns=["permno", "month", *cols], use_threads=False):
        mo = batch.column("month").to_numpy(zero_copy_only=False).astype("datetime64[ns]")
        keep = np.isin(mo, np.array(sorted(want), dtype="datetime64[ns]")) if want is not None else None
        if keep is not None:
            if not keep.any():
                continue
            mo = mo[keep]
        permno.append(batch.column("permno").to_numpy(zero_copy_only=False)[keep] if keep is not None
                      else batch.column("permno").to_numpy(zero_copy_only=False))
        month.append(mo)
        b = np.empty((k, len(mo)), dtype=np.float64)        # (k, n) so the transpose needs no copy
        for j, c in enumerate(cols):
            v = batch.column(c).to_numpy(zero_copy_only=False)
            b[j] = v[keep] if keep is not None else v
        blocks.append(b)
    if not blocks:
        return pd.DataFrame({"permno": np.empty(0, "int64"), "month": np.empty(0, "datetime64[ns]"),
                             **{c: np.empty(0) for c in cols}})
    out = pd.DataFrame(np.concatenate(blocks, axis=1).T, columns=cols, copy=False)
    out.insert(0, "month", np.concatenate(month))
    out.insert(0, "permno", np.concatenate(permno))
    return out


def _month_blocks(months: list[pd.Timestamp], size: int) -> list[list[pd.Timestamp]]:
    """Split a month list into consecutive blocks of `size` months (to bound memory)."""
    return [months[i:i + size] for i in range(0, len(months), size)]


def run(fake: bool = False, block_months: int = 120) -> None:
    """Build factor_portfolios in blocks of formation months, then Table 2, table2_events, Figure 4.

    Each month's portfolios depend only on that month, so blocking changes nothing in the output; it
    keeps peak memory near one block instead of the whole ~1 GB beta panel.
    """
    k = CFG["hedge"]["k_main"]
    crsp = load("crsp_monthly", fake, columns=["permno", "month", "exret", "in_universe"])
    blocks = _month_blocks(beta_months(fake), block_months)
    parts = []
    for i, block in enumerate(blocks, 1):
        part = build_factor_portfolios(load_betas(k, fake, months=block), crsp, k)
        print(f"  factor_portfolios block {i}/{len(blocks)}: {len(part)} months", flush=True)
        if len(part):
            parts.append(part)
    fp = pd.concat(parts, ignore_index=True).sort_values("month").reset_index(drop=True)
    save(fp, "factor_portfolios", fake)
    table2(fp)
    table2_events(fp)
    figure4(fp, fake)
