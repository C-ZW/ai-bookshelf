"""Generate publication-grade figures for 《專家是怎麼煉成的》 (expert)."""

import sys
from pathlib import Path

import numpy as np
import matplotlib.patches as mpatches

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = Path(__file__).parent / "book-src" / "figures"


def build_fig03_replication_hours():
    """Macnamara & Maitra (2019) replication: cumulative solo practice by age 18."""
    fig, ax = new_figure(
        "2019 複製研究：18 歲前累積獨自練習時數",
        "Macnamara & Maitra (2019) Royal Society Open Science — 最佳組反而比良好組練得少",
        figsize=(8.6, 4.7),
    )

    labels = ["較不傑出組\n(less accomplished)", "良好組\n(good)", "最佳組\n(best)"]
    hours = [4558, 9844, 8224]
    colors = [PALETTE["muted"], PALETTE["blue"], PALETTE["accent"]]

    x = np.arange(len(labels))
    bars = ax.bar(x, hours, width=0.52, color=colors, edgecolor="none", zorder=3)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10.5, color=PALETTE["ink"])
    ax.set_ylabel("累積獨自練習時數（小時）", fontsize=10.5)
    ax.set_ylim(0, 13800)
    ax.yaxis.set_major_formatter(lambda v, _: f"{int(v):,}")

    for bar, h in zip(bars, hours):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + 260,
            f"{h:,} h",
            ha="center",
            va="bottom",
            fontsize=11,
            fontweight=600,
            color=PALETTE["ink"],
        )

    # Bracket comparing good vs best (non-significant)
    y_brk = 11500
    ax.plot([1, 1, 2, 2], [11000, y_brk, y_brk, 11000], color=PALETTE["red"], lw=1.4, zorder=4)
    ax.text(
        1.5,
        y_brk + 260,
        "差異不顯著（p ≈ 0.364）\n最佳組反而少 1,620 h",
        ha="center",
        va="bottom",
        fontsize=9.2,
        fontweight=600,
        color=PALETTE["red"],
        linespacing=1.35,
    )

    fig.text(
        0.04,
        0.025,
        "註：雙盲設計重做 Ericsson et al. (1993)。「練越多水準越高」的乾淨階梯在最頂端斷裂，但前兩組仍遠多於較不傑出組。",
        fontsize=8.3,
        color=PALETTE["muted"],
    )

    save_figure(fig, OUT_DIR / "fig03-replication-hours.png", tight_rect=(0, 0.065, 1, 0.90))


