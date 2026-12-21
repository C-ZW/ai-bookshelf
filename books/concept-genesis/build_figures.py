"""Generate 4 publication-grade editorial figures for concept《概念誕生史》.

All numbers are strictly grounded in ch06, ch09, ch12, and ch13 of book-src/.
"""

import math
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
FIG_DIR = BOOK_DIR / "book-src/figures"
sys.path.insert(0, str(BOOK_DIR.parents[1] / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure


def fig06_microstates_w():
    """Boltzmann microstate multiplicity W = C(N, k) for N = 20."""
    n = 20
    ks = np.arange(0, n + 1)
    ws = np.array([math.comb(n, int(k)) for k in ks], dtype=float)
    total = 2**n  # 1,048,576
    peak_w = math.comb(n, n // 2)  # 184,756
    peak_pct = peak_w / total * 100

    fig, ax = new_figure(
        "波茲曼微觀排列數分布：$W = C(N, k)$",
        "以 N = 20 顆可區分分子分布於左右兩箱為例（ch06 另舉 N = 4 與 N = 100）",
        figsize=(8.6, 4.7),
    )

    colors = [
        PALETTE["accent"] if k == n // 2 else PALETTE["blue"] if abs(k - n // 2) <= 2 else "#b8c7d6"
        for k in ks
    ]
    ax.bar(ks, ws / 1000.0, width=0.72, color=colors, edgecolor="none", zorder=3)

    ax.set_xlabel("左箱分子數 k（右箱為 20 − k）", fontsize=10, labelpad=8)
    ax.set_ylabel("微觀排列數 W（千種）", fontsize=10, labelpad=8)
    ax.set_xticks(np.arange(0, n + 1, 2))
    ax.set_xlim(-0.8, n + 0.8)
    ax.set_ylim(0, 225)

    # Peak annotation
    ax.annotate(
        f"平衡峰值 k = 10\nW = {peak_w:,}（占總數 {peak_pct:.1f}%）",
        xy=(10, peak_w / 1000.0),
        xytext=(12.6, 198),
        fontsize=9.2,
        fontweight=600,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.2),
        va="center",
    )

    # Extreme tail annotation
    ax.annotate(
        "全擠左箱 k = 0\nW = 1（ln W = 0）",
        xy=(0, 2),
        xytext=(0.5, 58),
        fontsize=8.6,
        color=PALETTE["muted"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
        va="center",
    )

    # Companion reference box grounded strictly in ch06
    ax.text(
        0.98,
        0.56,
        f"總排列數 $2^{{20}} = {total:,}$\n\nch06 對照例：\n• N = 4：W 分布 1, 4, 6, 4, 1\n• N = 100：k = 50 約 $10^{{29}}$ 種\n  而全擠一側仍只有 1 種",
        transform=ax.transAxes,
        ha="right",
        va="top",
        fontsize=8.3,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.55", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=1.0),
    )

    return save_figure(fig, FIG_DIR / "fig06-microstates-w.png", strict_glyphs=True)


def fig09_blending_vs_particulate():
    """Genetic variance across generations t = 0..10: blending vs particulate."""
    t = np.arange(0, 11)
    blending = 100.0 / (2.0**t)
    particulate = np.full_like(t, 100.0, dtype=float)

    fig, ax = new_figure(
        "融合遺傳與顆粒遺傳：十代內的變異保留比較",
        "每代與普通族群交配後，初始變異保留比例（t = 0 → 10）",
        figsize=(8.6, 4.6),
    )

    ax.plot(
        t,
        particulate,
        color=PALETTE["teal"],
        lw=2.5,
        marker="o",
        markersize=5.5,
        label=r"孟德爾顆粒遺傳（$\sigma_t^2 = \sigma_0^2$，不稀釋）",
        zorder=4,
    )
    ax.plot(
        t,
        blending,
        color=PALETTE["red"],
        lw=2.5,
        marker="s",
        markersize=5.2,
        label=r"融合遺傳（$\sigma_t^2 = \sigma_0^2 / 2^t$，每代對半稀釋）",
        zorder=4,
    )
    ax.fill_between(t, blending, particulate, color=PALETTE["wash"], alpha=0.85, zorder=1)

    # Key annotations matching ch09 text
    annots = [
        (1, 50.0, "F1: 50%", (1.15, 58)),
        (2, 25.0, "F2: 25%", (2.15, 34)),
        (3, 12.5, "F3: 12.5%", (3.15, 22)),
        (4, 6.25, "F4: 6.25%", (4.15, 15)),
    ]
    for x, y, txt, (tx, ty) in annots:
        ax.annotate(
            txt,
            xy=(x, y),
            xytext=(tx, ty),
            fontsize=8.2,
            color=PALETTE["red"],
            arrowprops=dict(arrowstyle="-", color=PALETTE["red"], lw=0.7, alpha=0.7),
        )

    ax.annotate(
        "t = 10：1/1024 ≈ 0.1%\n（詹金 1867 質疑：稀釋到\n天擇來不及辨識）",
        xy=(10, blending[-1]),
        xytext=(6.6, 36),
        fontsize=8.7,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#fffaf5", edgecolor=PALETTE["red"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1),
    )

    ax.set_xlabel("世代 t", fontsize=10, labelpad=8)
    ax.set_ylabel("保留變異比例（%）", fontsize=10, labelpad=8)
    ax.set_xticks(t)
    ax.set_xlim(-0.3, 10.4)
    ax.set_ylim(-4, 118)
    ax.legend(loc="center left", bbox_to_anchor=(0.35, 0.72), frameon=False, fontsize=9.2)

    return save_figure(fig, FIG_DIR / "fig09-blending-vs-particulate.png", strict_glyphs=True)


def fig12_cpi_three_tier():
    """CPI 3-tier expenditure-basket weight and weighted inflation rate (ch12)."""
    labels = ["低所得家庭", "官方平均籃子", "高所得家庭"]
    w_food = np.array([45, 25, 15], dtype=float)
    w_rent = np.array([35, 30, 20], dtype=float)
    w_elec = np.array([20, 45, 65], dtype=float)
    # Price changes from ch12: food +10%, rent +8%, electronics/entertainment -4%
    cpi_net = w_food * 0.10 + w_rent * 0.08 + w_elec * (-0.04)  # [6.5, 3.1, 0.5]

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(8.8, 4.6), dpi=220, gridspec_kw={"width_ratios": [1.35, 1.0]}
    )
    fig.patch.set_facecolor(PALETTE["bg"])

    fig.suptitle(
        "同一把 CPI 尺，三種生活體感：籃子權重如何藏起痛感",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.0,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.895,
        "假設同一年：食物 +10%、居住／房租 +8%、電子產品與娛樂 −4%（ch12 試算例）",
        ha="left",
        fontsize=9.6,
        color=PALETTE["muted"],
    )

    # Left panel: 100% stacked bar of expenditure weights
    x = np.arange(len(labels))
    bar_w = 0.58
    ax1.bar(x, w_food, width=bar_w, color=PALETTE["red"], label="食物（+10%）", zorder=3)
    ax1.bar(x, w_rent, width=bar_w, bottom=w_food, color=PALETTE["accent"], label="居住／房租（+8%）", zorder=3)
    ax1.bar(x, w_elec, width=bar_w, bottom=w_food + w_rent, color=PALETTE["blue"], label="電子／娛樂等（−4%）", zorder=3)

    for i in range(len(labels)):
        ax1.text(i, w_food[i] / 2, f"{int(w_food[i])}%", ha="center", va="center", color="white", fontsize=9.2, fontweight=600)
        ax1.text(i, w_food[i] + w_rent[i] / 2, f"{int(w_rent[i])}%", ha="center", va="center", color="white", fontsize=9.2, fontweight=600)
        ax1.text(i, w_food[i] + w_rent[i] + w_elec[i] / 2, f"{int(w_elec[i])}%", ha="center", va="center", color="white", fontsize=9.2, fontweight=600)

    ax1.set_title("支出權重結構（%）", loc="left", fontsize=10.2, fontweight=600, color=PALETTE["ink"], pad=8)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=9.3, color=PALETTE["ink"])
    ax1.set_ylim(0, 118)
    ax1.set_yticks([0, 25, 50, 75, 100])
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.spines["left"].set_color(PALETTE["grid"])
    ax1.spines["bottom"].set_color(PALETTE["muted"])
    ax1.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.03), ncol=3, frameon=False, fontsize=7.8, handlelength=1.1, columnspacing=0.9)

    # Right panel: Weighted inflation rate comparison
    y = np.arange(len(labels))[::-1]
    bar_colors = [PALETTE["red"], PALETTE["muted"], PALETTE["blue"]]
    bars = ax2.barh(y, cpi_net, height=0.52, color=bar_colors, zorder=3)
    ax2.axvline(0, color=PALETTE["muted"], lw=0.9, zorder=2)

    for yi, val in zip(y, cpi_net):
        ax2.text(
            val + 0.18,
            yi,
            f"+{val:.1f}%",
            va="center",
            ha="left",
            fontsize=10.0,
            fontweight=600,
            color=PALETTE["ink"],
        )

    ax2.set_title("加權通膨率體感（%）", loc="left", fontsize=10.2, fontweight=600, color=PALETTE["ink"], pad=8)
    ax2.set_yticks(y)
    ax2.set_yticklabels(labels, fontsize=9.3, color=PALETTE["ink"])
    ax2.set_xlim(0, 8.4)
    ax2.set_xticks([0, 2, 4, 6, 8])
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.spines["left"].set_color(PALETTE["grid"])
    ax2.spines["bottom"].set_color(PALETTE["muted"])
    ax2.grid(axis="x", color=PALETTE["grid"], lw=0.8, zorder=0)

    return save_figure(fig, FIG_DIR / "fig12-cpi-three-tier.png", strict_glyphs=True, tight_rect=(0, 0, 1, 0.87))


