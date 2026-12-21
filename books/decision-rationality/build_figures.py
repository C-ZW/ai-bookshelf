"""Generate editorial Matplotlib figures for 《在不確定中下注》 (decision-rationality)."""

import sys
from pathlib import Path

import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
OUT_DIR = BOOK_DIR / "book-src" / "figures"
sys.path.insert(0, str(BOOK_DIR.parents[1] / "tools" / "md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402


def build_fig03_concave_utility():
    """ch03: Concave utility u(x)=sqrt(x+100) with Jensen chord, EU, CE, and risk premium."""
    x = np.linspace(-100, 225, 500)
    u = np.sqrt(x + 100)

    fig, ax = new_figure(
        "凹效用與 Jensen 弦線：為什麼會拒絕正期望值賭注",
        "u(x) = √(x + 100)，基準財富 W = 100；脊椎賭注 L = (+200, 0.5; −100, 0.5)",
        figsize=(8.8, 4.9),
    )

    # Utility curve
    ax.plot(x, u, color=PALETTE["blue"], lw=2.5, label="效用曲線 u(x) = √(x + 100)", zorder=4)

    # Jensen chord from (-100, 0) to (+200, sqrt(300))
    u_low = 0.0
    u_high = np.sqrt(300.0)
    ax.plot(
        [-100, 200],
        [u_low, u_high],
        color=PALETTE["accent"],
        lw=2.0,
        ls="--",
        label="Jensen 弦線（賭注的期望效用）",
        zorder=3,
    )

    # Key points
    eu = 0.5 * u_low + 0.5 * u_high  # 8.6603
    u_ev = np.sqrt(150.0)  # 12.2474
    u_zero = 10.0
    ce = eu**2 - 100.0  # -25.0

    # Vertical reference guides
    ax.plot([0, 0], [0, u_zero], color=PALETTE["muted"], lw=1.0, ls=":", zorder=2)
    ax.plot([50, 50], [0, u_ev], color=PALETTE["muted"], lw=1.0, ls=":", zorder=2)
    ax.plot([-25, -25], [0, eu], color=PALETTE["teal"], lw=1.1, ls=":", zorder=2)
    # Horizontal line showing CE
    ax.plot([-25, 50], [eu, eu], color=PALETTE["teal"], lw=1.6, ls="-.", zorder=3)

    # Scatter key points
    ax.scatter([-100, 200], [u_low, u_high], color=PALETTE["accent"], s=42, zorder=5)
    ax.scatter([0], [u_zero], color=PALETTE["ink"], s=48, zorder=6)
    ax.scatter([50], [u_ev], color=PALETTE["blue"], s=48, zorder=6)
    ax.scatter([50], [eu], color=PALETTE["accent"], s=52, zorder=6)
    ax.scatter([ce], [eu], color=PALETTE["teal"], s=52, zorder=6)

    # Risk premium bracket
    ax.annotate(
        "",
        xy=(-25, 2.2),
        xytext=(50, 2.2),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["teal"], lw=1.8),
    )
    ax.text(
        12.5,
        2.65,
        "風險溢酬 = 75",
        ha="center",
        va="bottom",
        fontsize=9.5,
        fontweight=600,
        color=PALETTE["teal"],
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.9),
    )

    # Annotations carefully placed to avoid overlap
    ax.annotate(
        "W = 100\nu(0) = 10.00（不賭）",
        xy=(0, u_zero),
        xytext=(-68, 12.6),
        fontsize=9,
        color=PALETTE["ink"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
        bbox=dict(boxstyle="round,pad=0.2", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.88),
    )
    ax.annotate(
        "E[L] = +50\nu(50) = 12.25",
        xy=(50, u_ev),
        xytext=(68, 14.3),
        fontsize=9,
        color=PALETTE["blue"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.0),
    )
    ax.annotate(
        "EU(L) = 8.66 < 10\n（拒絕賭注）",
        xy=(50, eu),
        xytext=(84, 7.1),
        fontsize=9.2,
        fontweight=600,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.1),
    )
    ax.annotate(
        "CE = −25",
        xy=(ce, eu),
        xytext=(-78, 8.9),
        fontsize=9.2,
        fontweight=600,
        color=PALETTE["teal"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.1),
    )
    ax.annotate(
        "輸光 (−100, 0)",
        xy=(-100, u_low),
        xytext=(-106, 4.6),
        fontsize=8.3,
        color=PALETTE["muted"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=0.8),
    )
    ax.text(196, u_high - 1.15, "贏得\n(+200, 17.32)", fontsize=8.3, color=PALETTE["muted"], ha="right", va="top")

    ax.set_xlim(-110, 228)
    ax.set_ylim(-0.3, 19.2)
    ax.set_xlabel("賭注變化量 x（NT$）", fontsize=10.5, labelpad=6)
    ax.set_ylabel("效用 u(x)", fontsize=10.5, labelpad=6)
    ax.set_xticks([-100, -25, 0, 50, 100, 150, 200])
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9.2)
    return save_figure(fig, OUT_DIR / "fig03-concave-utility.png")


