"""Generate publication-grade editorial figures for 《說服的結構》.

All plotted values are taken verbatim from the book's chapters (ch08, ch10,
ch13, ch15, ch16, ch20) and verified against _meta/running-examples.md.
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
REPO_ROOT = BOOK_DIR.parents[1]
sys.path.insert(0, str(REPO_ROOT / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402

FIG_DIR = BOOK_DIR / "book-src/figures"


def build_fig08_organ_donation_defaults():
    """ch08: Organ-donation default ranges (Johnson & Goldstein 2003) + 2022 PNAS debate."""
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(9.4, 4.4), dpi=220, gridspec_kw={"width_ratios": [1.35, 1.0]}
    )
    fig.patch.set_facecolor(PALETTE["bg"])

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])

    fig.suptitle(
        "預設值的力量與實證邊界：器官捐贈同意率 vs 推力元分析校正",
        x=0.035,
        y=0.96,
        ha="left",
        fontsize=13,
        fontweight=600,
        color=PALETTE["ink"],
    )

    # Panel A: Johnson & Goldstein (2003) ranges & named neighbor comparison (ch08)
    ax1.set_title(
        "A. 歐洲 11 國器官捐贈同意率（Johnson & Goldstein, 2003）",
        loc="left",
        fontsize=9.6,
        color=PALETTE["muted"],
        pad=10,
    )
    y_pos = np.array([1.0, 0.0])
    labels = [
        "預設同意（Opt-out）\n7 國：奧/比/法/匈/波/葡/瑞",
        "預設不同意（Opt-in）\n4 國：丹/荷/英/德",
    ]
    lows = [85.9, 4.25]
    highs = [99.98, 27.5]
    colors = [PALETTE["teal"], PALETTE["muted"]]

    for i in range(2):
        ax1.plot(
            [lows[i], highs[i]],
            [y_pos[i], y_pos[i]],
            color=colors[i],
            lw=10,
            solid_capstyle="butt",
            alpha=0.85,
            zorder=3,
        )
        ax1.scatter(
            [lows[i], highs[i]],
            [y_pos[i], y_pos[i]],
            color=colors[i],
            s=36,
            zorder=4,
        )

    # Range labels above bars
    ax1.text(
        92.94,
        1.20,
        "區間 85.9%–99.98%",
        ha="center",
        va="bottom",
        fontsize=8.6,
        color=PALETTE["teal"],
        fontweight=600,
    )
    ax1.text(
        15.88,
        0.20,
        "區間 4.25%–27.5%",
        ha="center",
        va="bottom",
        fontsize=8.6,
        color=PALETTE["ink"],
        fontweight=600,
    )

    # Named neighbor contrast explicitly cited in ch08
    ax1.scatter([99.98], [1.0], color=PALETTE["ink"], s=58, zorder=5)
    ax1.annotate(
        "奧地利\n99.98%",
        xy=(99.98, 1.0),
        xytext=(90.0, 0.62),
        ha="center",
        va="top",
        fontsize=8.3,
        color=PALETTE["ink"],
        arrowprops={"arrowstyle": "->", "color": PALETTE["muted"], "lw": 0.9},
    )
    ax1.scatter([12.0], [0.0], color=PALETTE["accent"], s=58, zorder=5)
    ax1.annotate(
        "德國\n12%",
        xy=(12.0, 0.0),
        xytext=(12.0, -0.36),
        ha="center",
        va="top",
        fontsize=8.3,
        color=PALETTE["accent"],
        fontweight=600,
        arrowprops={"arrowstyle": "->", "color": PALETTE["accent"], "lw": 0.9},
    )

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(labels, fontsize=8.8, color=PALETTE["ink"])
    ax1.set_xlim(-2, 108)
    ax1.set_ylim(-0.68, 1.55)
    ax1.set_xlabel("有效同意率（%）", fontsize=9, color=PALETTE["muted"])
    ax1.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    # Panel B: 2022 PNAS nudge meta-analysis correction (ch08)
    ax2.set_title(
        "B. 一般性推力元分析校正（2022 PNAS）",
        loc="left",
        fontsize=9.6,
        color=PALETTE["muted"],
        pad=10,
    )
    names = ["Mertens et al.\n原始元分析", "Maier et al.\nRoBMA 校正偏誤"]
    vals = [0.43, 0.04]
    bcolors = [PALETTE["blue"], PALETTE["red"]]
    x = np.arange(len(names))

    bars = ax2.bar(x, vals, width=0.52, color=bcolors, zorder=3)
    for bar, val in zip(bars, vals):
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.018,
            f"d = {val:.2f}",
            ha="center",
            va="bottom",
            fontsize=9.2,
            fontweight=600,
            color=PALETTE["ink"],
        )

    ax2.annotate(
        "校正發表偏誤後\n效應趨近於零",
        xy=(1.0, 0.085),
        xytext=(0.72, 0.27),
        ha="center",
        fontsize=8.1,
        color=PALETTE["red"],
        arrowprops={"arrowstyle": "->", "color": PALETTE["red"], "lw": 1.0},
    )
    ax2.axhline(0, color=PALETTE["muted"], lw=0.9, zorder=2)
    ax2.set_xticks(x)
    ax2.set_xticklabels(names, fontsize=8.6, color=PALETTE["ink"])
    ax2.set_ylim(0, 0.56)
    ax2.set_ylabel("平均效應量（Cohen's d）", fontsize=9, color=PALETTE["muted"])
    ax2.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)

    out = save_figure(
        fig,
        FIG_DIR / "fig08-organ-donation-defaults.png",
        dpi=220,
        strict_glyphs=True,
        tight_rect=(0.01, 0.02, 0.99, 0.89),
    )
    return out


def build_fig20_persuasion_effect_sizes():
    """ch20: Dot/lollipop comparison of meta-analytic persuasion effect sizes from the book."""
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.2, 5.1), dpi=220, gridspec_kw={"width_ratios": [1.05, 1.0]}
    )
    fig.patch.set_facecolor(PALETTE["bg"])

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])

    fig.suptitle(
        "說服機制元分析效應量總覽：區分標準化差異（d / g）與相關係數（r）",
        x=0.03,
        y=0.96,
        ha="left",
        fontsize=13,
        fontweight=600,
        color=PALETTE["ink"],
    )

    # Panel A: Cohen's d / Hedges' g
    ax1.set_title(
        "A. 標準化均數差（Cohen's d / Hedges' g）",
        loc="left",
        fontsize=9.6,
        color=PALETTE["muted"],
        pad=10,
    )
    d_items = [
        ("推力：校正發表偏誤後\n(Maier et al., 2022)", 0.04, PALETTE["red"], "0.04"),
        ("動機式晤談 vs 積極療法\n(Lundahl et al., 2010)", 0.09, PALETTE["muted"], "0.09 (g)"),
        ("動機式晤談 vs 弱控制組\n(Lundahl et al., 2010)", 0.28, PALETTE["teal"], "0.28 (g)"),
        ("登門檻效應 FITD（換算）\n(Dillard et al., 1984)", 0.35, PALETTE["purple"], "≈0.35"),
        ("推力：原始元分析估計\n(Mertens et al., 2022)", 0.43, PALETTE["blue"], "0.43"),
        ("接種理論（兩週後衰減）\n(Banas & Rains, 2010)", 0.43, PALETTE["teal"], "0.43"),
        ("執行意圖 If-Then 計畫\n(Gollwitzer & Sheeran, 2006)", 0.65, PALETTE["accent"], "0.65"),
    ]
    y1 = np.arange(len(d_items))
    for i, (label, val, color, txt) in enumerate(d_items):
        ax1.plot([0, val], [i, i], color=color, lw=2.3, zorder=3)
        ax1.scatter([val], [i], color=color, s=56, zorder=4)
        x_txt = 0.50 if i == 5 else val + 0.02
        label_txt = "0.43 (95% CI: 0.39–0.48)" if i == 5 else txt
        ax1.text(x_txt, i, label_txt, va="center", ha="left", fontsize=8.4, color=color, fontweight=600)

    # 95% CI for Banas & Rains (2010) [0.39, 0.48] explicitly cited in ch10
    ax1.plot([0.39, 0.48], [5, 5], color=PALETTE["ink"], lw=1.2, zorder=5)
    ax1.plot([0.39, 0.39], [4.9, 5.1], color=PALETTE["ink"], lw=1.2, zorder=5)
    ax1.plot([0.48, 0.48], [4.9, 5.1], color=PALETTE["ink"], lw=1.2, zorder=5)

    ax1.axvline(0, color=PALETTE["muted"], lw=1.0, zorder=2)
    ax1.set_yticks(y1)
    ax1.set_yticklabels([x[0] for x in d_items], fontsize=8.0, color=PALETTE["ink"])
    ax1.set_xlim(-0.04, 0.88)
    ax1.set_xlabel("效應量（d / g）", fontsize=9, color=PALETTE["muted"])
    ax1.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    # Panel B: Correlation r
    ax2.set_title(
        "B. 相關係數（r，雙面論證與敘事說服）",
        loc="left",
        fontsize=9.6,
        color=PALETTE["muted"],
        pad=10,
    )
    r_items = [
        ("非反駁型雙面 vs 單面\n(O'Keefe 1999; Allen 1991)", -0.06, PALETTE["red"], "−0.06"),
        ("反駁型雙面 vs 單面\n(O'Keefe 1999; Allen 1991)", 0.08, PALETTE["teal"], "+0.08"),
        ("登門檻效應 FITD（原值）\n(Dillard et al., 1984)", 0.17, PALETTE["purple"], "0.17"),
        ("敘事說服 → 信念 (k=37)\n(Braddock & Dillard, 2016)", 0.17, PALETTE["blue"], "0.17"),
        ("敘事說服 → 意圖 (k=28)\n(Braddock & Dillard, 2016)", 0.17, PALETTE["blue"], "0.17"),
        ("敘事說服 → 態度 (k=40)\n(Braddock & Dillard, 2016)", 0.19, PALETTE["blue"], "0.19"),
        ("敘事說服 → 行為 (k=5)\n(Braddock & Dillard, 2016)", 0.23, PALETTE["accent"], "0.23"),
    ]
    y2 = np.arange(len(r_items))
    for i, (label, val, color, txt) in enumerate(r_items):
        ax2.plot([0, val], [i, i], color=color, lw=2.3, zorder=3)
        ax2.scatter([val], [i], color=color, s=56, zorder=4)
        if val >= 0:
            ax2.text(
                val + 0.012,
                i,
                txt,
                va="center",
                ha="left",
                fontsize=8.4,
                color=color,
                fontweight=600,
            )
        else:
            ax2.text(
                val - 0.012,
                i,
                txt,
                va="center",
                ha="right",
                fontsize=8.4,
                color=color,
                fontweight=600,
            )

    ax2.axvline(0, color=PALETTE["muted"], lw=1.0, zorder=2)
    ax2.set_yticks(y2)
    ax2.set_yticklabels([x[0] for x in r_items], fontsize=8.0, color=PALETTE["ink"])
    ax2.set_xlim(-0.15, 0.31)
    ax2.set_xlabel("相關係數（r）", fontsize=9, color=PALETTE["muted"])
    ax2.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    out = save_figure(
        fig,
        FIG_DIR / "fig20-persuasion-effect-sizes.png",
        dpi=220,
        strict_glyphs=True,
        tight_rect=(0.01, 0.02, 0.99, 0.89),
    )
    return out


def main():
    font = apply_editorial_style()
    print(f"font={font}")
    p1 = build_fig08_organ_donation_defaults()
    p2 = build_fig20_persuasion_effect_sizes()
    print(f"saved={p1}")
    print(f"saved={p2}")


if __name__ == "__main__":
    main()
