"""Run the whole pipeline end to end on a synthetic sample, without WRDS.

    python -m lrrep.sample            # or: make sample

Why this exists: CRSP and Compustat are licensed through WRDS and cannot be redistributed, so the
submitted code ships without data. This module lets anyone check that every stage runs, from the
raw downloads to the final tables, in about two minutes on a laptop.

What it does, in order:
  1. Simulates a small market (lrrep.fake.make_fake_data): 300 stocks, 2008-2023, an 8-factor return
     structure, and an alpha driven by characteristics that the factors do NOT explain, so the
     paper's pattern (hedged Sharpe > unhedged Sharpe, no factor premia) should appear.
  2. Writes that market out in the SAME RAW FORMATS the real downloads arrive in
     (data/sample/raw/): a CRSP CIZ monthly file (crsp.msf_v2 columns) with legacy name records
     (crsp.msenames), a CIZ daily file (crsp.dsf_v2), Ken French CSVs, the q5 and Stambaugh-Yuan
     CSVs, the Chen-Zimmermann signed-predictor Parquet file and a Compustat (permno, rdq) pull.
  3. Builds the contract files from those raw files with the SAME functions the real run uses
     (build_monthly_ciz, build_daily, build_factors, characteristics.clean, clean_earnings_dates).
  4. Runs every analysis stage (betas, forecasts, Table 2, Table 6, costs, cash-flow news, Table 8,
     Table 10, comparison) exactly as `python -m lrrep.pipeline` would.

Everything goes to data/sample/ and results/sample/ (both gitignored), never to data/real/ or
results/, so synthetic numbers can never be mistaken for, or overwrite, the real results.
The numbers it prints are SYNTHETIC: they check that the code runs and the signs are sensible,
nothing more.
"""
from __future__ import annotations

import argparse
import shutil
import time

import numpy as np
import pandas as pd

from lrrep.config import CFG, REPO_ROOT

# Synthetic window: long enough for a 60-month forecast training window plus a year of betas, and
# it spans the GFC, COVID and the paper's 2020-06 publication date, so the event splits and the
# post-publication extension produce rows.
SAMPLE_START, SAMPLE_END = "2008-01", "2023-12"
SAMPLE_DATA = "data/sample"
SAMPLE_RESULTS = "results/sample"

# Analysis stages run after the data are built, in dependency order (lrrep.pipeline.STAGES minus
# the three data stages, which this module replaces, the optional `importance` stage, which the
# team dropped, and `code_appendix`, which writes into report/ rather than results/).
ANALYSIS_STAGES = ["betas", "forecasts", "factor_portfolios", "portfolios", "costs",
                   "cashflow_news", "fama_macbeth", "alphas", "comparison"]

# Names given to the 12 synthetic characteristics in the fake Chen-Zimmermann file. Any names work;
# these are real Chen-Zimmermann signal names so the summary table looks like the real one.
SIGNALS = ["BM", "Mom12m", "AssetGrowth", "EP", "Accruals", "ShareIss1Y",
           "IdioVol3F", "BetaLiquidityPS", "ChEQ", "DelBreadth", "NOA", "RoE"]


def _configure() -> None:
    """Point every loader at data/sample and results/sample, and set the synthetic window.

    CFG is a plain dict read at call time by lrrep.config.data_dir / results_dir, so changing it
    here redirects every stage for this process only. config.yaml is not touched."""
    CFG["paths"]["fake_dir"] = SAMPLE_DATA
    CFG["paths"]["results_dir"] = SAMPLE_RESULTS
    CFG["fake"] = {**CFG["fake"], "start": SAMPLE_START, "end": SAMPLE_END}


# ----------------------------------------------------------------- step 2: raw files, WRDS formats

def _french_csv(df: pd.DataFrame, cols: dict[str, str], title: str) -> str:
    """Render monthly decimals as a Ken French library CSV (percent, YYYYMM rows, header row
    starting with a comma, followed by an annual block that the parser must skip)."""
    lines = [title, "", "," + ",".join(cols.values())]
    for _, r in df.iterrows():
        vals = ",".join(f"{100 * r[c]:.4f}" for c in cols)
        lines.append(f"{r['month']:%Y%m},{vals}")
    lines += ["", " Annual Factors: January-December ", "," + ",".join(cols.values()),
              "2000," + ",".join("0.00" for _ in cols)]
    return "\n".join(lines) + "\n"


