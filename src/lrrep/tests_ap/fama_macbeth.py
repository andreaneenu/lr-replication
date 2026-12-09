"""Fama-MacBeth predictive cross-sectional regressions (paper Table 8).

Owner: Member 4. Reads: mu_hat, betas_svd, crsp_monthly. Writes: results/tables/table8.csv.
Spec: docs/members/member-4.md

Each formation month t, regress exret_{t+1} across stocks on:
  (1) a constant and mu_hat_t
  (2) a constant, mu_hat_t and beta_1..beta_K at t  (K = 5 and K = k_main)
Report the time-series average of each slope with Newey-West t-stats (lrrep.stats.nw_mean_test).
Paper finding: the mu_hat slope is positive, below 1, and stays significant (often more so)
when betas are added. Optional: weighted by market cap (Table 9).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from lrrep.config import CFG
from lrrep.io import load, save_table
from lrrep.portfolios.factor_exposure import (
    _beta_slice,
    _month_blocks,
    beta_months,
    load_betas,
    sample_windows,
)
from lrrep.stats import nw_mean_test


def _panel(mu_hat, betas_svd, crsp_monthly, mu_col: str, k: int, sample_k: int | None = None) -> pd.DataFrame:
    """Rows for the cross-sectional regressions.

    `sample_k` (default k) fixes which stocks are in the sample: those with beta_1..beta_sample_k.
    Passing sample_k > k gives the "mu only" regression on exactly the stocks the beta
    specifications use, so a change in t-statistics cannot come from a change in the sample.
    """
    sample_k = k if sample_k is None else sample_k
    cur = crsp_monthly[["permno", "month", "in_universe"]]
    nxt = crsp_monthly[["permno", "month", "exret"]].copy()
    nxt["month"] = nxt["month"] - pd.offsets.MonthEnd(1)  # t+1 return indexed by formation month t
    nxt = nxt.rename(columns={"exret": "exret_next"})
    bcols = [f"beta_{j}" for j in range(1, sample_k + 1)]
    d = (mu_hat[["permno", "month", mu_col]]
         .merge(cur, on=["permno", "month"])
         .merge(nxt, on=["permno", "month"]))
    # filter before the wide beta merge: same rows, but avoids copying a 50-column panel twice
    d = d[d["in_universe"].astype(bool)].dropna(subset=[mu_col, "exret_next"])
    if sample_k > 0:
        d = d.merge(_beta_slice(betas_svd, bcols), on=["permno", "month"]).dropna(subset=bcols)
    return d


def monthly_slopes(mu_hat, betas_svd, crsp_monthly, mu_col: str, k: int,
                   sample_k: int | None = None) -> pd.DataFrame:
    """One row per formation month: slopes of the cross-sectional OLS.

    exret_{t+1} = a + b*mu_hat_t [+ c_1 beta_1,t + ... + c_k beta_k,t]. k = 0 means mu_hat only.
    Columns: const, mu, [beta_1..beta_k], r2, n. Index: formation month.
    """
    d = _panel(mu_hat, betas_svd, crsp_monthly, mu_col, k, sample_k)
    xcols = [mu_col] + [f"beta_{j}" for j in range(1, k + 1)]
    names = ["const", "mu"] + [f"beta_{j}" for j in range(1, k + 1)]
    out = {}
    for t, g in d.groupby("month", sort=True):
        if len(g) < len(xcols) + 5:
            continue
        X = np.column_stack([np.ones(len(g)), g[xcols].to_numpy(float)])
        y = g["exret_next"].to_numpy(float)
        coef, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ coef
        tss = ((y - y.mean()) ** 2).sum()
        out[t] = dict(zip(names, coef, strict=True)) | {"r2": 1 - (resid @ resid) / tss if tss > 0 else np.nan, "n": len(g)}
    res = pd.DataFrame.from_dict(out, orient="index")
    res.index.name = "month"
    return res


def table8(slopes_by_spec: dict[str, pd.DataFrame], save: bool = True) -> pd.DataFrame:
    """Average slopes and NW t-stats per specification; save_table(..., 'table8').

    save=False is for tests, so they do not overwrite the committed real-data table.

    One row per (spec, term): the constant and the mu_hat slope (slopes on the individual betas are
    not reported, as in the paper), plus the average R-squared and average number of stocks.
    """
    rows = []
    for spec, s in slopes_by_spec.items():
        for term in ("const", "mu"):
            m, t = nw_mean_test(s[term])
            rows.append({"spec": spec, "term": term, "Mean": m, "NW t-stat": t})
        rows.append({"spec": spec, "term": "R2 (avg)", "Mean": s["r2"].mean(), "NW t-stat": np.nan})
        rows.append({"spec": spec, "term": "N stocks (avg)", "Mean": s["n"].mean(), "NW t-stat": np.nan})
        rows.append({"spec": spec, "term": "N months", "Mean": float(len(s)), "NW t-stat": np.nan})
    out = pd.DataFrame(rows).set_index(["spec", "term"])
    if save:
        save_table(out, "table8")
    return out


def _controls_label(k: int, sample_k: int) -> str:
    """Row label of a Table 8 specification: mu alone, or mu plus k beta controls."""
    if k == 0:
        return "mu only" if sample_k == 0 else f"mu only, {sample_k}-beta sample"
    return f"mu + {k} betas"


def _in_window(slopes: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    """Keep formation months whose REALIZED return month t+1 falls inside [start, end]."""
    realized = pd.DatetimeIndex(slopes.index) + pd.offsets.MonthEnd(1)
    lo = pd.Timestamp(start) + pd.offsets.MonthEnd(0)
    hi = pd.Timestamp(end) + pd.offsets.MonthEnd(0)
    return slopes[(realized >= lo) & (realized <= hi)]


def run(fake: bool = False, mu_col: str | None = None, block_months: int = 120) -> None:
    """Table 8. Main model is mu_rf (the paper's random forest) when it is populated, else mu_ols.

    The paper window gets all three forecast models; the extension windows get the main model only.
    """
    k_main = CFG["hedge"]["k_main"]
    mu = load("mu_hat", fake)
    crsp = load("crsp_monthly", fake, columns=["permno", "month", "exret", "in_universe"])
    main = mu_col or ("mu_rf" if mu["mu_rf"].notna().any() else "mu_ols")
    others = [c for c in ("mu_rf", "mu_lasso", "mu_ols") if c != main and mu[c].notna().any()]
    models = [main] + others
    # (regressors, sample). The second "mu only" uses the stocks the beta specs use, so the change
    # in t-statistics across specifications cannot be a change in the sample.
    ks = [(0, 0), (0, k_main), (5, 5), (k_main, k_main)]

    # Each month's cross-sectional regression stands alone, so run the panel in blocks of formation
    # months: the real betas_svd is ~1 GB and does not fit alongside the merged panel.
    months = sorted(set(beta_months(fake)) | set(pd.DatetimeIndex(mu["month"].unique())))
    blocks = _month_blocks(months, block_months)
    parts: dict[tuple[str, int, int], list[pd.DataFrame]] = {
        (m, k, sk): [] for m in models for k, sk in ks}
    for i, block in enumerate(blocks, 1):
        mo = pd.DatetimeIndex(block)
        mu_b = mu[mu["month"].isin(mo)]
        crsp_b = crsp[crsp["month"].isin(mo.union(mo + pd.offsets.MonthEnd(1)))]
        betas = load_betas(k_main, fake, months=block)
        for m in models:
            for k, sk in ks:
                slope = monthly_slopes(mu_b, betas, crsp_b, m, k, sk)
                if len(slope):
                    parts[(m, k, sk)].append(slope)
        print(f"  table8 block {i}/{len(blocks)}: {len(block)} months", flush=True)
        del betas, mu_b, crsp_b
    slopes = {key: (pd.concat(v).sort_index() if v else pd.DataFrame()) for key, v in parts.items()}
    specs = {}
    for label, start, end in sample_windows():
        for m in models if label.endswith("(paper)") else [main]:
            for k, sk in ks:
                w = _in_window(slopes[(m, k, sk)], start, end)
                if len(w):
                    tag = f"{m}{' [main]' if m == main else ''}"
                    specs[f"{label} | {tag} | {_controls_label(k, sk)}"] = w
    table8(specs)