def build_fig08_kind_wicked():
    """2D quadrant: kind vs wicked learning environments."""
    fig, ax = new_figure(
        "友善（Kind）vs 險惡（Wicked）學習環境",
        "Hogarth (2001, 2015) 概念示意 — 橫軸為環境規律性，縱軸為回饋清晰即時度",
        figsize=(8.6, 5.4),
        y_grid=False,
    )

    # Subtle quadrant background shading
    ax.axvspan(0.5, 1.0, ymin=0.5, ymax=1.0, color=PALETTE["teal"], alpha=0.07, zorder=0)
    ax.axvspan(0.0, 0.5, ymin=0.0, ymax=0.5, color=PALETTE["red"], alpha=0.06, zorder=0)
    ax.axvline(0.5, color=PALETTE["grid"], lw=1.5, ls="--", zorder=1)
    ax.axhline(0.5, color=PALETTE["grid"], lw=1.5, ls="--", zorder=1)

    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.set_xticks([0.15, 0.5, 0.85])
    ax.set_xticklabels(["低（規則會變、情境新穎）", "中", "高（規則穩定、模式重複）"], fontsize=9.2)
    ax.set_yticks([0.15, 0.5, 0.85])
    ax.set_yticklabels(["延遲／稀疏／誤導", "中", "即時／明確／可歸因"], fontsize=9.2)
    ax.set_xlabel("環境規律性（可預測性）", fontsize=10.5, labelpad=8)
    ax.set_ylabel("回饋清晰與即時度", fontsize=10.5, labelpad=8)

    # Quadrant titles
    ax.text(0.53, 0.95, "友善環境（Kind）\n刻意練習最容易奏效", ha="left", va="top",
            fontsize=9.8, fontweight=600, color=PALETTE["teal"])
    ax.text(0.03, 0.45, "險惡環境（Wicked）\n容易養出偽專業／效度錯覺", ha="left", va="top",
            fontsize=9.8, fontweight=600, color=PALETTE["red"])

    # Points: (x, y, label, dx, dy, color, ha)
    points = [
        (0.89, 0.84, "西洋棋", -0.02, -0.055, PALETTE["teal"], "right"),
        (0.80, 0.72, "音樂演奏", 0.02, -0.045, PALETTE["teal"], "left"),
        (0.71, 0.63, "競技運動", 0.02, -0.045, PALETTE["blue"], "left"),
        (0.45, 0.36, "醫療診斷\n（部分科別）", 0.02, 0.02, PALETTE["accent"], "left"),
        (0.24, 0.27, "人事面試", 0.02, -0.045, PALETTE["red"], "left"),
        (0.14, 0.16, "股市擇時", 0.02, 0.015, PALETTE["red"], "left"),
    ]

    for px, py, label, dx, dy, col, ha in points:
        ax.scatter(px, py, s=110, color=col, edgecolor=PALETTE["bg"], linewidth=1.6, zorder=4)
        ax.annotate(
            label,
            xy=(px, py),
            xytext=(px + dx, py + dy),
            ha=ha,
            va="center",
            fontsize=9.8,
            fontweight=600,
            color=PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg"], edgecolor=col, alpha=0.88, lw=0.8),
            zorder=5,
        )

    fig.text(
        0.04,
        0.025,
        "註：此圖為依 Hogarth (2001, 2015) 與 Kahneman & Klein (2009) 繪製的概念示意定位，非量表實測分數。",
        fontsize=8.3,
        color=PALETTE["muted"],
    )

    save_figure(fig, OUT_DIR / "fig08-kind-wicked.png", tight_rect=(0, 0.065, 1, 0.90))


def build_fig09_macnamara_2014():
    """Macnamara, Hambrick & Oswald (2014): variance explained across 5 domains."""
    fig, ax = new_figure(
        "Macnamara (2014) 五領域：刻意練習解釋的表現變異",
        "Macnamara, Hambrick & Oswald (2014) Psychological Science — 落差本身就是論點",
        figsize=(8.6, 4.6),
        y_grid=False,
    )

    domains = ["職業（Professions）", "教育（Education）", "運動（Sports）", "音樂（Music）", "遊戲（Games）"]
    # Use 0.5 only for visual sliver of "<1%"
    values = [0.5, 4.0, 18.0, 21.0, 26.0]
    labels = ["< 1%", "4%", "18%", "21%", "26%"]
    colors = [
        PALETTE["red"],    # wicked
        PALETTE["accent"], # leaning wicked
        PALETTE["teal"],   # kind
        PALETTE["teal"],   # kind
        PALETTE["blue"],   # kind
    ]

    y = np.arange(len(domains))
    bars = ax.barh(y, values, height=0.55, color=colors, edgecolor="none", zorder=3)

    ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)
    ax.set_yticks(y)
    ax.set_yticklabels(domains, fontsize=10.3, color=PALETTE["ink"])
    ax.set_xlim(0, 31.5)
    ax.set_xlabel("刻意練習解釋的表現變異（%）", fontsize=10.5)

    for bar, val, txt in zip(bars, values, labels):
        ax.text(
            val + 0.55,
            bar.get_y() + bar.get_height() / 2,
            txt,
            ha="left",
            va="center",
            fontsize=10.8,
            fontweight=600,
            color=PALETTE["ink"],
        )

    # Subtle separator between wicked and kind groups
    ax.axhline(1.5, color=PALETTE["muted"], lw=1.0, ls=":", alpha=0.7, zorder=2)

    legend_handles = [
        mpatches.Patch(color=PALETTE["blue"], label="友善環境（Kind）— 回饋即時明確"),
        mpatches.Patch(color=PALETTE["red"], label="險惡環境（Wicked）— 回饋稀疏延遲／含混"),
    ]
    ax.legend(
        handles=legend_handles,
        loc="lower right",
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=9.0,
    )

    fig.text(
        0.04,
        0.025,
        "註：各領域數值來自統合分析 Table 2；不提供單一總平均，以免抹掉 Kind（遊戲 26%）與 Wicked（職業 <1%）間數十倍的落差。",
        fontsize=8.3,
        color=PALETTE["muted"],
    )

    save_figure(fig, OUT_DIR / "fig09-macnamara-2014.png", tight_rect=(0, 0.065, 1, 0.90))


