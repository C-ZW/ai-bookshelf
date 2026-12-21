"""Build publication-grade editorial figures for 《如何不騙自己》 (scimethod).

Outputs PNG files to book-src/figures/ using tools/md-reader/plot_style.py.
"""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = Path(__file__).resolve().parent / "book-src/figures"


def build_semmelweis_mortality():
    """Fig 01: Vienna General Hospital First vs Second Clinic mortality (1841-1848)."""
    years = np.array([1841, 1842, 1843, 1844, 1845, 1846, 1847, 1848])
    first_births = np.array([3036, 3287, 3060, 3157, 3492, 4010, 3490, 3556])
    first_deaths = np.array([237, 518, 274, 260, 241, 459, 176, 45])
    second_births = np.array([2442, 2659, 2739, 2956, 3241, 3754, 3306, 3219])
    second_deaths = np.array([86, 202, 169, 68, 66, 105, 32, 43])

    first_pct = first_deaths / first_births * 100
    second_pct = second_deaths / second_births * 100

    fig, ax = new_figure(
        "維也納總醫院第一 vs 第二產科病房死亡率（1841–1848）",
        "全年平均值（實線）vs 1847 年 4 月單月峰值（菱形）；1847 年 5 月中頒布氯化石灰洗手令",
        figsize=(8.8, 4.9),
    )

    ax.plot(
        years,
        first_pct,
        color=PALETTE["red"],
        lw=2.5,
        marker="o",
        markersize=6.5,
        zorder=4,
        label="第一病房（醫師／醫學生，全年平均）",
    )
    ax.plot(
        years,
        second_pct,
        color=PALETTE["blue"],
        lw=2.2,
        marker="s",
        markersize=5.8,
        zorder=4,
        label="第二病房（助產士，全年平均）",
    )

    # Intervention vertical line: mid-May 1847
    x_wash = 1847 + (4.5 / 12)
    ax.axvline(x_wash, color=PALETTE["teal"], linestyle="--", lw=1.8, zorder=3)
    ax.text(
        x_wash + 0.06,
        19.1,
        "1847-05\n洗手令頒布",
        color=PALETTE["teal"],
        fontsize=9,
        fontweight=600,
        va="top",
        ha="left",
    )

    # April 1847 single-month peak (NOT full year!)
    x_apr = 1847 + (3 / 12)
    ax.scatter(
        [x_apr],
        [18.27],
        color=PALETTE["accent"],
        marker="D",
        s=68,
        edgecolor="#ffffff",
        linewidth=1.0,
        zorder=5,
        label="1847-04 單月峰值（18.27%，非全年）",
    )
    ax.annotate(
        "1847-04 單月峰值\n18.27%（非全年）",
        xy=(x_apr, 18.27),
        xytext=(1845.15, 18.35),
        fontsize=8.6,
        fontweight=600,
        color=PALETTE["accent"],
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.2, shrinkA=4, shrinkB=6),
    )

    # Highlight 1846 (11.4%) and 1848 (1.27% vs 1.33%) and 1847 split year (5.0%)
    ax.annotate(
        "1846 全年\n11.4%",
        xy=(1846, first_pct[5]),
        xytext=(1845.65, 13.6),
        fontsize=8.5,
        color=PALETTE["red"],
        fontweight=600,
        ha="center",
        arrowprops=dict(arrowstyle="-", color=PALETTE["red"], lw=0.9, alpha=0.6),
    )
    ax.annotate(
        "1847 分裂年\n5.0%",
        xy=(1847, first_pct[6]),
        xytext=(1846.32, 4.4),
        fontsize=8.3,
        color=PALETTE["muted"],
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color=PALETTE["muted"], lw=0.9, alpha=0.7),
    )
    ax.annotate(
        "1848 全年拉平\n第一 1.27% vs 第二 1.33%",
        xy=(1848, first_pct[7] + 0.35),
        xytext=(1847.92, 8.0),
        fontsize=8.3,
        color=PALETTE["ink"],
        fontweight=600,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=PALETTE["ink"], lw=1.0, shrinkB=4),
    )

    ax.set_xticks(years)
    ax.set_xticklabels([str(y) for y in years], fontsize=9.5)
    ax.set_xlim(1840.6, 1848.55)
    ax.set_ylim(0, 20.8)
    ax.set_ylabel("產褥熱死亡率（%）", fontsize=10, color=PALETTE["muted"])
    ax.legend(
        loc="upper left",
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=8.5,
    )

    return save_figure(fig, OUT_DIR / "fig01-semmelweis-mortality.png", tight_rect=(0, 0.02, 1, 0.90))


