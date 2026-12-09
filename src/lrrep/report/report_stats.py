"""Statistics quoted in the report prose that no other stage writes to a table.

    python -m lrrep.pipeline --stage report_stats

Owner: Member 1.

Table 6 gives means, standard deviations and Sharpe ratios, but the report also quotes
Newey-West t-statistics on the portfolio means, the growth of a dollar, worst months, maximum
drawdowns, and the Sharpe ratio as a function of the number of factors hedged. Those were
computed ad hoc while writing, which left numbers in the report that `pipeline --all` did not
reproduce. This stage computes them from the same `portfolios` file every other stage uses and
writes them to `results/tables/report_stats.csv`, so every figure quoted in the report comes out
of the pipeline and can be checked against it.
"""
from __future__ import annotations

import pandas as pd

from lrrep.config import CFG
from lrrep.io import load, save_table
from lrrep.stats import nw_mean_test, sharpe_annual, subperiod

MAIN = ["mkt", "ls_main", "bn_main"]
LABEL = {"mkt": "Market", "ls_main": "Long-short, unhedged", "bn_main": "Beta-neutral, hedged"}


def _drawdown(r: pd.Series) -> float:
    """Deepest peak-to-trough fall of the cumulative return, in percent."""
    cum = (1.0 + r.fillna(0.0)).cumprod()
    return float((cum / cum.cummax() - 1.0).min() * 100.0)


def report_stats(pf: pd.DataFrame) -> pd.DataFrame:
    start, paper_end = CFG["sample"]["start"], CFG["sample"]["paper_end"]
    rep = subperiod(pf, start, paper_end)
    rows: list[dict] = []

    # per-portfolio statistics over the replication sample
    for c in MAIN:
        mean, t = nw_mean_test(rep[c])
        rows += [
            {"panel": f"{start}..{paper_end}", "series": LABEL[c], "stat": "Mean %/mo",
             "value": mean * 100.0},
            {"panel": f"{start}..{paper_end}", "series": LABEL[c], "stat": "NW t-stat (mean)",
             "value": t},
            {"panel": f"{start}..{paper_end}", "series": LABEL[c], "stat": "Sharpe (ann.)",
             "value": sharpe_annual(rep[c])},
            {"panel": f"{start}..{paper_end}", "series": LABEL[c], "stat": "Growth of $1",
             "value": float((1.0 + rep[c].fillna(0.0)).prod())},
            {"panel": f"{start}..{paper_end}", "series": LABEL[c], "stat": "Worst month %",
             "value": float(rep[c].min() * 100.0)},
            {"panel": f"{start}..{paper_end}", "series": LABEL[c], "stat": "Max drawdown %",
             "value": _drawdown(rep[c])},
        ]

    # growth of a dollar in each subperiod (Figures 7 to 9)
    for s, e in CFG["tests"]["subperiods"]:
        d = subperiod(pf, s, e)
        for c in MAIN:
            rows.append({"panel": f"{s}..{e}", "series": LABEL[c], "stat": "Growth of $1",
                         "value": float((1.0 + d[c].fillna(0.0)).prod())})

    # Sharpe ratio against the number of factors hedged (Figure 6)
    for model in ("ols", "lasso", "rf"):
        if f"ls_{model}" not in rep.columns:
            continue
        for k in [0] + list(CFG["hedge"]["k_list"]):
            col = f"ls_{model}" if k == 0 else f"bn_{model}_k{k}"
            if col in rep.columns:
                rows.append({"panel": f"{start}..{paper_end}", "series": model.upper(),
                             "stat": f"Sharpe, K={k}" if k else "Sharpe, unhedged",
                             "value": sharpe_annual(rep[col])})

    return pd.DataFrame(rows).set_index(["panel", "series", "stat"])


def run(fake: bool = False) -> None:
    out = report_stats(load("portfolios", fake))
    save_table(out, "report_stats")
    print(f"  report_stats: {len(out)} statistics")


if __name__ == "__main__":
    run()
