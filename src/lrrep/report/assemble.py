"""Assemble report/sections/*.md into report/report.md. Owner: Member 1.

    python -m lrrep.report.assemble

The section files stay owned by their members; this module does the editorial work that only
makes sense across all of them at once, and it does it on the way out rather than by editing
anyone's file:

* the four files that open "# 7." become one Section 7, and the four "# 8." files one Section 8;
* subsection numbers are made sequential and unique (07d used 7.4.1-7.4.4, which collided with
  07b's 7.4; section 8 had three different schemes, 8a.1, 8d.1 and unnumbered prose headings);
* "_Owner: Member N..._" lines and "- Member N" attributions in headings are dropped, since the
  submitted report is not addressed to the team;
* scaffolding left over from the template ("+ flow chart") is removed from titles.

Every rewrite below is explicit, so a heading that changes in a section file makes this module
fail loudly instead of silently producing a mis-numbered report.
"""
from __future__ import annotations

import re

from lrrep.config import REPO_ROOT

SECTIONS_DIR = REPO_ROOT / "report" / "sections"
OUT = REPO_ROOT / "report" / "report.md"

# (file, H1 to emit or None to drop the file's own H1, {exact old heading: new heading})
PLAN: list[tuple[str, str | None, dict[str, str]]] = [
    ("01-cover.md", "KEEP", {}),
    ("02-introduction.md", "# 2. Introductory comments", {
        "## The question": "## 2.1 The question",
        "## What we do": "## 2.2 What we do",
        "## What we find": "## 2.3 What we find",
        "## Caveats stated up front": "## 2.4 Caveats stated up front",
    }),
    ("03-objectives.md", "KEEP", {}),
    ("04-literature.md", "KEEP", {"## References": "## 4.1 References"}),
    ("05-data.md", "KEEP", {}),
    ("06-strategy.md", "# 6. Empirical strategy", {}),
    ("07a-results-factors.md", "# 7. Results", {}),
    ("07b-results-main.md", None, {}),
    ("07c-results-extension.md", None, {}),
    ("07d-comparison.md", None, {
        "## 7.4.1 Headline: Table 6": "## 7.11 Comparison with the paper: Table 6",
        "## 7.4.2 Factors explain variance but are not priced: Figure 1 and Table 2":
            "## 7.12 Comparison with the paper: Figure 1 and Table 2",
        "## 7.4.3 Alphas: Tables 10–11": "## 7.13 Comparison with the paper: Tables 10-11",
        "## 7.4.4 Relation to the literature": "## 7.14 Relation to the literature",
    }),
    ("08a-robustness-subsamples.md", "# 8. Robustness checks", {
        "## 8a.1 The hedged portfolio across regimes": "## 8.1 Subsamples: the hedged portfolio across regimes",
        "## 8a.2 The factor-exposure portfolios across regimes": "## 8.2 Subsamples: the factor-exposure portfolios",
        "## 8a.3 What the subsample evidence supports": "## 8.3 What the subsample evidence supports",
    }),
    ("08b-robustness-alternative-stories.md", "## 8.4 Alternative stories: alphas against standard factor models", {}),
    ("08c-robustness-cashflow-news.md", "## 8.5 Discount rate versus cash-flow news", {
        "## The question": "### 8.5.1 The question",
        "## Method": "### 8.5.2 Method",
        "## Announcement-day coverage": "### 8.5.3 Announcement-day coverage",
        "## Result": "### 8.5.4 Result",
        "## Extension: the post-publication period": "### 8.5.5 Extension: the post-publication period",
    }),
    ("08d-robustness-frequency.md", "## 8.6 Frequency of observation", {
        "## 8d.1 Betas from weekly returns": "### 8.6.1 Betas from weekly returns",
        "## 8d.2 Quarterly rebalancing": "### 8.6.2 Quarterly rebalancing",
    }),
    ("09-conclusion.md", "KEEP", {}),
    ("10-appendix.md", "KEEP", {}),
]

OWNER_LINE = re.compile(r"^_Owner:.*_\s*$")
ATTRIBUTION = re.compile(r"\s+[—-]\s+Members? [0-9](, [0-9])*\s*$")


def _clean_heading(line: str) -> str:
    """Drop '- Member 3' style attributions from a heading."""
    return ATTRIBUTION.sub("", line.rstrip())


def assemble() -> str:
    out: list[str] = []
    for name, h1, subs in PLAN:
        path = SECTIONS_DIR / name
        lines = path.read_text(encoding="utf-8").split("\n")
        if not lines or not lines[0].startswith("# "):
            raise AssertionError(f"{name}: expected an H1 on line 1")
        seen: set[str] = set()
        in_owner_block = False
        body: list[str] = []
        for i, raw in enumerate(lines):
            line = raw.rstrip()
            if i == 0:                                   # the file's own H1
                if h1 == "KEEP":
                    body.append(_clean_heading(line))
                elif h1 is not None:
                    body.append(h1)
                continue                                  # h1 None -> drop it
            if in_owner_block:
                in_owner_block = not line.rstrip().endswith("_")
                continue
            if line.startswith("_Owner:"):
                in_owner_block = not line.rstrip().endswith("_")
                continue
            if line.strip() == "_TODO Member 6._":
                raise AssertionError(f"{name}: an unwritten placeholder is still in the section")
            if line.startswith("#"):
                key = _clean_heading(line)
                if key in subs:
                    seen.add(key)
                    body.append(subs[key])
                    continue
                body.append(key)
                continue
            body.append(line)
        missing = set(subs) - seen
        if missing:
            raise AssertionError(f"{name}: headings not found, so the numbering plan is stale: {sorted(missing)}")
        text = "\n".join(body).strip("\n")
        out.append(text)
    return "\n\n".join(out) + "\n"


def main() -> None:
    OUT.write_text(assemble(), encoding="utf-8")
    words = len(OUT.read_text(encoding="utf-8").split())
    print(f"wrote {OUT}  ({words:,} words)")


if __name__ == "__main__":
    main()
