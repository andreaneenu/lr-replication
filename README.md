# Replicating Lopez-Lira & Roussanov (2023)

Code for our MGT 6078 group replication and extension of **"Do Common Factors Really Explain the
Cross-Section of Stock Returns?"** by Alejandro Lopez-Lira and Nikolai Roussanov (February 2023 version).

**The claim we test.** Stock characteristics predict returns, but not because they measure exposure
to common risk factors. A long-short portfolio built from return forecasts and hedged against 50 latent
factors still earns a high Sharpe ratio (paper Table 6: 2.31 hedged vs 0.84 unhedged vs 0.52 market,
1974-2021). That contradicts the Arbitrage Pricing Theory.

**Our extension.** Does the factor-neutral anomaly survive after the paper became public (2020 on,
including COVID) and after trading costs, and do its returns arrive with earnings (cash-flow) news?

**Headline results (real data, 1974-2021):**

| Annualized Sharpe ratio | ours | paper |
| --- | --- | --- |
| Market | 0.52 | 0.52 |
| Long-short, unhedged | 0.69 | 0.84 |
| Beta-neutral (hedged against 50 factors) | **1.86** | **2.31** |

Every table and figure is in [`results/`](results/), produced by the code in this repository.
Choices that differ from the paper, with the reason and likely effect, are in
[`docs/DEVIATIONS.md`](docs/DEVIATIONS.md).

---

## Contents

