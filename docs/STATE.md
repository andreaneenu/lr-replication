# Where the project stands

**Updated 2026-11-29 by Member 1 (Andrea). Read this before you start work.** It is more current
than the day-by-day checklists in [members/](members/), whose boxes nobody has been ticking, and
more current than some `docs/status/member-N.md` files. If this file and your brief disagree about
what is left to do, this file wins; tell Member 1 so it gets fixed.

## Deadlines

- **12-minute presentation: 12/1 or 12/3.** The professor wants real results.
- **Report: 12/15, noon.**

## One-line status

The replication and all three extension parts have real numbers, and every pull request is merged.
What is left is one stage run, the slide deck, and writing.

## Headline numbers (real data, 1974-2021 unless stated)

| | ours | paper |
| --- | --- | --- |
| Market Sharpe | 0.52 | 0.52 |
| Long-short, unhedged | 0.69 | 0.84 |
| **Beta-neutral (hedged)** | **1.86** | **2.31** |

- **Post-publication (2020-06 on, 55 months):** market 0.86, unhedged -0.02, hedged 0.58.
- **Break-even trading cost:** 52 bp unhedged, 37 bp hedged. Turnover ~0.93 / ~1.05 a month.
- **Cash-flow news:** 9.3% of the hedged return arrives on the 3.3% of days that are earnings
  announcement days, 2.8x an even spread. That 2.8x is a lower bound (DEVIATIONS row 13).
- **Table 2:** no factor premium anywhere in the first ten factors. The APT prediction fails.
- The gap to the paper is almost all after 2000 (hedged 3.47 in 1974-99, 0.41 in 2000-21).
  DEVIATIONS row 15 records it. With OLS forecasts the hedged Sharpe is 2.65.

## What is missing

| File | Owner | Note |
| --- | --- | --- |
| `table10.csv`, `table10_post.csv`, `comparison.csv`, `table10_alphas.png` | 7 Sriya | **The last missing results.** Every input is in the shared folder. |
| `feature_importance.csv` | 5 Siddhartha | Optional extension part 4. **We are dropping it** — no runway. |
| Report sections 05, 07b, 07c, 08a, 08d | 2, 6, 3 | Still 3-line stubs on main. |
| Slide content | everyone | Every slide in `slides/deck.md` is a TODO. |

## Who owes what next

| # | Name | Next |
| --- | --- | --- |
| 1 | Andrea Neenu Jose | Full real run; report sections 2 and 3; assembly |
| 2 | Elisabetta Melacini | **Commit report section 05** (written but only on her machine); mark DEVIATIONS row 7 done |
| 3 | Eshrit Saroop Tiwary | Betas paragraph for section 06; weekly half of 08d (with Member 6); Figure 1 slide |
| 4 | Naveen Kumar Singh | **Done.** Slides only (Table 2; cash-flow news) |
| 5 | Sri Rama Siddhartha Palavajjhala | Diagnose `mu_lasso` (below); look-ahead test on `chars_clean`; slide 3 text |
| 6 | Snehal Sinha | **Re-add `docs/status/member-6.md`, it is empty**; report sections 07b, 07c, 08a, 08d |
| 7 | Sriya Nelluri | **You are NOT blocked** — see below. Run `alphas` + `comparison`; lead the deck |

## Member 7: you are unblocked

`docs/status/member-7.md` still says you are waiting on `portfolios` from Member 6. That was true on
11-23 and is not true now. Real `portfolios`, `portfolio_weights`, `table6.csv` and `eigen` are all
on `main` and in the shared folder. Set `LRREP_DATA_DIR`, then:

```bash
python -m lrrep.pipeline --stage alphas --stage comparison
```

## Decisions in force

1. **Sample ends 2024-12.** `config.yaml` says so and every delivered file ends there
   (`portfolio_weights` at 2024-11, which is correct: it is the last formation month with a t+1
   return). Member 2 proposed extending to 2025-12; that needs a new WRDS pull plus full reruns by
   Members 3, 4, 5, 6 and 7, so it is not happening before the presentation. Final call: Member 1.
2. **`mu_rf` is the main forecast.** `mu_lasso` is identical across every stock in 276 of 660
   months (all of 1970, 1977, 1985 and 2004-2024 except 2005), so `ls_lasso` and `bn_lasso_*` are
   meaningless after 2004. **Do not put LASSO rows on a slide or in the report** without that
   caveat. Main results are unaffected.
3. **Fake runs cannot touch real results.** A `--fake` pipeline run and the whole test suite now
   write tables and figures to `results/fake/` (gitignored). `results/` only ever holds real-data
   output. Pull `main` before you run anything.
4. **`LRREP_DATA_DIR` is not set for you automatically.** Point it at your synced copy of the
   shared folder or every stage will read fake data. See [../data/README.md](../data/README.md).
5. **DEVIATIONS numbering:** rows run 1-16, the next free number is **17**. Members 4 and 5 had both
   claimed 10 and 11; that is fixed. Do not renumber anyone else's row.
6. **Run `make fake` before `make test`.** A `--fake` pipeline run overwrites the generated inputs
   in `data/fake/` with its own stage outputs, which makes one of Member 6's tests fail until you
   regenerate. This is expected, not a bug.

## Known limitations we will report honestly

- Earnings announcements link to CRSP by CUSIP, not CCM (no WRDS access): 53% link, so the
  cash-flow news concentration is a lower bound. DEVIATIONS rows 9 and 13.
- The post-publication window is 55 months. Suggestive, not a definitive test. Say so on the slide.
- Our factor 1 explains 22% of variance against the paper's ~8%; Member 3 traced it to the size
  filter, so the paper's Figure 1 looks like a broader universe than its caption says. This is a
  good "surprise" for the report, not an error.
- All deviations from the paper: [DEVIATIONS.md](DEVIATIONS.md).