def build_fig14_sensitive_period():
    """Conceptual curves: gradual sensitive period vs strong critical period cliff."""
    fig, ax = new_figure(
        "漸降「敏感期」vs 強版「關鍵期斷崖」",
        "起步年齡與最終水準／學習效率之概念示意 — 門掩上了，但沒上鎖",
        figsize=(8.6, 4.6),
    )

    age = np.linspace(0, 45, 400)

    # Strong critical period (cliff at ~15)
    cliff = np.where(age <= 15, 0.92, 0.05)

    # Gradual sensitive period (smooth logistic decline, never hits zero)
    sensitive = 0.24 + 0.68 / (1 + np.exp((age - 19.5) / 5.5))

    ax.plot(age, cliff, color=PALETTE["red"], lw=2.4, ls="--", label="強版關鍵期（斷崖模型，現代研究多不支持）", zorder=3)
    ax.plot(age, sensitive, color=PALETTE["teal"], lw=2.8, label="敏感期（漸降斜坡，成人可塑性終生在）", zorder=4)

    # Highlight the transition region
    ax.axvspan(14, 21, color=PALETTE["wash"], alpha=0.85, zorder=0)
    ax.text(17.5, 0.97, "常見討論的\n窗口轉折區", ha="center", va="top", fontsize=8.6, color=PALETTE["muted"])

    # Annotate adult tail
    ax.annotate(
        "緩降但不歸零：\n成人仍可學會，只是成本更高",
        xy=(35, sensitive[np.argmin(np.abs(age - 35))]),
        xytext=(28.5, 0.50),
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.2),
        fontsize=9.2,
        fontweight=600,
        color=PALETTE["teal"],
        ha="center",
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg"], edgecolor=PALETTE["teal"], lw=0.8, alpha=0.92),
    )

    ax.annotate(
        "斷崖假說：\n過了窗口直接歸零",
        xy=(15.5, 0.18),
        xytext=(8.0, 0.22),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.2),
        fontsize=9.2,
        color=PALETTE["red"],
        ha="center",
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg"], edgecolor=PALETTE["red"], lw=0.8, alpha=0.92),
    )

    ax.set_xlim(0, 45)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("起步年齡（歲）", fontsize=10.5)
    ax.set_ylabel("相對學習效率／最終水準（示意）", fontsize=10.5)
    ax.set_yticks([0.0, 0.5, 1.0])
    ax.set_yticklabels(["低（歸零）", "中", "高"], fontsize=9.5)

    ax.legend(
        loc="upper right",
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=9.0,
    )

    fig.text(
        0.04,
        0.025,
        "註：此為概念示意曲線（對照 Lenneberg 1967 強版關鍵期與現代敏感期觀點），不同次能力（如口音 vs 詞彙）斜率各異。",
        fontsize=8.3,
        color=PALETTE["muted"],
    )

    save_figure(fig, OUT_DIR / "fig14-sensitive-period.png", tight_rect=(0, 0.065, 1, 0.90))


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    build_fig03_replication_hours()
    build_fig08_kind_wicked()
    build_fig09_macnamara_2014()
    build_fig14_sensitive_period()
    print(f"Generated 4 figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