def build_fig06_prior_washout():
    """ch06: Prior washout under 0..15 consecutive heads (fair=0.5 vs biased=0.9)."""
    n = np.arange(0, 16)
    priors = [
        (0.50, "先驗 P(公正) = 0.50（沒主見）", PALETTE["teal"], "-"),
        (0.90, "先驗 P(公正) = 0.90（偏向公正）", PALETTE["blue"], "-"),
        (0.99, "先驗 P(公正) = 0.99（死忠公正）", PALETTE["accent"], "-"),
    ]

    fig, ax = new_figure(
        "先驗沖淡：起點天差地別，連續正面證據最終推向同一邊",
        "比較公正硬幣 P(H) = 0.5 與灌鉛硬幣 P(H) = 0.9；連續出現 n 次正面的後驗 P(公正 | n 次正面)",
        figsize=(8.8, 4.7),
    )

    for p0, label, color, ls in priors:
        num = p0 * (0.5**n)
        den = num + (1.0 - p0) * (0.9**n)
        post = num / den
        ax.plot(n, post, color=color, lw=2.3, ls=ls, marker="o", markersize=4.5, label=label, zorder=4)

    # Highlight n = 10
    ax.axvline(10, color=PALETTE["muted"], lw=1.1, ls="--", zorder=2)
    ax.text(10.18, 0.94, "n = 10 次連續正面", fontsize=8.8, color=PALETTE["muted"], va="top")

    p10 = {}
    for p0 in (0.50, 0.90, 0.99):
        num = p0 * (0.5**10)
        p10[p0] = num / (num + (1.0 - p0) * (0.9**10))

    ax.annotate(
        f"0.217",
        xy=(10, p10[0.99]),
        xytext=(10.55, p10[0.99] + 0.08),
        fontsize=9,
        fontweight=600,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=0.9),
    )
    ax.annotate(
        f"0.025",
        xy=(10, p10[0.90]),
        xytext=(11.3, 0.135),
        fontsize=8.8,
        fontweight=600,
        color=PALETTE["blue"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=0.9),
    )
    ax.annotate(
        f"0.003",
        xy=(10, p10[0.50]),
        xytext=(8.2, 0.115),
        fontsize=8.8,
        fontweight=600,
        color=PALETTE["teal"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=0.9),
    )
    ax.text(14.95, 0.095, "n = 15 時皆降至 < 0.015", ha="right", fontsize=8.8, color=PALETTE["muted"])

    ax.set_xlim(-0.3, 15.4)
    ax.set_ylim(-0.04, 1.05)
    ax.set_xticks(n)
    ax.set_xlabel("連續正面次數 n", fontsize=10.5, labelpad=6)
    ax.set_ylabel("後驗機率 P(公正 | n 次正面)", fontsize=10.5, labelpad=6)
    ax.legend(loc="upper right", bbox_to_anchor=(0.99, 0.84), frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.9)
    return save_figure(fig, OUT_DIR / "fig06-prior-washout.png")


