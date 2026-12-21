"""Generate publication-grade figures for 《大腦怎麼編造過去》 (mem).

Usage:
    python3 books/memory/build_figures.py
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = ROOT / "book-src/figures"


def fig03_ebbinghaus():
    """Ebbinghaus (1885) method-of-savings forgetting curve."""
    fig, ax = new_figure(
        "Ebbinghaus 1885 節省法遺忘曲線",
        "重學省下的功夫（%）先快後慢；n = 1 單一受試者量級",
        figsize=(8.6, 4.6),
    )

    # Use evenly spaced ordinal positions so both 20 min and 31 days are readable
    labels = ["20 分鐘", "1 小時", "9 小時", "1 天", "6 天", "31 天"]
    savings = [58, 44, 36, 34, 25, 21]
    x = np.arange(len(labels))

    ax.fill_between(x, savings, 0, color=PALETTE["blue"], alpha=0.10, zorder=1)
    ax.plot(
        x,
        savings,
        color=PALETTE["blue"],
        lw=2.6,
        marker="o",
        markersize=7.5,
        markerfacecolor=PALETTE["bg"],
        markeredgewidth=2.2,
        zorder=3,
    )

    for xi, yi in zip(x, savings):
        offset_y = 10 if xi != 2 else 11
        ax.annotate(
            f"{yi}%",
            (xi, yi),
            textcoords="offset points",
            xytext=(0, offset_y),
            ha="center",
            fontsize=10,
            fontweight=600,
            color=PALETTE["ink"],
        )

    ax.annotate(
        "前 1 小時掉最兇\n(−14 個百分點)",
        xy=(0.5, 51),
        xytext=(1.65, 62),
        fontsize=9,
        color=PALETTE["accent"],
        fontweight=500,
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.2, connectionstyle="arc3,rad=0.15"),
    )

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10, color=PALETTE["ink"])
    ax.set_ylabel("節省法保留量（%）", fontsize=10, color=PALETTE["muted"])
    ax.set_ylim(0, 72)
    ax.set_xlim(-0.4, len(labels) - 0.6)
    ax.text(
        0.01,
        0.04,
        "註：縱軸為「重學節省百分比」，非直接回憶正確率；水平軸依觀測點等距排列（非線性時間）。",
        transform=ax.transAxes,
        fontsize=8.2,
        color=PALETTE["muted"],
    )

    return save_figure(fig, OUT_DIR / "fig03-ebbinghaus-forgetting.png")


def fig05_loftus_1974():
    """Loftus & Palmer (1974) two-panel summary: speed estimate vs broken glass."""
    fig, (ax1, ax2) = plt.subplots(
        1,
        2,
        figsize=(9.4, 4.6),
        dpi=220,
        gridspec_kw={"width_ratios": [1.35, 1.0]},
    )
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "Loftus & Palmer (1974)：一個動詞的重量",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])

    # Left panel: Experiment 1 (n=45)
    verbs = ["contacted\n接觸", "hit\n撞到", "bumped\n碰撞", "collided\n相撞", "smashed\n猛撞"]
    speeds = [31.8, 34.0, 38.1, 39.3, 40.8]
    y_pos = np.arange(len(verbs))
    bar_colors = [PALETTE["grid"], PALETTE["muted"], PALETTE["blue"], PALETTE["blue"], PALETTE["red"]]

    bars1 = ax1.barh(y_pos, speeds, height=0.58, color=bar_colors, zorder=3)
    ax1.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(verbs, fontsize=9.2, color=PALETTE["ink"])
    ax1.set_xlim(0, 49)
    ax1.set_xlabel("平均估計車速（mph）", fontsize=9.8, color=PALETTE["muted"])
    ax1.set_title("實驗一（n = 45）：措辭抬高速度估計", loc="left", fontsize=10.3, color=PALETTE["ink"], pad=10)

    for bar, val in zip(bars1, speeds):
        ax1.text(
            val + 0.8,
            bar.get_y() + bar.get_height() / 2,
            f"{val:.1f}",
            va="center",
            ha="left",
            fontsize=9.3,
            fontweight=600,
            color=PALETTE["ink"],
        )

    # Right panel: Experiment 2 (n=150, 50 per group)
    groups = ["控制組\n（沒問速度）", "hit\n（撞到）", "smashed\n（猛撞）"]
    rates = [12, 14, 32]
    fracs = ["6/50", "7/50", "16/50"]
    x_pos = np.arange(len(groups))
    colors2 = [PALETTE["muted"], PALETTE["blue"], PALETTE["red"]]

    bars2 = ax2.bar(x_pos, rates, width=0.56, color=colors2, zorder=3)
    ax2.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(groups, fontsize=9.2, color=PALETTE["ink"])
    ax2.set_ylim(0, 42)
    ax2.set_ylabel("誤報看到碎玻璃（%）", fontsize=9.8, color=PALETTE["muted"])
    ax2.set_title("實驗二（n = 150）：一週後碎玻璃誤報", loc="left", fontsize=10.3, color=PALETTE["ink"], pad=10)

    for bar, val, frac in zip(bars2, rates, fracs):
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.1,
            f"{val}%\n({frac})",
            ha="center",
            va="bottom",
            fontsize=9.0,
            fontweight=600,
            color=PALETTE["ink"],
        )

    ax2.annotate(
        "+20 個百分點",
        xy=(1.74, 30.0),
        xytext=(0.75, 33.5),
        fontsize=8.6,
        color=PALETTE["red"],
        fontweight=600,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1, connectionstyle="arc3,rad=-0.12"),
    )

    return save_figure(fig, OUT_DIR / "fig05-loftus-1974.png", tight_rect=(0, 0, 1, 0.90))


def fig10_flashbulb_gap():
    """Hirst & Phelps (2015) 9/11 10-year tracking: consistency drops vs confidence stays high."""
    fig, ax1 = new_figure(
        "9/11 十年追蹤：記憶一致性驟降 vs 主觀信心高檔",
        "Hirst & Phelps 等人（2015）雙軌趨勢示意（兩軸尺度不同，四輪全完成 n = 202）",
        figsize=(8.8, 4.7),
    )

    labels = ["1 週\n（基準）", "約 11 個月", "約 35 個月", "10 年"]
    x = np.arange(len(labels))

    # Consistency (%) derived from ch10: 100% baseline -> ~63% at 11 mo -> ~56% at 35 mo (-0.07) -> ~55% at 10 yr (flat)
    consistency = [100, 63, 56, 55]

    # Confidence (1–5 scale, illustrative plateau anchored to ch10 round 2 ~4.41 & round 3 ~4.25)
    confidence = [4.50, 4.41, 4.25, 4.25]

    ax2 = ax1.twinx()
    ax2.spines["top"].set_visible(False)
    ax2.spines["left"].set_visible(False)
    ax2.spines["right"].set_color(PALETTE["accent"])
    ax2.spines["bottom"].set_color(PALETTE["muted"])

    l1 = ax1.plot(
        x,
        consistency,
        color=PALETTE["blue"],
        lw=2.6,
        marker="o",
        markersize=7.5,
        markerfacecolor=PALETTE["bg"],
        markeredgewidth=2.2,
        label="記憶一致性（左軸，%）",
        zorder=3,
    )
    l2 = ax2.plot(
        x,
        confidence,
        color=PALETTE["accent"],
        lw=2.6,
        linestyle="--",
        marker="s",
        markersize=7,
        markerfacecolor=PALETTE["bg"],
        markeredgewidth=2.2,
        label="主觀信心（右軸，1–5 分）",
        zorder=3,
    )

    # Labels for consistency
    for xi, yi in zip(x, consistency):
        dy = 11 if xi == 0 else -17
        txt = "基準 100%" if xi == 0 else f"約 {yi}%"
        ax1.annotate(
            txt,
            (xi, yi),
            textcoords="offset points",
            xytext=(0, dy),
            ha="center",
            fontsize=9.1,
            fontweight=600,
            color=PALETTE["blue"],
        )

    # Labels for confidence
    conf_notes = ["基準高檔", "約 4.41", "約 4.25", "統計無顯著下降"]
    for xi, yi, note in zip(x, confidence, conf_notes):
        dy = -18 if xi == 0 else 11
        ax2.annotate(
            note,
            (xi, yi),
            textcoords="offset points",
            xytext=(0, dy),
            ha="center",
            fontsize=8.9,
            fontweight=600,
            color=PALETTE["accent"],
        )

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=9.8, color=PALETTE["ink"])
    ax1.set_ylabel("與首輪基準的一致性（%）", fontsize=9.8, color=PALETTE["blue"])
    ax1.tick_params(axis="y", colors=PALETTE["blue"])
    ax1.set_ylim(25, 112)
    ax1.set_xlim(-0.4, 3.45)

    ax2.set_ylabel("主觀信心評分（1–5 分）", fontsize=9.8, color=PALETTE["accent"])
    ax2.tick_params(axis="y", colors=PALETTE["accent"])
    ax2.set_ylim(2.0, 5.2)

    # Combined legend
    lines = l1 + l2
    legend_labels = [l.get_label() for l in lines]
    ax1.legend(
        lines,
        legend_labels,
        loc="lower left",
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=9.2,
    )

    ax1.text(
        0.99,
        0.03,
        "示意註：10 年一致率與第 1、4 輪信心為依文獻描述「趨緩打平／高檔不墜」之示意點",
        transform=ax1.transAxes,
        ha="right",
        fontsize=7.8,
        color=PALETTE["muted"],
    )

    return save_figure(fig, OUT_DIR / "fig10-flashbulb-gap.png")


def fig15_dresler_2017():
    """Dresler et al. (2017) method of loci training vs memory athletes."""
    fig, ax = new_figure(
        "Dresler (2017) 位置記憶法訓練對照",
        "20 分鐘延遲詞表回憶平均表現（滿分 72 詞；普通組六週共 40 次半小時訓練）",
        figsize=(8.6, 4.5),
    )

    labels = ["未訓練基準\n（普通人）", "六週訓練後\n（位置記憶法）", "世界級記憶運動員\n（對照組 n = 23）"]
    scores = [26, 62, 71]
    colors = [PALETTE["muted"], PALETTE["teal"], PALETTE["blue"]]
    x = np.arange(len(labels))

    bars = ax.bar(x, scores, width=0.52, color=colors, zorder=3)
    ax.axhline(72, color=PALETTE["accent"], linestyle=":", lw=1.4, zorder=2)
    ax.text(2.42, 72.8, "滿分 72 詞", ha="right", va="bottom", fontsize=8.8, color=PALETTE["accent"], fontweight=600)

    for bar, val in zip(bars, scores):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.4,
            f"{val} 詞",
            ha="center",
            va="bottom",
            fontsize=10.8,
            fontweight=600,
            color=PALETTE["ink"],
        )

    ax.annotate(
        "+36 詞\n（效果維持 4 個月）",
        xy=(0.73, 60.0),
        xytext=(0.32, 48.0),
        ha="center",
        fontsize=9.1,
        fontweight=600,
        color=PALETTE["teal"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.3, connectionstyle="arc3,rad=-0.18"),
    )

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.8, color=PALETTE["ink"])
    ax.set_ylabel("正確回憶詞數（上限 72）", fontsize=10, color=PALETTE["muted"])
    ax.set_ylim(0, 82)
    ax.set_xlim(-0.55, 2.55)

    return save_figure(fig, OUT_DIR / "fig15-dresler-2017.png")


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    for fn in (fig03_ebbinghaus, fig05_loftus_1974, fig10_flashbulb_gap, fig15_dresler_2017):
        out = fn()
        print(f"Saved: {out}")


if __name__ == "__main__":
    main()
