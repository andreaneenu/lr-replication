# Where the project stands

**Updated 2026-11-29 by Member 1 (Andrea). Read this before you start work.** It is more current
than the day-by-day checklists in [members/](members/), whose boxes nobody has been ticking, and
more current than some `docs/status/member-N.md` files. If this file and your brief disagree about
what is left to do, this file wins; tell Member 1 so it gets fixed.

## Deadlines

- **12-minute presentation: 12/1 or 12/3.** The professor wants real results.
- **Report: 12/15, noon.**

## How much is done

**About 85% overall.** The analysis is finished and the write-up is most of the way there.

| | done | left |
| --- | --- | --- |
| Pull requests merged | 20 of 21 | only #18 open |
| Pipeline stages implemented | 13 of 14 | 1, and it is the optional one |
| Result tables and figures from real data | **21 of 21** | **none. The analysis is complete.** |
| Report sections drafted | **11 of 16** | 5: three are Member 6's, two are Member 1's |
| Slides | see below | the live deck is outside the repo |

Analysis and code: **done**. Every table and figure in `docs/CONTRACTS.md` now exists from a
real-data run. Write-up: ~70%. Nothing is blocked on anyone, and
nothing needs rerunning.

The five report sections still outstanding are **07b, 07c and 08a (Member 6)** and **09 and 10
(Member 1)**. Member 6's three are the main results and the extension results, so they are now the
critical path for the report.

**The slide deck is moving out of this repo.** Member 7's open PR #20 records that the live deck is
a Claude Slides artifact she owns, reachable only by a link in the team chat, and marks
`slides/deck.md` as "the original plan". Once that merges, nobody can check from the repo whether the
slides carry the right numbers, so ask Member 7 for the link.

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

## One finding to get the right way round

**The decay is real, but it is not a publication effect, and the slide must not say it is.**

| period | hedged Sharpe | N months |
| --- | --- | --- |
| 1974-1999 | 3.47 | 312 |
| 2000-2021 | **0.41** | 264 |
| after publication (2020-06 on) | **0.58** | 55 |

The post-publication Sharpe is *higher* than what the strategy earned in the twenty years before the
paper existed. So "publication killed the anomaly" is not supportable, and presenting 1.86 falling to
0.58 as a publication effect invites the question "compared to what?", whose answer undercuts the
claim. The decay happened around 2000, two decades early.

The honest version is a better result: the anomaly had already decayed long before the paper, and
publication is not visibly associated with any further decline. This matters for report section 07c
(Member 6), section 08a (Member 6) and the extension slide (Member 7).

## The paper's own numbers are now verified

Every value we attribute to Lopez-Lira and Roussanov has been checked against the PDF itself
(SSRN 3628120), not against anyone's notes. All of them are correct as transcribed:

| Paper table | Page | Checked |
| --- | --- | --- |
| Table 2 | 48 | Means, t-statistics, standard deviations and Sharpe ratios for factors 1-5. Confirms factor 1's Sharpe is **0.05**, not 0.08 |
| Table 6 | 52 | All three portfolios in all three panels, 27 values |
| Table 10 | 56 | CAPM and FF5+momentum alphas, t-statistics, loadings and adjusted R-squared |
| Table 11 | 57 | q5 and Stambaugh-Yuan alphas and t-statistics, and the 516-month SY sample |

This closes the risk that sat behind the two transcription errors we found earlier. Nothing further
needs re-checking against the paper.

## What is missing

| File | Owner | Note |
| --- | --- | --- |
| `table10.csv`, `table10_post.csv`, `comparison.csv`, `table10_alphas.png` | 7 Sriya | **The last missing results.** Every input is in the shared folder. |
| `feature_importance.csv` | 5 Siddhartha | Optional extension part 4. **We are dropping it** — no runway. |
| Report sections 05, 07b, 07c, 08a, 08d | 2, 6, 3 | Still 3-line stubs on main. |
| Slide content | everyone | Every slide in `slides/deck.md` is a TODO. |