def build_fig07_evsi_evpi():
    """ch07: EVSI and EVPI as a function of missed-disease cost u(no treat, sick)."""
    p_sick = 1.0 / 6.0
    p_h = 5.0 / 6.0
    sens, fpr = 0.99, 0.05
    fnr, tnr = 0.01, 0.95

    costs = np.linspace(0, 200, 600)
    evsi_vals = np.zeros_like(costs)
    evpi_vals = np.zeros_like(costs)

    for i, c in enumerate(costs):
        eu_no_info = max(p_sick * (-10) + p_h * (-20), p_sick * (-c))
        evpi_vals[i] = (p_sick * max(-10, -c) + p_h * 0.0) - eu_no_info

        p_pos = p_sick * sens + p_h * fpr
        ps_pos = (p_sick * sens) / p_pos
        ph_pos = (p_h * fpr) / p_pos
        eu_pos = max(ps_pos * (-10) + ph_pos * (-20), ps_pos * (-c))

        p_neg = p_sick * fnr + p_h * tnr
        ps_neg = (p_sick * fnr) / p_neg
        ph_neg = (p_h * tnr) / p_neg
        eu_neg = max(ps_neg * (-10) + ph_neg * (-20), ps_neg * (-c))

        evsi_vals[i] = (p_pos * eu_pos + p_neg * eu_neg) - eu_no_info

    # Find exact boundary where EVSI > 0
    zero_mask = evsi_vals <= 1e-6
    zero_end = costs[zero_mask][-1]

    fig, ax = new_figure(
        "資訊的價值取決於效用結構：EVSI 與 EVPI 隨漏診代價變化",
        "脊椎醫療檢查（第一次陽性後驗 16.7%，敏感度 99%、偽陽率 5%）；其餘效用固定：治病 −10、誤治健康 −20、不治健康 0",
        figsize=(8.8, 4.8),
    )

    # Shaded EVSI = 0 zone
    ax.axvspan(0, zero_end, color=PALETTE["wash"], alpha=0.95, zorder=1)
    ax.axvline(zero_end, color=PALETTE["muted"], lw=0.9, ls=":", zorder=2)

    ax.plot(costs, evpi_vals, color=PALETTE["blue"], lw=2.2, ls="--", label="EVPI（完全資訊上限）", zorder=3)
    ax.plot(costs, evsi_vals, color=PALETTE["accent"], lw=2.5, label="EVSI（第二次獨立檢查）", zorder=4)

    # Mark -15 and -100
    ax.scatter([15], [0.0], color=PALETTE["teal"], s=52, zorder=6)
    ax.annotate(
        "漏診 = −15\nEVSI = 0（不翻轉行動）",
        xy=(15, 0.0),
        xytext=(38, 1.15),
        fontsize=9.0,
        fontweight=600,
        color=PALETTE["teal"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.1),
    )
    ax.text(zero_end / 2, 16.0, "零價值區\n(行動不變)", ha="center", va="top", fontsize=8.4, color=PALETTE["muted"])

    c100_evsi = float(np.interp(100, costs, evsi_vals))
    c100_evpi = float(np.interp(100, costs, evpi_vals))
    ax.axvline(100, color=PALETTE["muted"], lw=1.0, ls=":", zorder=2)
    ax.scatter([100], [c100_evpi], color=PALETTE["blue"], s=48, zorder=6)
    ax.scatter([100], [c100_evsi], color=PALETTE["accent"], s=48, zorder=6)

    ax.annotate(
        f"EVPI = {c100_evpi:.2f}",
        xy=(100, c100_evpi),
        xytext=(106, 17.6),
        fontsize=9.1,
        fontweight=600,
        color=PALETTE["blue"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.0),
    )
    ax.annotate(
        f"漏診 = −100\nEVSI = {c100_evsi:.2f}",
        xy=(100, c100_evsi),
        xytext=(112, 10.6),
        fontsize=9.1,
        fontweight=600,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
    )

    ax.set_xlim(0, 202)
    ax.set_ylim(-0.9, 19.8)
    ticks = [0, 15, 50, 100, 150, 200]
    ax.set_xticks(ticks)
    ax.set_xticklabels(["0" if t == 0 else f"−{t}" for t in ticks])
    ax.set_xlabel("漏診代價 u(不治療, 病)", fontsize=10.5, labelpad=6)
    ax.set_ylabel("資訊價值（效用單位）", fontsize=10.5, labelpad=6)
    ax.legend(loc="upper left", bbox_to_anchor=(0.09, 0.98), frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9.1)
    return save_figure(fig, OUT_DIR / "fig07-evsi-evpi.png")


