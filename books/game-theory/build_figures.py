"""Generate publication-grade editorial figures for the game-theory book."""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = Path(__file__).parent / "book-src" / "figures"


def fig05_mixed_br():
    fig, ax = new_figure(
        "配對銅板：階梯狀最佳反應與混合納許均衡",
        "雙方各出正面的機率 (p, q)；兩條曲線唯一交點 (0.5, 0.5) 為混合均衡",
        figsize=(8.2, 4.8),
        y_grid=True,
    )
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    # BR1(q): p as a function of q (vertical on q=0.5)
    ax.plot([0, 0, 1, 1], [0, 0.5, 0.5, 1], color=PALETTE["blue"], lw=2.8,
            label="我方最佳反應 p*(q)（配對者）", zorder=3)
    # BR2(p): q as a function of p (horizontal on p=0.5)
    ax.plot([0, 0.5, 0.5, 1], [1, 1, 0, 0], color=PALETTE["accent"], lw=2.8,
            linestyle="--", label="對手最佳反應 q*(p)（不配對者）", zorder=4)

    ax.scatter([0.5], [0.5], s=110, color=PALETTE["red"], edgecolor=PALETTE["bg"],
               linewidth=1.8, zorder=6)
    ax.annotate(
        "混合 NE (p*=0.5, q*=0.5)\n期望報酬皆為 0",
        xy=(0.5, 0.5),
        xytext=(0.57, 0.72),
        fontsize=9.5,
        color=PALETTE["ink"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.4),
        zorder=7,
    )

    ax.text(0.03, 0.38, "q < 0.5 時\n我方選 p = 0", fontsize=8.8, color=PALETTE["blue"],
            va="center", ha="left")
    ax.text(0.97, 0.75, "q > 0.5 時\n我方選 p = 1", fontsize=8.8, color=PALETTE["blue"],
            va="center", ha="right")
    ax.text(0.24, 0.93, "p < 0.5 時對手選 q = 1", fontsize=8.8, color=PALETTE["accent"],
            ha="center", va="top")
    ax.text(0.76, 0.07, "p > 0.5 時對手選 q = 0", fontsize=8.8, color=PALETTE["accent"],
            ha="center", va="bottom")

    ax.set_xlim(-0.04, 1.04)
    ax.set_ylim(-0.05, 1.05)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel("我方出正面機率 p", fontsize=10.5)
    ax.set_ylabel("對手出正面機率 q", fontsize=10.5)
    ax.legend(loc="lower left", bbox_to_anchor=(0.01, 0.14), frameon=True,
              facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9)
    save_figure(fig, OUT_DIR / "fig05-mixed-br.png")