def write_raw_files(world: dict[str, pd.DataFrame], raw_dir, seed: int) -> dict[str, pd.DataFrame]:
    """Write the simulated market in the raw formats of the real sources.

    Returns the in-memory raw frames that would come back from WRDS (msf_v2, msenames, dsf_v2,
    daily rf, Compustat rdq); the public files (Ken French, q5, SY, Chen-Zimmermann) are written to
    raw_dir and read back by the real parsers."""
    rng = np.random.default_rng(seed)
    (raw_dir / "factors").mkdir(parents=True, exist_ok=True)
    (raw_dir / "chars").mkdir(parents=True, exist_ok=True)
    mon, daily, fx = world["crsp_monthly"], world["crsp_daily"], world["factors_ext"]

    # CRSP CIZ monthly (crsp.msf_v2). mthcaldt is the last trading day, mthcap is in $ thousands.
    last_td = daily.assign(month=daily["date"] + pd.offsets.MonthEnd(0)).groupby("month")["date"].max()
    msf = pd.DataFrame({
        "permno": mon["permno"].to_numpy(),
        "mthcaldt": mon["month"].map(last_td).to_numpy(),
        "mthret": mon["ret"].to_numpy(),
        "mthcap": mon["me"].to_numpy() * 1000.0,
    })
    msf["shrout"] = 10_000.0
    msf["mthprc"] = msf["mthcap"] / msf["shrout"]

    # Legacy name records (crsp.msenames): one share/exchange code per stock, and about 5% of
    # stocks are not common shares (shrcd 73, e.g. ETFs/REIT-like), which the universe filter must
    # drop. A tenth of stocks change exchange halfway through, to exercise the dated join.
    permnos = np.sort(mon["permno"].unique())
    exch = mon.groupby("permno")["exchcd"].first().reindex(permnos).to_numpy()
    shrcd = np.where(rng.random(len(permnos)) < 0.05, 73, rng.choice([10, 11], len(permnos)))
    lo, hi, mid = pd.Timestamp("1900-01-01"), pd.Timestamp("2099-12-31"), mon["month"].median()
    names = pd.DataFrame({"permno": permnos, "namedt": lo, "nameendt": hi, "shrcd": shrcd, "exchcd": exch})
    switch = rng.random(len(permnos)) < 0.10
    before = names[switch].assign(nameendt=mid)
    after = names[switch].assign(namedt=mid + pd.Timedelta(days=1), exchcd=3)
    names = pd.concat([names[~switch], before, after], ignore_index=True)

    # CRSP CIZ daily (crsp.dsf_v2: permno, dlycaldt -> date, dlyret -> ret) and the daily
    # Fama-French risk-free rate (decimals).
    dsf = daily[["permno", "date", "ret"]].copy()
    rf_daily = daily.groupby("date", as_index=False)["rf"].first()

    # Fama-French factors: the 3-factor file (market and rf for `market`), the 5-factor file and
    # momentum, as the Ken French library zips them, in PERCENT.
    mkt = world["market"]
    ff3 = mkt.rename(columns={"mkt_exret": "Mkt-RF", "rf": "RF"}).assign(SMB=fx["smb"].to_numpy(),
                                                                          HML=fx["hml"].to_numpy())
    (raw_dir / "factors" / "F-F_Research_Data_Factors.CSV").write_text(
        _french_csv(ff3, {"Mkt-RF": "Mkt-RF", "SMB": "SMB", "HML": "HML", "RF": "RF"}, "synthetic FF3"))
    ff5 = fx.assign(rf=mkt["rf"].to_numpy())
    (raw_dir / "factors" / "F-F_Research_Data_5_Factors_2x3.CSV").write_text(_french_csv(
        ff5, {"mkt_rf": "Mkt-RF", "smb": "SMB", "hml": "HML", "rmw": "RMW", "cma": "CMA", "rf": "RF"},
        "synthetic FF5"))
    (raw_dir / "factors" / "F-F_Momentum_Factor.CSV").write_text(
        _french_csv(fx, {"umd": "Mom   "}, "synthetic momentum"))
    # q5 (global-q.org, percent) and Stambaugh-Yuan M4.csv (decimals; the real file ends 2016-12).
    q5 = pd.DataFrame({"year": fx["month"].dt.year, "month": fx["month"].dt.month,
                       "R_F": 100 * mkt["rf"].to_numpy(), "R_MKT": 100 * fx["mkt_rf"].to_numpy(),
                       "R_ME": 100 * fx["q_me"], "R_IA": 100 * fx["q_ia"],
                       "R_ROE": 100 * fx["q_roe"], "R_EG": 100 * fx["q_eg"]})
    q5.to_csv(raw_dir / "factors" / "q5_factors_monthly_2024.csv", index=False)
    sy = fx[fx["month"] <= "2016-12-31"]
    pd.DataFrame({"YYYYMM": sy["month"].dt.strftime("%Y%m").astype(int), "MKTRF": sy["mkt_rf"],
                  "SMB": sy["smb"], "MGMT": sy["sy_mgmt"], "PERF": sy["sy_perf"], "RF": 0.0}
                 ).to_csv(raw_dir / "factors" / "M4.csv", index=False)

    # Chen-Zimmermann signed predictors (permno, yyyymm, one column per signal; Size is NOT in the
    # public file and is rebuilt from CRSP). Raw values = latent characteristic on an arbitrary
    # scale, with 3% missing at random; one extra signal is mostly missing so the coverage rule
    # has something to drop.
    ch = world["chars_clean"]
    cz = pd.DataFrame({"permno": ch["permno"].astype("float64"),
                       "yyyymm": ch["month"].dt.strftime("%Y%m").astype(int)})
    for j, name in enumerate(SIGNALS):
        x = ch[f"c_{j + 1:02d}"].to_numpy() * (j + 1) + 0.5 * j
        x[rng.random(len(x)) < 0.03] = np.nan
        cz[name] = x.astype("float32")
    cz["SparseSignal"] = np.where(rng.random(len(cz)) < 0.5, np.nan, rng.standard_normal(len(cz))).astype("float32")
    cz.to_parquet(raw_dir / "chars" / "signed_predictors_dl_wide.parquet", index=False)

    # Compustat comp.fundq announcement dates after the CUSIP link: (permno, rdq) with the
    # duplicate rows restatements create, which clean_earnings_dates must drop.
    ed = world["earnings_dates"]
    rdq = pd.concat([ed, ed.sample(frac=0.05, random_state=seed)], ignore_index=True)

    return {"msf": msf, "names": names, "dsf": dsf, "rf_daily": rf_daily, "rdq": rdq}