def build_fig09_prospect_theory():
    """ch09: Two-panel prospect theory figure (S-shaped value function & inverted-S weighting)."""
    alpha = 0.88
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.7), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)

    fig.suptitle(
        "展望理論兩大核心函數：S 型價值函數與倒 S 機率權重",
        x=0.03,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )

    # Left panel: S-shaped value function
    x_pos = np.linspace(0, 225, 250)
    x_neg = np.linspace(-135, 0, 250)
    v_pos = x_pos**alpha
    v_neg_225 = -2.25 * ((-x_neg) ** alpha)
    v_neg_131 = -1.31 * ((-x_neg) ** alpha)

    ax1.axhline(0, color=PALETTE["muted"], lw=1.0, zorder=2)
    ax1.axvline(0, color=PALETTE["muted"], lw=1.0, zorder=2)
    ax1.plot(x_pos, v_pos, color=PALETTE["blue"], lw=2.3, zorder=4)
    ax1.plot(x_neg, v_neg_225, color=PALETTE["red"], lw=2.3, label="λ = 2.25（TK1992 中位估計）", zorder=4)
    ax1.plot(x_neg, v_neg_131, color=PALETTE["teal"], lw=2.1, ls="--", label="λ = 1.31（Walasek 2024）", zorder=3)

    vp200 = 200**alpha  # 105.9
    vn100_225 = -2.25 * (100**alpha)  # -129.5
    vn100_131 = -1.31 * (100**alpha)  # -75.4
    ax1.scatter([200], [vp200], color=PALETTE["blue"], s=42, zorder=6)
    ax1.scatter([-100], [vn100_225], color=PALETTE["red"], s=42, zorder=6)
    ax1.scatter([-100], [vn100_131], color=PALETTE["teal"], s=42, zorder=6)

    ax1.annotate(
        "+200 → +105.9",
        xy=(200, vp200),
        xytext=(92, 122),
        fontsize=8.6,
        fontweight=600,
        color=PALETTE["blue"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=0.9),
    )
    ax1.annotate(
        "−100 → −75.4\n(λ = 1.31)",
        xy=(-100, vn100_131),
        xytext=(-130, -32),
        fontsize=8.3,
        fontweight=600,
        color=PALETTE["teal"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=0.9),
    )
    ax1.annotate(
        "−100 → −129.5\n(λ = 2.25)",
        xy=(-100, vn100_225),
        xytext=(-68, -149),
        fontsize=8.3,
        fontweight=600,
        color=PALETTE["red"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=0.9),
    )
    ax1.set_title("價值函數 v(x)，α = β = 0.88（非物理常數）", loc="left", fontsize=9.8, color=PALETTE["muted"], pad=8)
    ax1.set_xlabel("相對參考點的得失 x", fontsize=10, labelpad=5)
    ax1.set_ylabel("主觀價值 v(x)", fontsize=10, labelpad=5)
    ax1.set_xlim(-140, 232)
    ax1.set_ylim(-162, 146)
    ax1.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.3)

    # Right panel: Probability weighting w(p)
    p = np.linspace(0.0, 1.0, 400)
    def weight(prob, g):
        pg = np.power(prob, g)
        qg = np.power(1.0 - prob, g)
        return pg / np.power(pg + qg, 1.0 / g)

    wg = weight(p, 0.61)
    wd = weight(p, 0.69)

    ax2.plot([0, 1], [0, 1], color=PALETTE["muted"], lw=1.3, ls=":", label="線性基準 w(p) = p", zorder=2)
    ax2.plot(p, wg, color=PALETTE["accent"], lw=2.3, label="得域 γ = 0.61（TK1992）", zorder=4)
    ax2.plot(p, wd, color=PALETTE["purple"], lw=1.9, ls="--", label="失域 δ = 0.69（TK1992）", zorder=3)

    w01 = float(weight(0.01, 0.61))
    w90 = float(weight(0.90, 0.61))
    ax2.scatter([0.01, 0.90], [w01, w90], color=PALETTE["accent"], s=40, zorder=6)
    ax2.annotate(
        "p = 0.01\nw ≈ 0.055\n（高估 > 5×）",
        xy=(0.01, w01),
        xytext=(0.05, 0.43),
        fontsize=8.3,
        color=PALETTE["accent"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=0.9),
    )
    ax2.annotate(
        "p = 0.90\nw ≈ 0.712\n（低估）",
        xy=(0.90, w90),
        xytext=(0.68, 0.21),
        fontsize=8.3,
        color=PALETTE["accent"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=0.9),
    )
    ax2.set_title("倒 S 機率權重函數 w(p)", loc="left", fontsize=9.8, color=PALETTE["muted"], pad=8)
    ax2.set_xlabel("客觀機率 p", fontsize=10, labelpad=5)
    ax2.set_ylabel("決策權重 w(p)", fontsize=10, labelpad=5)
    ax2.set_xlim(-0.02, 1.02)
    ax2.set_ylim(-0.02, 1.03)
    ax2.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.3)

    return save_figure(fig, OUT_DIR / "fig09-prospect-theory.png", tight_rect=(0, 0, 1, 0.91))