## What each of us owes next

Numbers in brackets are member numbers. If your own status file disagrees with this, this file is
newer.

### Member 7, Sriya Nelluri

**Delivered and merged (PR #20).** `table10.csv`, `table10_post.csv`, `comparison.csv` and
`table10_alphas.png`, plus report sections 07d and 08b and DEVIATIONS row 17. No standard factor
model explains the hedged return: alphas of 0.71 to 0.83% a month under CAPM, FF3, FF5+UMD, q5 and
Stambaugh-Yuan, adjusted R-squared never above 0.09. The comparison table is 65 of 65 filled. These
were the last missing results in the project.

Member 1 has since corrected two things in section 07d: the paper's factor-1 Sharpe is 0.05, not
0.08 (0.08 is its mean), and 7.4.4 measured the post-publication fall against the whole 1974-2020
average rather than the regime that preceded it. See the framing section above.

**Left: the deck**, which you lead. Also worth using GitHub's "Reviewers" rather than "Assignees"
when you want someone to review: an assignee generates no review request and no recorded approval.

### Member 6, Snehal Sinha

1. `docs/status/member-6.md` is an **empty file**. The 11-24 entry was deleted in the PR #11 merge
   and nothing replaced it. Please re-add it: files delivered with rows and date range, the Sharpe
   gap note, and the LASSO finding. Your DEVIATIONS row survived and is now row 15.
2. Four report sections are still 3-line stubs and they are the main ones: **07b** (main results),
   **07c** (extension results), **08a** (subsamples) and **08d** (frequency, with Member 3). Your
   post-publication and trading-cost numbers are the strongest part of our extension.
3. Your slides: Table 6 and Figure 7 are the headline of the whole talk.

### Member 5, Sri Rama Siddhartha Palavajjhala

1. **`mu_lasso` is degenerate.** Member 6 found it is identical across every stock in 276 of 660
   months: all of 1970, 1977 and 1985, and 2004-2024 except 2005. So `ls_lasso` and `bn_lasso_*`
   mean nothing after 2004. Our headline uses `mu_rf`, so the main results are unaffected, but we
   cannot show LASSO rows without a caveat. Worth checking whether the CV is picking an alpha that
   zeroes every coefficient.
2. **No look-ahead test on `chars_clean`.** It is a predictive file, and
   `test_forecasts_ignore_the_future` truncates `crsp_monthly` only, so future *characteristics*
   would not be caught. One test on the chars builder closes Member 1's timing review.
3. Skip `importance.py` and `feature_importance.csv`. It is optional extension part 4 and we do not
   have the runway.
4. Slide 3 text (the pipeline flow chart is yours).

### Member 2, Elisabetta Melacini

**Section 05 is delivered** (PR #19, merged), and DEVIATIONS row 7 is now `done`. Member 1 applied
four small review fixes to it on your behalf while you were busy; your text and numbers are
untouched. Only your slides are left: data and sample.

### Member 3, Eshrit Saroop Tiwary

Sections 6.1, 7.1 and 8d.1 are **delivered** (PR #17, merged). Only your Figure 1 slide is left. Worth putting your finding on it: our factor 1 explains 22% of variance
against the paper's ~8%, and you traced it to the size filter, so the paper's Figure 1 looks like a
broader universe than its caption says. That is exactly the kind of "surprise" the guideline asks us
to report.

### Member 4, Naveen Kumar Singh

**Done.** Everything is merged and your results are final. Only your 1-2 slides are left: Table 2
(factors are not priced) and the cash-flow news result (2.8x concentration). When you next open your
status file, the DEVIATIONS numbers in it are stale; yours are now 12, 13 and 14.

### Member 1, Andrea Neenu Jose

Full real run; report sections 2 and 3; cover page; conclusion; code appendix; assembly to ~15 pages
by 12/12.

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
