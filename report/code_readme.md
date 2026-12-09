# Replication code — *Do Common Factors Really Explain the Cross-Section of Stock Returns?*

MGT 6078 group project. This archive accompanies our report and contains the complete code that
produced every table and figure in it.

Authors: Andrea Neenu Jose, Elisabetta Melacini, Eshrit Saroop Tiwary, Naveen Kumar Singh,
Snehal Sinha, Sri Rama Siddhartha Palavajjhala, Sriya Nelluri.

## What this code does

It replicates Lopez-Lira and Roussanov (2023) and extends it. Each month it estimates every stock's
exposure to 100 latent factors from a year of daily returns, forecasts next-month returns from firm
characteristics with machine learning, and builds a zero-cost portfolio that is tilted toward the
forecast and constrained to zero exposure on the 50 leading factors. The Arbitrage Pricing Theory
predicts such a portfolio earns approximately nothing; it earns an annualised Sharpe ratio of 1.86.

## What is in the archive

```
src/lrrep/            the pipeline, one module per stage
  config.py           reads config.yaml; no setting is hard-coded anywhere else
  contracts.py        the schema every intermediate file must satisfy
  io.py               load/save; save validates against the contract
  timing.py           the look-ahead test helper used by every predictive stage
  stats.py            Sharpe ratios, Newey-West t-statistics, subperiod splits
  pipeline.py         stage runner: `python -m lrrep.pipeline --all`
  data/               CRSP and external factor loaders
  betas/              SVD latent-factor betas (daily and weekly)
  forecast/           characteristics, OLS/LASSO/random-forest forecasts
  portfolios/         the pure-play solver, main portfolios, trading costs
  tests_ap/           Table 2, Fama-MacBeth, alphas, the cash-flow news test
  report/             code appendix, comparison table, report assembly
tests/                52 tests, including look-ahead tests on every predictive stage
scripts/              the WRDS download scripts used to pull CRSP
results/tables/       every table in the report, as committed CSV
results/figures/      every figure in the report, as committed PNG
config.yaml           all settings: sample windows, K, cost grid, event dates, seed
DEVIATIONS.md         all 17 documented departures from the paper, with their effects
CONTRACTS.md          the file format each pipeline stage reads and writes
```

## Running it

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

python -m lrrep.fake                                # synthetic data, no credentials needed
python -m pytest                                    # 52 tests
python -m lrrep.pipeline --all --fake               # exercises all 14 stages end to end
```

That runs the entire pipeline on synthetic data and needs no licensed data or WRDS account. It
verifies the code executes and the contracts hold; **the numbers it produces are meaningless and are
never reported.** Synthetic runs write to `results/fake/` so they cannot overwrite real output.

To reproduce the real results, set `LRREP_DATA_DIR` to a folder holding the Parquet files described
in `CONTRACTS.md` and run `python -m lrrep.pipeline --all`.

## What is deliberately not here

**No data.** CRSP and Compustat are licensed through WRDS and cannot be redistributed, so no data
file is included. `results/` holds the outputs computed from them, which is what the report cites.

## Notes on reading the code

- **Timing is enforced, not assumed.** A row dated month *t* may use only information available at
  the end of *t*. Every predictive stage has a test that rebuilds its month-*t* output from data
  truncated at *t* and requires the result to be identical (`lrrep.timing.assert_no_lookahead`).
- **Settings live in one place.** Sample windows, estimation windows, the number of factors hedged,
  the trading-cost grid, the event dates and the random seed are all in `config.yaml`.
- **Contracts are validated on write.** Each stage saves through `lrrep.io.save`, which refuses a
  frame that does not match the schema in `contracts.py`. That is what let seven people build
  against each other's output in parallel.
- **Divisions of labour.** Each module names its owner in its docstring. The pipeline stages and
  their owners are listed by `python -m lrrep.pipeline --list`.

Full development history, including every pull request and code review, is public at
<https://github.com/andreaneenu/lr-replication>.