def build_fig09_lambda_sensitivity():
    """ch09: Linear sensitivity of V(L) to loss aversion lambda for the spine gamble."""
    lam = np.linspace(1.0, 2.6, 300)
    vp = 200**0.88  # 105.90
    vn_base = 100**0.88  # 57.54
    vl = 0.5 * vp - 0.5 * lam * vn_base
    lam_crit = vp / vn_base  # 1.8404

    fig, ax = new_figure(
        "脊椎賭注對損失趨避 λ 的敏感度：換一個估計值就翻盤",
        "L = (+200, 0.5; −100, 0.5)，α = β = 0.88、w(p) = p 簡化；V(L) = 0.5·200^0.88 − 0.5·λ·100^0.88",
        figsize=(8.6, 4.5),
    )

    ax.axhspan(0, 30, color="#eef5f3", alpha=0.85, zorder=0)
    ax.axhspan(-28, 0, color="#fbefec", alpha=0.8, zorder=0)
    ax.axhline(0, color=PALETTE["ink"], lw=1.2, zorder=2)

    ax.plot(lam, vl, color=PALETTE["blue"], lw=2.5, zorder=4)

    pts = [
        (1.31, 0.5 * vp - 0.5 * 1.31 * vn_base, PALETTE["teal"], "λ = 1.31\nV(L) ≈ +15.3\n（Walasek 2024）", (1.31, 15.3), (1.16, 2.2)),
        (lam_crit, 0.0, PALETTE["accent"], "臨界 λ ≈ 1.84\nV(L) = 0", (lam_crit, 0.0), (1.84, 11.5)),
        (2.25, 0.5 * vp - 0.5 * 2.25 * vn_base, PALETTE["red"], "λ = 2.25\nV(L) ≈ −11.8\n（TK1992）", (2.25, -11.8), (2.26, 2.5)),
    ]
    for x0, y0, c, label, _, text_xy in pts:
        ax.scatter([x0], [y0], color=c, s=58, zorder=6)
        ax.annotate(
            label,
            xy=(x0, y0),
            xytext=text_xy,
            fontsize=8.9,
            fontweight=600,
            color=c,
            ha="center",
            arrowprops=dict(arrowstyle="->", color=c, lw=1.0),
        )

    ax.text(2.56, 24.5, "V(L) > 0：接受賭注", ha="right", va="top", fontsize=9.2, fontweight=600, color=PALETTE["teal"])
    ax.text(1.04, -22.5, "V(L) < 0：拒絕賭注", ha="left", va="bottom", fontsize=9.2, fontweight=600, color=PALETTE["red"])

    ax.set_xlim(0.98, 2.62)
    ax.set_ylim(-25, 27)
    ax.set_xlabel("損失趨避係數 λ", fontsize=10.5, labelpad=6)
    ax.set_ylabel("展望價值 V(L)", fontsize=10.5, labelpad=6)
    return save_figure(fig, OUT_DIR / "fig09-lambda-sensitivity.png")


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    outputs = [
        build_fig03_concave_utility(),
        build_fig06_prior_washout(),
        build_fig07_evsi_evpi(),
        build_fig09_prospect_theory(),
        build_fig09_lambda_sensitivity(),
    ]
    for p in outputs:
        print(f"Saved: {p}")


if __name__ == "__main__":
    main()