def fig13_kuznets_1929_1932():
    """Kuznets 1929 -> 1932 US national income drop across two definitions (ch13)."""
    groups = ["生產國民所得\n(income produced)", "已分配國民所得\n(income paid out)"]
    y_1929 = np.array([830, 810], dtype=float)
    y_1932 = np.array([395, 490], dtype=float)  # 390-400 range midpoint = 395

    fig, ax = new_figure(
        "顧志耐 1929 → 1932 美國國民所得報告：兩把尺量出的深淵",
        "單位：億美元（1934 年參議院第 124 號文件；生產國民所得 1932 年為約 390–400 億區間）",
        figsize=(8.6, 4.7),
    )

    x = np.arange(len(groups))
    w = 0.30
    b1 = ax.bar(x - w / 2 - 0.02, y_1929, width=w, color=PALETTE["blue"], label="1929 年", zorder=3)
    b2 = ax.bar(x + w / 2 + 0.02, y_1932, width=w, color=PALETTE["accent"], label="1932 年", zorder=3)

    # Error bar strictly showing the 390-400 range cited in ch13
    ax.errorbar(
        x[0] + w / 2 + 0.02,
        395,
        yerr=5,
        fmt="none",
        ecolor=PALETTE["ink"],
        elinewidth=1.4,
        capsize=5,
        zorder=4,
    )

    # Bar value labels
    ax.text(x[0] - w / 2 - 0.02, 830 + 18, "約 830 億", ha="center", va="bottom", fontsize=9.4, fontweight=600, color=PALETTE["blue"])
    ax.text(x[0] + w / 2 + 0.02, 400 + 18, "約 390–400 億", ha="center", va="bottom", fontsize=9.1, fontweight=600, color=PALETTE["accent"])
    ax.text(x[1] - w / 2 - 0.02, 810 + 18, "約 810 億", ha="center", va="bottom", fontsize=9.4, fontweight=600, color=PALETTE["blue"])
    ax.text(x[1] + w / 2 + 0.02, 490 + 18, "約 490 億", ha="center", va="bottom", fontsize=9.4, fontweight=600, color=PALETTE["accent"])

    # Reference dashed lines and vertical drop arrows
    ax.plot([x[0] + 0.02, x[0] + w + 0.06], [830, 830], ls="--", color=PALETTE["grid"], lw=1.1, zorder=2)
    ax.annotate(
        "",
        xy=(x[0] + w / 2 + 0.02, 478),
        xytext=(x[0] + w / 2 + 0.02, 825),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["red"], lw=1.2),
        zorder=4,
    )
    ax.text(
        x[0] + w / 2 + 0.14,
        650,
        "跌掉逾半\n（> −50%）",
        ha="left",
        va="center",
        fontsize=9.0,
        fontweight=600,
        color=PALETTE["red"],
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#fff7f5", edgecolor=PALETTE["red"], lw=0.9),
    )

    ax.plot([x[1] + 0.02, x[1] + w + 0.06], [810, 810], ls="--", color=PALETTE["grid"], lw=1.1, zorder=2)
    ax.annotate(
        "",
        xy=(x[1] + w / 2 + 0.02, 568),
        xytext=(x[1] + w / 2 + 0.02, 805),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["muted"], lw=1.2),
        zorder=4,
    )
    ax.text(
        x[1] + w / 2 + 0.14,
        665,
        "下跌約 40%",
        ha="left",
        va="center",
        fontsize=9.0,
        fontweight=600,
        color=PALETTE["muted"],
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["muted"], lw=0.9),
    )

    # Gap callout between 1932 bars
    ax.text(
        0.50,
        215,
        "1932 年差近百億美元\n企業動用老本硬撐發薪",
        ha="center",
        va="center",
        fontsize=8.3,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.4", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=1.0),
    )

    ax.set_xticks(x)
    ax.set_xticklabels(groups, fontsize=10, color=PALETTE["ink"])
    ax.set_ylabel("國民所得（億美元）", fontsize=10, labelpad=8)
    ax.set_ylim(0, 990)
    ax.set_xlim(-0.55, 1.65)
    ax.legend(loc="upper right", frameon=False, fontsize=9.5, ncol=2)

    return save_figure(fig, FIG_DIR / "fig13-kuznets-1929-1932.png", strict_glyphs=True)


def main():
    font = apply_editorial_style()
    print(f"font={font}")
    for fn in (
        fig06_microstates_w,
        fig09_blending_vs_particulate,
        fig12_cpi_three_tier,
        fig13_kuznets_1929_1932,
    ):
        out = fn()
        print(f"saved={out}")


if __name__ == "__main__":
    main()