1. [Quick start: run everything on synthetic data (no WRDS needed)](#1-quick-start-run-everything-on-synthetic-data-no-wrds-needed)
2. [Full replication with your own WRDS account](#2-full-replication-with-your-own-wrds-account)
3. [How the pipeline works](#3-how-the-pipeline-works)
4. [Where each result comes from](#4-where-each-result-comes-from)
5. [Repository layout](#5-repository-layout)
6. [Settings, tests and conventions](#6-settings-tests-and-conventions)

**About the data.** CRSP and Compustat are licensed through WRDS, and our license does not allow us
to redistribute them, so **no data is included**. Section 1 runs the full pipeline on a simulated
dataset with the same structure. Section 2 explains how to pull the real data with your own WRDS
credentials and reproduce our numbers.

---

## 1. Quick start: run everything on synthetic data (no WRDS needed)

Requirements: Python 3.10 or newer (tested on 3.13) and about 2 GB of free memory.

```bash
cd lr-replication
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"            # numpy, pandas, scipy, scikit-learn, statsmodels, pyarrow, matplotlib, pytest

python -m lrrep.sample             # or: make sample      (about 2 minutes)
```

What `python -m lrrep.sample` does ([`src/lrrep/sample.py`](src/lrrep/sample.py)):

1. **Simulates a market**: 300 stocks, daily returns 2008-2023 with an 8-factor structure, 12
   persistent characteristics, and an expected return driven by the characteristics that the factors
   do *not* explain (so the paper's pattern should show up).
2. **Writes it in the raw formats of the real sources** to `data/sample/raw/`: a CRSP CIZ monthly
   file (`crsp.msf_v2` columns) with legacy name records (`crsp.msenames`), a CIZ daily file
   (`crsp.dsf_v2`), Compustat announcement dates, Ken French factor CSVs, the q5 and
   Stambaugh-Yuan CSVs, and the Chen-Zimmermann signal file.
3. **Builds the cleaned data files from those raw files with the same functions the real run uses**
   (universe filter, delisting/risk-free handling, factor parsing, characteristic ranking).
4. **Runs every analysis stage**: SVD betas, return forecasts (OLS, LASSO, random forest), Table 2,
   Table 6 and Figures 6-9, trading costs, the cash-flow news test, Table 8 (Fama-MacBeth), Table 10
   (alphas) and the paper-vs-ours comparison.

Outputs go to `results/sample/tables/` and `results/sample/figures/`, never to `results/`, so they
cannot overwrite the real results. **These numbers are synthetic.** They show that the code runs end to
end and that the signs make sense; they say nothing about real markets.

To run the unit tests as well (they use a separate small simulated dataset):

```bash
python -m lrrep.fake               # writes simulated contract files to data/fake/
python -m pytest                   # all tests should pass
```

---

## 2. Full replication with your own WRDS account

### 2.1 What you need

| Source | Access | Used for |
| --- | --- | --- |
| **CRSP** (via WRDS): `crsp.msf_v2`, `crsp.dsf_v2` (CIZ format), `crsp.msenames` (legacy share/exchange codes), `crsp.stksecurityinfohist` (CUSIP history) | WRDS subscription | stock returns, market cap, universe |
| **Compustat** (via WRDS): `comp.fundq`, `comp.security` | WRDS subscription | earnings announcement dates (extension) |
| Ken French data library: F-F 3 factors (monthly and daily), F-F 5 factors 2x3, momentum | public, downloaded automatically | risk-free rate, market, alpha models |
| q5 factors ([global-q.org](https://global-q.org)), Stambaugh-Yuan M4 factors | public, downloaded automatically | alpha models |
| Chen-Zimmermann *Open Source Asset Pricing* signed firm-level predictors | public, download by hand (step 4) | characteristics for the return forecasts |

The CRSP-Compustat Merged (CCM) link table is **not** needed: our accounts could not read it, so
announcement dates are linked to CRSP by 8-digit CUSIP instead (DEVIATIONS row 9).

The real run is heavy: the daily file has about 48 million rows and the beta file is about 1 GB.
Plan for at least 16 GB of RAM and a few hours, most of it the WRDS download and the random forests.

### 2.2 Step by step

All commands run from the repository root, inside the virtual environment from Section 1.

**Step 1. Install the WRDS client and log in once.**

```bash
pip install -e ".[wrds]"
python -c "import wrds; wrds.Connection()"
```

It asks for your WRDS username and password and offers to create `~/.pgpass`, so later runs log in
without asking. Never put credentials in the repository.

**Step 2. Choose a data folder outside the repository.**

```bash
export LRREP_DATA_DIR="$HOME/lr-data"        # Windows (PowerShell): $env:LRREP_DATA_DIR="C:\lr-data"
mkdir -p "$LRREP_DATA_DIR/raw/chars"
```

Without `LRREP_DATA_DIR`, data goes to `data/real/` inside the repository, which git ignores.

**Step 3. Pull CRSP and Compustat (stage `crsp`).**

```bash
python -m lrrep.pipeline --stage crsp
```

This runs, in order ([`src/lrrep/data/crsp.py`](src/lrrep/data/crsp.py) `run()`):

1. `market.parquet`: monthly market excess return and risk-free rate from the Ken French library.
2. `crsp_monthly.parquet`: [`scripts/download_crsp_monthly.py`](scripts/download_crsp_monthly.py)
   pulls `crsp.msf_v2` one year at a time (1965-2024), attaches the legacy share code and exchange code
   valid on each date from `crsp.msenames`, and builds the universe: share codes 10/11, exchanges
   NYSE/AMEX/NASDAQ, market cap at least the NYSE 20th percentile that month. Yearly batches are kept
   in `monthly_batches/`, so an interrupted pull resumes where it stopped.
3. `crsp_daily.parquet`: [`scripts/download_crsp_daily.py`](scripts/download_crsp_daily.py) pulls
   `crsp.dsf_v2` year by year for every stock that is ever in the universe and subtracts the daily
   risk-free rate.
4. `earnings_dates.parquet`: Compustat `comp.fundq.rdq`, linked to CRSP `permno` through the 8-digit
   CUSIP (`comp.security` to `crsp.stksecurityinfohist`). The match rate by decade is printed.

The stage never overwrites an existing file; delete a file to pull it again.

**Step 4. Download the Chen-Zimmermann characteristics (by hand).**

From [openassetpricing.com](https://www.openassetpricing.com/data/), download the firm-level
*signed* predictors in wide format (`signed_predictors_dl_wide`). We used the October 2026 release.
The code expects it as Parquet at:

```
$LRREP_DATA_DIR/raw/chars/signed_predictors_dl_wide.parquet
```

If your download is a CSV (it is several GB), convert it once:

```bash
python -c "import pyarrow.csv as c, pyarrow.parquet as p; p.write_table(c.read_csv('signed_predictors_dl_wide.csv'), '$LRREP_DATA_DIR/raw/chars/signed_predictors_dl_wide.parquet')"
```

The file needs a `permno` column, a `yyyymm` column, and one column per signal. Signals dated
`yyyymm` are already lagged by the authors so that they are known at the end of that month; the code
uses them to predict the next month's return and does not shift them again.

**Step 5. Run everything else.**

```bash
python -m lrrep.pipeline --all --keep-going
```

`--all` runs every stage in order (Section 3). The `crsp` stage only checks the files from step 3,
`factors` downloads the public factor files into `$LRREP_DATA_DIR/raw/factors/`, and the optional
`importance` stage is reported as not built (we dropped it), which `--keep-going` skips. To rerun a
single stage, for example after changing a setting:

```bash
python -m lrrep.pipeline --stage portfolios
python -m lrrep.pipeline --list            # every stage, its module and owner
```

Tables are written to `results/tables/*.csv` and figures to `results/figures/*.png`, replacing the
ones in this repository. Section 4 maps each file to the paper.

### 2.3 Differences you may see

- WRDS data are revised over time, and Chen-Zimmermann releases change, so a new pull can move the
  numbers slightly.
- The return forecasts use a random forest with a fixed seed (`seed` in `config.yaml`); results can
  still differ in the last digits across scikit-learn versions and machines.
- The sample runs to 2024-12 (`sample.end` in `config.yaml`); replication tables stop at 2021-12
  (`sample.paper_end`) to match the paper.

---

## 3. How the pipeline works

Each stage reads and writes Parquet files with a fixed format (column names, keys, types), checked on
every save. The formats are documented in [`docs/CONTRACTS.md`](docs/CONTRACTS.md) and enforced by
[`src/lrrep/contracts.py`](src/lrrep/contracts.py).

```
CRSP (WRDS) ──► crsp_daily ──► betas: SVD of 252 days of returns ──► betas_svd ─┬─► factor_portfolios: Table 2, Table 8 (Fama-MacBeth)
           └──► crsp_monthly, market ──────────────────────────────────────────┤
Chen-Zimmermann ──► chars: rank-standardized characteristics ──► chars_clean     │
                     └──► forecasts: OLS / LASSO / random forest ──► mu_hat ───┴─► portfolios: Table 6, Figures 6-9
                                                                                    ├─► costs (extension)
Compustat (WRDS) ──► earnings_dates ─────────────────────────────────────────────┼─► cashflow_news (extension)
Ken French, q5, Stambaugh-Yuan ──► factors_ext ──────────────────────────────────┴─► alphas: Table 10 ──► comparison
```

| # | Stage | Module | What it does | Paper |
| --- | --- | --- | --- | --- |
| 1 | `crsp` | `data/crsp.py` | Pull CRSP/Compustat, build the universe | Sec. 3 |
| 2 | `factors` | `data/external_factors.py` | Fama-French 5 + momentum, q5, Stambaugh-Yuan factors | Tables 10-11 |
| 3 | `betas` | `betas/svd.py` | Each month, SVD of the last 252 days of excess returns; betas on the first 100 latent factors | Sec. 2.1, Fig. 1 |
| 4 | `chars` | `forecast/characteristics.py` | Merge signals to the universe, keep well-covered ones, rank to [-1, 1] each month | Sec. 3.1 |
| 5 | `forecasts` | `forecast/models.py` | Rolling 60-month OLS, LASSO and random forest forecasts of next month's excess return | Sec. 2.4 |
| 6 | `importance` | `forecast/importance.py` | Optional feature importance (not built) | |
| 7 | `factor_portfolios` | `portfolios/factor_exposure.py` | Zero-cost portfolios with unit exposure to one latent factor | Table 2, Fig. 4 |
| 8 | `portfolios` | `portfolios/main_portfolios.py` | Unhedged long-short and beta-neutral portfolios from the forecasts | Table 6, Figs. 6-9 |
| 9 | `costs` | `portfolios/costs.py` | Turnover, returns after trading costs, break-even cost | extension |
| 10 | `cashflow_news` | `tests_ap/cashflow_news.py` | Share of the hedged return earned around earnings announcements | extension |
| 11 | `fama_macbeth` | `tests_ap/fama_macbeth.py` | Cross-sectional regressions of returns on forecasts and betas | Table 8 |
| 12 | `alphas` | `tests_ap/alphas.py` | Alphas of both portfolios under CAPM, FF3, FF5+UMD, q5, Stambaugh-Yuan | Tables 10-11 |
| 13 | `comparison` | `report/comparison.py` | Paper-vs-ours table | |
| 14 | `code_appendix` | `report/code_appendix.py` | Prints all source code into the report appendix | |

**The core idea in code.** Both portfolios come from one solver,
[`src/lrrep/portfolios/solver.py`](src/lrrep/portfolios/solver.py): each month, find the
smallest weights `w` (minimum sum of squared weights) with `sum(w) = 0` and `w' mu = 1` (unhedged), and additionally
`w' beta_k = 0` for k = 1..50 (beta-neutral). This is the paper's eqs. 27-39.

**Timing.** A row dated month t uses only information known at the end of t. Betas, characteristics
and forecasts are indexed by the formation month t and predict or hedge the return in t+1; portfolio
returns are stored at the month they are earned (t+1). Look-ahead tests in `tests/` check this for
the betas, the factor portfolios and the forecasts (they truncate the data after t and confirm the
month-t output does not change).

---

## 4. Where each result comes from

All under `results/tables/` (CSV) and `results/figures/` (PNG).

| File | Content | Paper | Stage |
| --- | --- | --- | --- |
| `summary_stats.csv` | Universe size, returns and market cap by decade | Data section | `crsp` |
| `summary_chars.csv`, `summary_chars_coverage.csv` | Characteristics used and their coverage | Sec. 3.1 | `chars` |
| `figure1.png` | Variance explained by the first k latent factors | Figure 1 | `betas` |
| `table2.csv`, `table2_events.csv`, `figure4.png` | Returns of factor-exposure portfolios (no factor premium) | Table 2, Figure 4 | `factor_portfolios` |
| `forecast_quality.csv` | Out-of-sample fit of each forecast model | Sec. 2.4 | `forecasts` |
| `table6.csv` | Market, unhedged and hedged portfolios by subperiod | **Table 6** | `portfolios` |
| `figure6.png` | Sharpe ratio vs number of factors hedged | Figure 6 | `portfolios` |
| `figure7.png`-`figure9.png` | Cumulative returns, full sample, 1974-99, 2000-21 | Figures 7-9 | `portfolios` |
| `table6_events.csv` | Before/after Volcker, GFC, COVID, and **publication (2020-06)** | extension | `portfolios` |
| `table6_weekly.csv` | Weekly-return betas and quarterly rebalancing | robustness | `portfolios` |
| `costs.csv` | Turnover, Sharpe after 5-50 bp costs, break-even cost | extension | `costs` |
| `cashflow_news.csv` | Return earned on earnings-announcement days | extension | `cashflow_news` |
| `table8.csv` | Fama-MacBeth: forecasts vs betas | Table 8 | `fama_macbeth` |
| `table10.csv`, `table10_post.csv`, `table10_alphas.png` | Alphas under five factor models, full and post-publication | Tables 10-11 | `alphas` |
| `comparison.csv` | Every headline number, paper vs ours | | `comparison` |
| `pipeline_flow.png` | One-slide method diagram (no data) | | `python -m lrrep.forecast.flowchart` |

---

## 5. Repository layout

```
config.yaml              every setting: sample dates, windows, K, costs, seed
src/lrrep/
  sample.py              one-command synthetic run (Section 1)
  pipeline.py            runs the stages in order (Section 3)
  config.py, io.py       settings; read/write data files (validated)
  contracts.py           the format of every data file
  fake.py                simulated market used by sample.py and the tests
  stats.py, timing.py    Sharpe ratios, Newey-West t-stats, subperiods; look-ahead checks
  data/                  CRSP/Compustat pulls, external factors
  betas/                 SVD betas
  forecast/              characteristics, forecast models, method diagram
  portfolios/            solver, factor-exposure portfolios, main portfolios, costs
  tests_ap/              Fama-MacBeth, alphas, cash-flow news
  report/                paper-vs-ours comparison, code appendix
scripts/                 year-by-year WRDS download scripts (called by the crsp stage)
tests/                   unit and look-ahead tests (pytest)
results/                 our tables and figures from the real data
docs/                    CONTRACTS (file formats), DEVIATIONS (vs the paper), PAPER_NOTES, PLAN
report/, slides/         report sections and the presentation outline
```

---

## 6. Settings, tests and conventions

- **Settings**: everything that could be tuned (windows, number of factors hedged, forecast
  retraining frequency, cost levels, event dates, random seed) is in [`config.yaml`](config.yaml)
  and read from there by the analysis code. (The WRDS download scripts set their own 1965-2024 pull
  window at the top of each script.)
- **Tests**: `python -m lrrep.fake && python -m pytest`. They check the solver's constraints, each
  stage's output format, and that no predictive step uses future data.
- **Lint**: `ruff check src tests`.
- **Units**: returns are decimals (0.01 = 1%); tables report means in percent per month and
  annualized Sharpe ratios; t-statistics use Newey-West errors with 12 lags.
- **Deviations from the paper**: [`docs/DEVIATIONS.md`](docs/DEVIATIONS.md). The main ones are yearly
  (not monthly) retraining of the forecasts, Chen-Zimmermann characteristics instead of the paper's
  62, and hedging with month-t SVD betas.

## Team

Seven students, one stage each; names and roles in [`docs/TEAM.md`](docs/TEAM.md). How we worked
together (branches, reviews, the shared data folder): [`CONTRIBUTING.md`](CONTRIBUTING.md) and
[`docs/GETTING_STARTED.md`](docs/GETTING_STARTED.md).