def fig07_repeated_delta():
    fig, ax = new_figure(
        "重複囚徒困境：折現因子 δ 與合作門檻",
        "脊椎矩陣 T=5, R=3, P=1, S=0；折現總報酬隨 δ 上升，跨過門檻後合作才划算",
        figsize=(8.6, 4.7),
        y_grid=True,
    )
    delta = np.linspace(0.0, 0.9, 400)
    v_coop = 3.0 / (1.0 - delta)
    v_grim = 5.0 + delta / (1.0 - delta)
    v_tft = 5.0 + 3.0 * (delta ** 2) / (1.0 - delta)

    ax.plot(delta, v_coop, color=PALETTE["teal"], lw=2.6, label="持續合作：3/(1−δ)", zorder=4)
    ax.plot(delta, v_grim, color=PALETTE["accent"], lw=2.2, linestyle="--",
            label="對 Grim 偏離一次：5 + δ/(1−δ)", zorder=3)
    ax.plot(delta, v_tft, color=PALETTE["purple"], lw=2.2, linestyle="-.",
            label="對 TFT 偏離一次：5 + 3δ²/(1−δ)", zorder=3)

    # Vertical threshold lines
    ax.axvline(0.5, color=PALETTE["accent"], lw=1.2, linestyle=":", alpha=0.85, zorder=2)
    ax.axvline(2/3, color=PALETTE["purple"], lw=1.2, linestyle=":", alpha=0.85, zorder=2)

    ax.scatter([0.5], [6.0], s=85, color=PALETTE["accent"], edgecolor=PALETTE["bg"],
               linewidth=1.5, zorder=5)
    ax.scatter([2/3], [9.0], s=85, color=PALETTE["purple"], edgecolor=PALETTE["bg"],
               linewidth=1.5, zorder=5)

    ax.annotate(
        "Grim 門檻\nδ = 1/2（V = 6）",
        xy=(0.5, 6.0),
        xytext=(0.24, 11.5),
        fontsize=9.2,
        color=PALETTE["accent"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.3),
    )
    ax.annotate(
        "TFT 門檻\nδ = 2/3（V = 9）",
        xy=(2/3, 9.0),
        xytext=(0.45, 19.5),
        fontsize=9.2,
        color=PALETTE["purple"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
        arrowprops=dict(arrowstyle="->", color=PALETTE["purple"], lw=1.3),
    )

    ax.axvspan(2/3, 0.9, color=PALETTE["teal"], alpha=0.07, zorder=0)
    ax.text(0.78, 3.0, "TFT 合作\n可維持區", fontsize=8.5, color=PALETTE["teal"],
            ha="center", va="bottom", fontweight=600)

    ax.set_xlim(0.0, 0.9)
    ax.set_ylim(2, 32)
    ax.set_xticks([0.0, 0.2, 0.4, 0.5, 0.67, 0.8, 0.9])
    ax.set_xticklabels(["0.0", "0.2", "0.4", "1/2", "2/3", "0.8", "0.9"])
    ax.set_xlabel("折現因子 δ（未來的陰影）", fontsize=10.5)
    ax.set_ylabel("折現總報酬 V", fontsize=10.5)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"],
              edgecolor=PALETTE["grid"], fontsize=9)
    save_figure(fig, OUT_DIR / "fig07-repeated-delta.png")


