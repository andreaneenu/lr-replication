"""Pipeline flow chart for the slides and report (results/figures/pipeline_flow.png).

Owner: Member 5. Reads nothing; draws the method with the ML forecasting step expanded.
Run: python -m lrrep.forecast.flowchart
"""
from __future__ import annotations

import logging

import matplotlib

matplotlib.use("Agg")
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

INK, MUTED, LINE = "#1f2328", "#57606a", "#d0d7de"
FILL, ACCENT, ACCENT_FILL = "#f6f8fa", "#0b5cad", "#e8f1fb"


def _box(ax, x, y, w, h, title, body, who, accent=False):
    """Draw one rounded box with a bold title, a body text and the owner's name at the bottom."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.018",
                                fc=ACCENT_FILL if accent else FILL, ec=ACCENT if accent else LINE,
                                lw=2.0 if accent else 1.2))
    ax.text(x + w / 2, y + h - 0.035, title, ha="center", va="top", fontsize=13.5, weight="bold",
            color=ACCENT if accent else INK)
    ax.text(x + w / 2, y + h - 0.095, body, ha="center", va="top", fontsize=10.5, color=INK, linespacing=1.4)
    ax.text(x + w / 2, y + 0.022, who, ha="center", va="bottom", fontsize=9, color=MUTED, style="italic")


def _arrow(ax, x0, y0, x1, y1, color=MUTED, style="-|>", lw=1.6, ls="-"):
    """Draw an arrow from (x0, y0) to (x1, y1) in axes coordinates."""
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=14,
                                 color=color, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0))


def draw(path) -> None:
    """Draw the one-slide method diagram (results/figures/pipeline_flow.png) to `path`."""
    plt.rcParams["font.family"] = ["Inter", "Helvetica", "Arial", "DejaVu Sans"]
    fig = plt.figure(figsize=(13.33, 7.5), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.04, 0.95, "Method in one picture", fontsize=22, weight="bold", color=INK, va="top")
    ax.text(0.04, 0.895, "Each month t: forecast every stock's next-month return, buy the best, sell the worst, "
            "then hedge away every common factor", fontsize=12, color=MUTED, va="top")

    # top row: the pipeline
    y, h, w, gap = 0.47, 0.30, 0.168, 0.018
    xs = [0.04 + i * (w + gap) for i in range(5)]
    boxes = [
        ("Data", "CRSP 1965–2024,\nabove NYSE 20th\nsize pct · Chen-\nZimmermann traits",
         "Member 2 · Member 5"),
        ("Factor betas", "SVD of past daily\nreturns → each stock's\nloadings on K = 100\ncommon factors",
         "Member 3"),
        ("ML return forecast", "55–115 characteristics\n→ OLS · LASSO · RF\n→ next-month return\nforecast $\\hat{\\mu}_{i,t}$",
         "Member 5"),
        ("Long-short", "Buy high-$\\hat{\\mu}$ stocks,\nsell low-$\\hat{\\mu}$ stocks\n(zero cost)",
         "Member 6"),
        ("Beta-neutral", "Hedge out K = 50\nfactors. APT says\nthis earns ≈ 0.\nDoes it?",
         "Member 6"),
    ]
    for i, (t, b, who) in enumerate(boxes):
        _box(ax, xs[i], y, w, h, t, b, who, accent=(i == 2))
        if i:
            _arrow(ax, xs[i - 1] + w + 0.002, y + h / 2, xs[i] - 0.002, y + h / 2)
    # betas also feed the hedge
    cy = y + h + 0.035
    bx, hx = xs[1] + w / 2, xs[4] + w / 2
    ax.plot([bx, bx, hx], [y + h + 0.006, cy, cy], color=MUTED, lw=1.2, ls=(0, (4, 3)))
    _arrow(ax, hx, cy, hx, y + h + 0.008, lw=1.2)
    ax.text((bx + hx) / 2, cy + 0.01, "betas also used for hedging", ha="center", va="bottom", fontsize=9.5,
            color=MUTED)
    ax.text(0.04, y - 0.03, "Tests (Members 4, 7): factor premia (Fama-MacBeth) · alphas vs CAPM, FF5+UMD, q5, "
            "Stambaugh-Yuan · trading costs · after publication (2020+)", fontsize=10.5, color=MUTED, va="top")

    # bottom: the ML step expanded
    by, bh = 0.05, 0.31
    ax.add_patch(FancyBboxPatch((0.04, by), 0.92, bh, boxstyle="round,pad=0.008,rounding_size=0.018",
                                fc="white", ec=ACCENT, lw=1.4))
    ax.plot([xs[2] + w / 2, xs[2] + w / 2], [y - 0.07, by + bh + 0.008], color=ACCENT, lw=1.4, ls=(0, (2, 2)))
    ax.text(0.065, by + bh - 0.03, "Inside the ML step: rolling, out-of-sample", fontsize=13.5, weight="bold",
            color=ACCENT, va="top")
    steps = [
        ("1  Rank", "each trait within\nits month to\n[−1, +1]"),
        ("2  Train", "traits at s →\nreturn at s+1,\npast 60 months"),
        ("3  Predict", "the next 12\nmonths with\nthat model"),
        ("4  Slide", "move a year on\nand refit; never\nuses future data"),
    ]
    for j, (t, b) in enumerate(steps):
        sx = 0.065 + j * 0.125
        ax.text(sx, by + bh - 0.09, t, fontsize=11.5, weight="bold", color=INK, va="top")
        ax.text(sx, by + bh - 0.135, b, fontsize=9.6, color=INK, va="top", linespacing=1.4)

    # timeline schematic
    tx0, tx1, ty = 0.59, 0.935, by + 0.205
    yr = (tx1 - tx0) / 7.5
    for k, lab in enumerate(["train: 60 months", "train: 60 months"]):
        yy = ty - k * 0.075
        x0 = tx0 + k * yr
        ax.add_patch(FancyBboxPatch((x0, yy), 5 * yr, 0.045, boxstyle="round,pad=0,rounding_size=0.006",
                                    fc=FILL, ec=LINE, lw=1))
        ax.text(x0 + 2.5 * yr, yy + 0.0225, lab, ha="center", va="center", fontsize=9.5, color=INK)
        ax.add_patch(FancyBboxPatch((x0 + 5 * yr, yy), yr, 0.045, boxstyle="round,pad=0,rounding_size=0.006",
                                    fc=ACCENT, ec=ACCENT, lw=1))
        ax.text(x0 + 5.5 * yr, yy + 0.0225, "predict", ha="center", va="center", fontsize=8.5, color="white",
                weight="bold")
    ax.text(tx0 + 1 * yr, ty - 0.11, "… repeated every year, 1970 → 2024", va="center", fontsize=9.5, color=MUTED)
    _arrow(ax, tx0, ty - 0.145, tx1, ty - 0.145, color=MUTED, lw=1.1)
    ax.text(tx1, ty - 0.16, "time", ha="right", va="top", fontsize=9, color=MUTED)
    ax.text(0.065, by + 0.022, "Output: mu_hat, one forecast per stock per month (OLS, LASSO, RF) · "
            "random-forest top-minus-bottom decile spread 1.29%/month (t = 5.4), 1974–2024",
            fontsize=9.6, color=MUTED, va="bottom")

    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)


def run(fake: bool = False) -> None:
    """Write the method diagram. Uses no data, so fake and real runs give the same figure."""
    from lrrep.io import figure_path

    p = figure_path("pipeline_flow")
    p.parent.mkdir(parents=True, exist_ok=True)
    draw(p)
    print(f"wrote {p}")


if __name__ == "__main__":
    run()