# ----------------------------------------------------------------- step 3: build contract files

def build_contract_files(raw: dict[str, pd.DataFrame], raw_dir) -> None:
    """Turn the raw files into the contract files with the real-data code paths, then save
    (lrrep.io.save validates every file against lrrep.contracts)."""
    from lrrep.data import crsp, external_factors
    from lrrep.forecast import characteristics
    from lrrep.io import save, save_table

    # market: the Ken French 3-factor file, percent -> decimals (as crsp.pull_risk_free_and_market)
    ff3 = external_factors.parse_french(external_factors._read_text(raw_dir / "factors" / "F-F_Research_Data_Factors.CSV"))
    market = pd.DataFrame({"month": ff3["month"], "mkt_exret": ff3["Mkt-RF"] / 100, "rf": ff3["RF"] / 100})
    save(market, "market", fake=True)

    # crsp_monthly: CIZ returns + legacy share/exchange codes, NYSE-20th-percentile universe
    monthly = crsp.build_monthly_ciz(raw["msf"], raw["names"], market)
    save(monthly, "crsp_monthly", fake=True)
    save_table(crsp.summary_stats(monthly), "summary_stats")

    # crsp_daily: daily returns of every stock that is ever in the universe, minus daily rf
    membership = monthly.loc[monthly["in_universe"], ["permno", "in_universe"]].drop_duplicates("permno")
    save(crsp.build_daily(raw["dsf"], raw["rf_daily"], membership), "crsp_daily", fake=True)

    # earnings_dates, factors_ext, chars_clean
    save(crsp.clean_earnings_dates(raw["rdq"]), "earnings_dates", fake=True)
    save(external_factors.build_factors(raw_dir / "factors"), "factors_ext", fake=True)
    uni = monthly.loc[monthly["in_universe"], ["permno", "month"]]
    signals = characteristics.add_crsp_signals(characteristics.load_raw_signals(raw_dir / "chars", keep=uni), monthly)
    characteristics.characteristics_summary(signals)
    save(characteristics.clean(signals, monthly), "chars_clean", fake=True)


# ----------------------------------------------------------------- driver

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--keep", action="store_true", help="reuse data/sample if it exists (skip steps 1-3)")
    a = p.parse_args(argv)

    _configure()
    from lrrep.config import data_dir, results_dir
    from lrrep.fake import make_fake_data
    from lrrep.pipeline import run_stage

    t0 = time.time()
    out = data_dir(fake=True)
    if not (a.keep and (out / "chars_clean.parquet").exists()):
        if out.exists():
            shutil.rmtree(out)                      # start clean: no stale derived files
        print(f"[1/4] simulating a synthetic market, {SAMPLE_START}..{SAMPLE_END}")
        world = make_fake_data()
        print("[2/4] writing raw files in WRDS / public-source formats to", out.relative_to(REPO_ROOT) / "raw")
        raw = write_raw_files(world, out / "raw", CFG["seed"])
        print("[3/4] building contract files with the real-data code")
        build_contract_files(raw, out / "raw")
    print("[4/4] running the analysis stages")
    for s in ANALYSIS_STAGES:
        t = time.time()
        run_stage(s, fake=True)
        print(f"[ok]   {s} ({time.time() - t:.1f}s)")
    res = results_dir()
    print(f"\nDone in {time.time() - t0:.0f}s. SYNTHETIC results (do not report): "
          f"{(res / 'tables').relative_to(REPO_ROOT)}/ and {(res / 'figures').relative_to(REPO_ROOT)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