def fig09_hawk_dove_replicator():
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(8.6, 5.8), dpi=220, sharex=True,
        gridspec_kw={"height_ratios": [1.55, 1.0], "hspace": 0.22},
    )
    fig.patch.set_facecolor(PALETTE["bg"])
    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)

    fig.suptitle(
        "鷹鴿賽局：適存度交叉與一維複製動態",
        x=0.04, y=0.96, ha="left", fontsize=13.5, fontweight=600, color=PALETTE["ink"],
    )
    ax1.set_title(
        "資源價值 V=2；基準傷亡成本 C=4（p*=1/2），低傷亡變體 C=3（p*=2/3）",
        loc="left", fontsize=10, color=PALETTE["muted"], pad=10,
    )

    p = np.linspace(0, 1, 300)
    eh_4 = 2.0 - 3.0 * p      # V=2, C=4
    ed = 1.0 - p              # V/2 * (1-p)
    eh_3 = 2.0 - 2.5 * p      # V=2, C=3

    ax1.plot(p, eh_4, color=PALETTE["red"], lw=2.5, label="鷹適存度 E(H)（C=4）", zorder=4)
    ax1.plot(p, eh_3, color=PALETTE["accent"], lw=2.1, linestyle="--",
             label="鷹適存度 E(H)（C=3）", zorder=3)
    ax1.plot(p, ed, color=PALETTE["teal"], lw=2.5, label="鴿適存度 E(D)（V=2）", zorder=4)

    ax1.scatter([0.5], [0.5], s=90, color=PALETTE["red"], edgecolor=PALETTE["bg"],
                linewidth=1.5, zorder=5)
    ax1.scatter([2/3], [1/3], s=90, color=PALETTE["accent"], edgecolor=PALETTE["bg"],
                linewidth=1.5, zorder=5)

    ax1.annotate("ESS p* = 1/2\n(C=4)", xy=(0.5, 0.5), xytext=(0.30, -0.42),
                 fontsize=9, color=PALETTE["red"], fontweight=600,
                 bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
                 arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.2))
    ax1.annotate("ESS p* = 2/3\n(C=3)", xy=(2/3, 1/3), xytext=(0.74, 0.92),
                 fontsize=9, color=PALETTE["accent"], fontweight=600,
                 bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
                 arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.2))

    ax1.axvline(0.5, color=PALETTE["red"], lw=1.0, linestyle=":", alpha=0.65)
    ax1.axvline(2/3, color=PALETTE["accent"], lw=1.0, linestyle=":", alpha=0.65)
    ax1.set_ylim(-1.15, 2.2)
    ax1.set_ylabel("期望適存度", fontsize=10.5)
    ax1.legend(loc="lower left", frameon=True, facecolor=PALETTE["bg"],
               edgecolor=PALETTE["grid"], fontsize=8.8)

    # Bottom panel: 1D replicator dynamics dp/dt = p(1-p)(E_H - E_D)
    dp_4 = p * (1 - p) * (eh_4 - ed)
    dp_3 = p * (1 - p) * (eh_3 - ed)

    ax2.axhline(0, color=PALETTE["muted"], lw=1.2, zorder=2)
    ax2.plot(p, dp_4, color=PALETTE["red"], lw=2.3, label="dp/dt（C=4）", zorder=4)
    ax2.plot(p, dp_3, color=PALETTE["accent"], lw=1.9, linestyle="--", label="dp/dt（C=3）", zorder=3)

    # Flow arrows along y=0 for baseline C=4
    for x0, x1 in [(0.12, 0.28), (0.31, 0.44), (0.88, 0.72), (0.69, 0.56)]:
        ax2.annotate(
            "", xy=(x1, 0.0), xytext=(x0, 0.0),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["ink"], lw=1.8, mutation_scale=12),
            zorder=5,
        )

    ax2.scatter([0.0, 1.0], [0.0, 0.0], s=70, facecolor=PALETTE["bg"],
                edgecolor=PALETTE["ink"], linewidth=1.6, zorder=6)
    ax2.scatter([0.5], [0.0], s=95, color=PALETTE["red"], edgecolor=PALETTE["bg"],
                linewidth=1.5, zorder=6)
    ax2.scatter([2/3], [0.0], s=75, color=PALETTE["accent"], edgecolor=PALETTE["bg"],
                linewidth=1.4, zorder=6)

    ax2.text(0.24, 0.145, "鷹適存度較高 → 比例右移", fontsize=8.6, color=PALETTE["ink"], ha="center")
    ax2.text(0.76, -0.175, "鴿適存度較高 → 比例左移", fontsize=8.6, color=PALETTE["ink"], ha="center")
    ax2.axvline(0.5, color=PALETTE["red"], lw=1.0, linestyle=":", alpha=0.65)
    ax2.axvline(2/3, color=PALETTE["accent"], lw=1.0, linestyle=":", alpha=0.65)

    ax2.set_xlim(-0.02, 1.02)
    ax2.set_ylim(-0.22, 0.22)
    ax2.set_xticks([0, 0.2, 0.4, 0.5, 2/3, 0.8, 1.0])
    ax2.set_xticklabels(["0", "0.2", "0.4", "1/2", "2/3", "0.8", "1"])
    ax2.set_xlabel("族群中「鷹」的比例 p", fontsize=10.5)
    ax2.set_ylabel("變化速率 dp/dt", fontsize=10.5)
    ax2.legend(loc="upper right", frameon=True, facecolor=PALETTE["bg"],
               edgecolor=PALETTE["grid"], fontsize=8.5)

    save_figure(fig, OUT_DIR / "fig09-hawk-dove-replicator.png", tight_rect=(0, 0, 1, 0.91))


def fig12_ultimatum_threshold():
    fig, ax = new_figure(
        "最後通牒賽局：不公平厭惡 β 與拒絕門檻 b*(β)",
        "總額 100；效用 U_B = b − β(a − b)，臨界門檻 b*(β) = 100β / (1 + 2β)",
        figsize=(8.6, 4.6),
        y_grid=True,
    )
    beta = np.linspace(0.0, 1.5, 400)
    b_star = 100.0 * beta / (1.0 + 2.0 * beta)

    ax.axhspan(20, 30, color=PALETTE["wash"], alpha=0.95, zorder=0, label="真人實驗典型門檻（20%–30%）")
    ax.axhline(50, color=PALETTE["muted"], lw=1.2, linestyle=":", zorder=1)
    ax.text(1.48, 50.8, "漸近線 50%（平分）", fontsize=8.6, color=PALETTE["muted"], ha="right", va="bottom")

    ax.plot(beta, b_star, color=PALETTE["blue"], lw=2.8, label="拒絕門檻 b*(β)", zorder=3)
    ax.fill_between(beta, 0, b_star, color=PALETTE["red"], alpha=0.06, zorder=1)
    ax.text(1.12, 13.0, "拒絕區：U_B < 0", fontsize=9.2, color=PALETTE["red"], ha="center", fontweight=600)
    ax.text(0.28, 39.0, "接受區：U_B ≥ 0", fontsize=9.2, color=PALETTE["teal"], ha="center", fontweight=600)

    ax.scatter([0.5], [25.0], s=100, color=PALETTE["accent"], edgecolor=PALETTE["bg"],
               linewidth=1.6, zorder=5)
    ax.annotate(
        "β = 0.5 → b* = 25%\n（落在典型區正中央）",
        xy=(0.5, 25.0),
        xytext=(0.74, 14.0),
        fontsize=9.3,
        color=PALETTE["ink"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.4),
    )

    ax.set_xlim(0.0, 1.5)
    ax.set_ylim(0, 56)
    ax.set_xlabel("不公平厭惡係數 β（越在意公平，β 越大）", fontsize=10.5)
    ax.set_ylabel("回應者拒絕門檻 b*（%）", fontsize=10.5)
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"],
              edgecolor=PALETTE["grid"], fontsize=9)
    save_figure(fig, OUT_DIR / "fig12-ultimatum-threshold.png")