def build_multiple_testing():
    """Fig 09: Multiple testing false-positive rate 1 - 0.95^k for k=1..20."""
    k = np.arange(1, 21)
    fpr = (1 - 0.95**k) * 100

    fig, ax = new_figure(
        "多重比較：至少出現一次偽陽性的機率",
        "單次檢定 α = 0.05（獨立、虛無假設全真），隨同時檢驗指標數 k 累積上升：P = 1 − 0.95^k",
        figsize=(8.6, 4.6),
    )

    ax.fill_between(k, 0, fpr, color=PALETTE["red"], alpha=0.08, zorder=1)
    ax.plot(k, fpr, color=PALETTE["red"], lw=2.5, marker="o", markersize=5.2, zorder=3)

    # 50% reference line
    ax.axhline(50, color=PALETTE["muted"], linestyle="--", lw=1.1, zorder=2)
    ax.text(1.2, 51.8, "50% 過半警戒線（k = 14 時達 51.2%）", fontsize=8.5, color=PALETTE["muted"])

    # Key annotated points: k=1, k=5, k=20
    highlights = [
        (1, (2.6, 29.0), "k = 1\n5.0%（單次名目值）", PALETTE["blue"]),
        (5, (6.4, 13.5), "k = 5\n22.6%", PALETTE["accent"]),
        (20, (17.2, 68.5), "k = 20\n64.2%", PALETTE["red"]),
    ]
    for ki, text_xy, label, col in highlights:
        val = (1 - 0.95**ki) * 100
        ax.scatter([ki], [val], color=col, s=66, zorder=5, edgecolor="#ffffff", linewidth=1.0)
        ax.annotate(
            label,
            xy=(ki, val),
            xytext=text_xy,
            fontsize=8.9,
            fontweight=600,
            color=col,
            ha="center",
            va="center",
            bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg"], edgecolor=col, lw=0.9, alpha=0.95),
            arrowprops=dict(arrowstyle="->", color=col, lw=1.2, shrinkB=5),
        )

    ax.set_xticks([1, 2, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20])
    ax.set_xlim(0.4, 20.8)
    ax.set_ylim(0, 78)
    ax.set_xlabel("同時檢驗的獨立無效指標數 k", fontsize=10, color=PALETTE["muted"])
    ax.set_ylabel("至少出現一次偽陽性的機率（%）", fontsize=10, color=PALETTE["muted"])

    return save_figure(fig, OUT_DIR / "fig09-multiple-testing.png", tight_rect=(0, 0.02, 1, 0.90))


def build_osc_replication():
    """Fig 13: Open Science Collaboration (2015, Science) before vs after replication."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 4.4), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])

    fig.suptitle(
        "開放科學合作計畫（OSC 2015, Science）：100 項心理學研究複製對比",
        x=0.04,
        y=0.95,
        ha="left",
        fontsize=13,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.875,
        "獨立高檢定力重做後，顯著結果比例驟降、平均效果量幾乎折半",
        fontsize=9.6,
        color=PALETTE["muted"],
    )

    labels = ["原始研究\n(Original)", "獨立複製\n(Replication)"]
    colors = [PALETTE["blue"], PALETTE["accent"]]

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)

    # Panel 1: Significant results (%)
    sig_vals = [97, 36]
    bars1 = ax1.bar(labels, sig_vals, color=colors, width=0.52, zorder=3)
    for bar, v in zip(bars1, sig_vals):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            v + 2.5,
            f"{v}%",
            ha="center",
            va="bottom",
            fontsize=11.5,
            fontweight=700,
            color=PALETTE["ink"],
        )
    ax1.annotate(
        "−61 個百分點",
        xy=(1, 49),
        xytext=(0.56, 78),
        ha="center",
        fontsize=9,
        fontweight=600,
        color=PALETTE["red"],
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["wash"], edgecolor=PALETTE["red"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.2, shrinkB=4),
    )
    ax1.set_title("統計顯著比例（p < 0.05）", fontsize=10.5, fontweight=600, color=PALETTE["ink"], pad=12)
    ax1.set_ylim(0, 118)
    ax1.set_ylabel("百分比（%）", fontsize=9.5, color=PALETTE["muted"])

    # Panel 2: Mean effect size (r)
    es_vals = [0.403, 0.197]
    bars2 = ax2.bar(labels, es_vals, color=colors, width=0.52, zorder=3)
    for bar, v in zip(bars2, es_vals):
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            v + 0.012,
            f"{v:.3f}",
            ha="center",
            va="bottom",
            fontsize=11.5,
            fontweight=700,
            color=PALETTE["ink"],
        )
    ax2.annotate(
        "折半（約 −51%）",
        xy=(1, 0.255),
        xytext=(0.64, 0.375),
        ha="center",
        fontsize=9,
        fontweight=600,
        color=PALETTE["red"],
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["wash"], edgecolor=PALETTE["red"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.2, shrinkB=4),
    )
    ax2.set_title("平均效果量（相關係數 r）", fontsize=10.5, fontweight=600, color=PALETTE["ink"], pad=12)
    ax2.set_ylim(0, 0.50)
    ax2.set_ylabel("平均效果量 M_r", fontsize=9.5, color=PALETTE["muted"])

    return save_figure(fig, OUT_DIR / "fig13-osc-replication.png", tight_rect=(0.01, 0.02, 0.99, 0.84))


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    for fn in (build_semmelweis_mortality, build_multiple_testing, build_osc_replication):
        out = fn()
        print(f"Saved: {out}")


if __name__ == "__main__":
    main()