def fig17_pigou_poa():
    fig, ax = new_figure(
        "Pigou 自私路由：平均延遲與無政府代價（PoA）",
        "上路固定延遲 1；下路延遲 l(x)=x（線性）vs l(x)=x²（二次），總流量 1",
        figsize=(8.6, 4.7),
        y_grid=True,
    )
    x = np.linspace(0.0, 1.0, 400)
    c_lin = 1.0 - x + x**2
    c_quad = 1.0 - x + x**3

    x_opt_lin, c_opt_lin = 0.5, 0.75
    x_opt_quad = 1.0 / np.sqrt(3.0)
    c_opt_quad = 1.0 - x_opt_quad + x_opt_quad**3

    ax.plot(x, c_lin, color=PALETTE["blue"], lw=2.6, label="線性擁塞：C(x) = 1 − x + x²", zorder=3)
    ax.plot(x, c_quad, color=PALETTE["accent"], lw=2.6, linestyle="--",
            label="二次擁塞：C(x) = 1 − x + x³", zorder=3)

    ax.scatter([x_opt_lin, 1.0], [c_opt_lin, 1.0], s=88, color=PALETTE["blue"],
               edgecolor=PALETTE["bg"], linewidth=1.5, zorder=5)
    ax.scatter([x_opt_quad, 1.0], [c_opt_quad, 1.0], s=88, color=PALETTE["accent"],
               edgecolor=PALETTE["bg"], linewidth=1.5, zorder=5)

    ax.annotate(
        "線性社會最優\nx*=0.5, C=0.75\nPoA = 4/3 ≈ 1.33",
        xy=(x_opt_lin, c_opt_lin),
        xytext=(0.31, 0.90),
        fontsize=8.9,
        color=PALETTE["blue"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.3),
    )
    ax.annotate(
        "二次社會最優\nx*≈0.58, C≈0.62\nPoA ≈ 1.63",
        xy=(x_opt_quad, c_opt_quad),
        xytext=(0.74, 0.535),
        fontsize=8.9,
        color=PALETTE["accent"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.3),
    )
    ax.annotate(
        "自私均衡 (x=1)\n平均延遲皆為 1.0",
        xy=(1.0, 1.0),
        xytext=(0.68, 1.035),
        fontsize=9.1,
        color=PALETTE["ink"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.28", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"]),
        arrowprops=dict(arrowstyle="->", color=PALETTE["ink"], lw=1.3),
    )

    ax.set_xlim(-0.02, 1.04)
    ax.set_ylim(0.50, 1.13)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel("走下路的流量比例 x", fontsize=10.5)
    ax.set_ylabel("全體平均延遲 C(x)", fontsize=10.5)
    ax.legend(loc="lower left", bbox_to_anchor=(0.01, 0.02), frameon=True,
              facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9)
    save_figure(fig, OUT_DIR / "fig17-pigou-poa.png")


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    fig05_mixed_br()
    fig07_repeated_delta()
    fig09_hawk_dove_replicator()
    fig12_ultimatum_threshold()
    fig17_pigou_poa()
    print("Generated 5 figures in", OUT_DIR)


if __name__ == "__main__":
    main()
