"""Generate editorial Matplotlib figures for 《等待的數學》 (books/queueing).

Uses shared editorial styling and strict glyph checking from tools/md-reader/plot_style.py.
All formulas and benchmark numbers match chapters 08, 09, 12, 15, 16, and 17.
"""

import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = ROOT / "book-src/figures"


def fig08_rho_hockey_stick():
    rho = np.linspace(0.0, 0.955, 400)
    ratio = 1.0 / (1.0 - rho)

    fig, ax = new_figure(
        "使用率越高，延遲越陡：M/M/1 的 hockey stick 曲線",
        "E[T] / E[S] = 1 / (1 - ρ)；基準 E[S] = 100 ms 時，右端 0.99 處達 100x (10 s)",
        figsize=(8.6, 4.7),
    )

    ax.axvspan(0.8, 0.96, color=PALETTE["wash"], alpha=0.85, zorder=0)
    ax.plot(rho, ratio, color=PALETTE["blue"], lw=2.6, zorder=3, label="1 / (1 - ρ)")
    ax.axvline(0.8, color=PALETTE["accent"], ls="--", lw=1.2, zorder=2)

    ladder = [
        (0.50, 2.0, "0.50 -> 2x\n(0.2 s)", (0.50, 3.9), "center"),
        (0.80, 5.0, "0.80 -> 5x\n(0.5 s)", (0.72, 5.4), "right"),
        (0.90, 10.0, "0.90 -> 10x\n(1.0 s)", (0.77, 10.6), "right"),
        (0.95, 20.0, "0.95 -> 20x\n(2.0 s)", (0.77, 18.8), "right"),
    ]
    for x, y, txt, xytext, ha in ladder:
        ax.scatter([x], [y], color=PALETTE["accent"], s=42, zorder=5)
        ax.annotate(
            txt.replace("->", "→"),
            xy=(x, y),
            xytext=xytext,
            textcoords="data",
            fontsize=8.8,
            color=PALETTE["ink"],
            ha=ha,
            va="center",
            arrowprops={"arrowstyle": "-", "color": PALETTE["muted"], "lw": 0.9},
        )

    ax.annotate(
        "剩餘容量砍半\n(0.20 → 0.10)\n延遲翻倍",
        xy=(0.85, 7.2),
        xytext=(0.56, 14.5),
        fontsize=9,
        color=PALETTE["red"],
        ha="center",
        bbox={"boxstyle": "round,pad=0.35", "fc": "#ffffff", "ec": PALETTE["red"], "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": PALETTE["red"], "lw": 1.1, "connectionstyle": "arc3,rad=0.15"},
    )

    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 22.5)
    ax.set_xlabel("使用率 ρ = λ / μ", fontsize=10, labelpad=6)
    ax.set_ylabel("正規化平均回應時間 E[T] / E[S]", fontsize=10, labelpad=6)
    ax.text(0.79, 21.1, "ρ = 0.8 警戒區", fontsize=8.5, color=PALETTE["accent"], ha="right")
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 0.9, 1.0])

    return save_figure(fig, OUT_DIR / "fig08-rho-hockey-stick.png")


def fig09_pooling_comparison():
    labels = [
        "(a) 4 x M/M/1\n獨立佇列 (各 λ=8, μ=10)",
        "(b) M/M/4 共用佇列\n(λ=32, c=4, μ=10)",
        "(c) 單台快機 M/M/1\n(λ=32, μ=40)",
    ]
    et_q = np.array([400.0, 74.6, 100.0])
    e_s = np.array([100.0, 100.0, 25.0])
    p_wait = ["P(等待) = 80.0%", "P(等待) = 59.6%", "P(等待) = 80.0%"]
    totals = [500.0, 174.6, 125.0]
    total_labels = ["500 ms", "175 ms", "125 ms"]

    y = np.arange(len(labels))[::-1]
    fig, ax = new_figure(
        "池化三連比：同樣總流量與容量，拓撲決定延遲",
        "總 λ = 32 則/s、總容量 = 40 則/s、ρ = 0.8；E[T] = E[T_Q] (等待) + E[S] (服務)",
        figsize=(8.6, 4.3),
        y_grid=False,
    )
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    bar_h = 0.50
    ax.barh(y, et_q, height=bar_h, color=PALETTE["accent"], label="平均等待 E[T_Q]", zorder=3)
    ax.barh(y, e_s, left=et_q, height=bar_h, color=PALETTE["blue"], label="平均服務 E[S]", zorder=3)

    for yi, q, s, tot, tlbl, pw in zip(y, et_q, e_s, totals, total_labels, p_wait):
        ax.text(q / 2, yi, f"{q:.0f} ms" if q >= 100 else f"{q:.1f} ms", color="#ffffff", fontsize=8.8, ha="center", va="center", fontweight=600)
        if s >= 50:
            ax.text(q + s / 2, yi, f"{s:.0f} ms", color="#ffffff", fontsize=8.8, ha="center", va="center", fontweight=600)
        ax.text(tot + 10, yi + 0.07, f"E[T] = {tlbl}", color=PALETTE["ink"], fontsize=9.5, fontweight=600, va="center")
        ax.text(tot + 10, yi - 0.13, pw, color=PALETTE["muted"], fontsize=8.3, va="center")

    ax.annotate(
        "共用佇列比拆四條：\n總回應 ÷2.9、等待 ÷5.4",
        xy=(175, 1.24),
        xytext=(405, 0.85),
        fontsize=8.8,
        color=PALETTE["teal"],
        ha="center",
        bbox={"boxstyle": "round,pad=0.32", "fc": PALETTE["wash"], "ec": PALETTE["teal"], "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": PALETTE["teal"], "lw": 1.1, "connectionstyle": "arc3,rad=0.18"},
    )

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.2, color=PALETTE["ink"])
    ax.set_xlim(0, 620)
    ax.set_ylim(-0.5, 2.5)
    ax.set_xlabel("時間 (ms)", fontsize=10, labelpad=6)
    ax.legend(loc="lower right", frameon=True, facecolor="#ffffff", edgecolor=PALETTE["grid"], fontsize=8.8)

    return save_figure(fig, OUT_DIR / "fig09-pooling-comparison.png")


def fig12_pk_variance_bill():
    rho = np.linspace(0.0, 0.905, 400)
    e_s = 0.1  # 100 ms

    def pk(r, cs2):
        return (r / (1.0 - r)) * e_s * (1.0 + cs2) / 2.0

    fig, ax = new_figure(
        "變異數的帳單：Pollaczek–Khinchine 平均等待曲線",
        "E[T_Q] = [ρ / (1 - ρ)] × E[S] × (1 + $C_s^2$) / 2；固定 E[S] = 100 ms",
        figsize=(8.6, 4.7),
    )

    series = [
        (10, PALETTE["red"], "$C_s^2 = 10$ (二點 50 / 2,100 ms)", 2.2, (0.77, 2.28), "right"),
        (1, PALETTE["blue"], "$C_s^2 = 1$ (M/M/1 指數)", 0.4, (0.77, 0.65), "right"),
        (0, PALETTE["teal"], "$C_s^2 = 0$ (M/D/1 確定性)", 0.2, (0.818, 0.14), "left"),
    ]
    ax.axvline(0.8, color=PALETTE["muted"], ls="--", lw=1.0, zorder=1)
    for cs2, color, lbl, val80, txt_xy, ha in series:
        y = pk(rho, cs2)
        ax.plot(rho, y, color=color, lw=2.4, label=lbl, zorder=3)
        ax.scatter([0.8], [val80], color=color, s=44, zorder=5)
        ax.annotate(
            f"{val80:.1f} s",
            xy=(0.8, val80),
            xytext=txt_xy,
            fontsize=8.8,
            fontweight=600,
            color=color,
            ha=ha,
            va="center",
            arrowprops={"arrowstyle": "-", "color": color, "lw": 0.9} if cs2 != 10 else None,
        )

    ax.text(0.79, 4.35, "基準 ρ = 0.8\n同均值差 11 倍", fontsize=8.4, color=PALETTE["muted"], ha="right", va="top")
    ax.set_xlim(0, 0.94)
    ax.set_ylim(0, 4.6)
    ax.set_xlabel("使用率 ρ = λ · E[S]", fontsize=10, labelpad=6)
    ax.set_ylabel("平均等待時間 E[T_Q] (s)", fontsize=10, labelpad=6)
    ax.legend(loc="upper left", frameon=True, facecolor="#ffffff", edgecolor=PALETTE["grid"], fontsize=8.9)

    return save_figure(fig, OUT_DIR / "fig12-pk-variance-bill.png")


def fig15_heavy_tail_loglog():
    k = 1.0 / 30.0
    alpha = 1.5
    e_s = 0.1

    t_pareto = np.logspace(np.log10(k), np.log10(20.0), 400)
    ccdf_pareto = (k / t_pareto) ** alpha

    t_exp = np.logspace(np.log10(0.03), np.log10(2.0), 400)
    ccdf_exp = np.exp(-t_exp / e_s)

    fig, ax = new_figure(
        "重尾的指紋：log-log 座標上的 Pareto vs 指數分布",
        "兩條分布同均值 E[S] = 100 ms；Pareto(α = 1.5, k = 33.3 ms) 斜率恆為 -1.5",
        figsize=(8.6, 4.7),
    )

    ax.loglog(t_pareto, ccdf_pareto, color=PALETTE["red"], lw=2.5, label="Pareto (α = 1.5, k = 33.3 ms)", zorder=4)
    ax.loglog(t_exp, ccdf_exp, color=PALETTE["blue"], lw=2.3, ls="--", label="Exponential (E[S] = 100 ms)", zorder=3)

    # Highlight t = 1 s
    p_par_1 = (k / 1.0) ** alpha
    p_exp_1 = math.exp(-1.0 / e_s)
    ax.scatter([1.0, 1.0], [p_par_1, p_exp_1], color=[PALETTE["red"], PALETTE["blue"]], s=42, zorder=5)
    ax.plot([1.0, 1.0], [p_exp_1, p_par_1], color=PALETTE["muted"], lw=1.0, ls=":", zorder=2)
    ax.annotate(
        "t = 1 s：134x 差距\nPareto = 0.00609\nExp = 4.54×10$^{-5}$",
        xy=(1.0, math.sqrt(p_par_1 * p_exp_1)),
        xytext=(0.06, 0.00018),
        fontsize=8.6,
        color=PALETTE["ink"],
        bbox={"boxstyle": "round,pad=0.3", "fc": PALETTE["wash"], "ec": PALETTE["grid"], "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": PALETTE["muted"], "lw": 1.0},
    )

    # Highlight t = 10 s on Pareto
    p_par_10 = (k / 10.0) ** alpha
    ax.scatter([10.0], [p_par_10], color=PALETTE["red"], s=42, zorder=5)
    ax.annotate(
        "t = 10 s：1.92×10$^{-4}$\n(Exp 為 3.72×10$^{-44}$)",
        xy=(10.0, p_par_10),
        xytext=(4.6, 1.2e-5),
        fontsize=8.4,
        color=PALETTE["red"],
        ha="center",
        arrowprops={"arrowstyle": "->", "color": PALETTE["red"], "lw": 1.0},
    )

    ax.text(2.4, 0.012, "斜率 = -α = -1.5\n(直線即重尾指紋)", fontsize=8.4, color=PALETTE["red"], rotation=-15, ha="center")

    ax.set_xlim(0.028, 22)
    ax.set_ylim(1e-6, 1.4)
    ax.set_xlabel("服務時間 t (s，對數刻度)", fontsize=10, labelpad=6)
    ax.set_ylabel("尾機率 P(S > t) (對數刻度)", fontsize=10, labelpad=6)
    ax.legend(loc="upper right", frameon=True, facecolor="#ffffff", edgecolor=PALETTE["grid"], fontsize=8.8)

    return save_figure(fig, OUT_DIR / "fig15-heavy-tail-loglog.png")


def fig16_jackson_retry_cliff():
    p = np.linspace(0.0, 0.244, 400)
    lam0 = 6.0
    mu1, mu2 = 10.0, 8.0
    lam_i = lam0 / (1.0 - p)
    rho1 = lam_i / mu1
    rho2 = lam_i / mu2
    e_n = rho1 / (1.0 - rho1) + rho2 / (1.0 - rho2)
    e_t = e_n / lam0

    fig, ax = new_figure(
        "retry 的真實價格：Jackson 網路的回饋懸崖",
        "λ₀ = 6/s → node1 (μ₁ = 10) → node2 (μ₂ = 8)，以機率 p 回流 node1；臨界 p* = 0.25",
        figsize=(8.6, 4.7),
    )

    ax.axvspan(0.25, 0.285, color=PALETTE["red"], alpha=0.10, zorder=0)
    ax.axvline(0.25, color=PALETTE["red"], ls="--", lw=1.4, zorder=2)
    ax.plot(p, e_t, color=PALETTE["purple"], lw=2.6, zorder=3, label="端到端平均回應時間 E[T]")

    pts = [
        (0.0, 0.75, "p = 0\n0.75 s", (14, 16)),
        (0.10, 1.17, "p = 0.10\n1.17 s", (0, 22)),
        (0.20, 3.00, "p = 0.20 (基準)\n3.00 s (4x)", (-54, 18)),
        (0.22, 4.72, "p = 0.22\n4.72 s", (-52, 16)),
        (0.24, 13.1, "p = 0.24\n13.1 s", (-48, -6)),
    ]
    for px, py, txt, off in pts:
        ax.scatter([px], [py], color=PALETTE["accent"], s=40, zorder=5)
        ax.annotate(
            txt,
            xy=(px, py),
            xytext=off,
            textcoords="offset points",
            fontsize=8.3,
            color=PALETTE["ink"],
            ha="center",
            arrowprops={"arrowstyle": "-", "color": PALETTE["muted"], "lw": 0.85},
        )

    ax.text(0.267, 7.2, "ρ₂ ≥ 1\n不穩定區\n(無穩態解)", fontsize=8.4, color=PALETTE["red"], ha="center", va="center")
    ax.text(0.253, 15.2, "懸崖\np* = 0.25", fontsize=8.4, color=PALETTE["red"], ha="left", va="top", fontweight=600)

    ax.set_xlim(-0.008, 0.285)
    ax.set_ylim(0, 16.0)
    ax.set_xlabel("回流（retry）機率 p", fontsize=10, labelpad=6)
    ax.set_ylabel("端到端平均回應時間 E[T] (s)", fontsize=10, labelpad=6)
    ax.legend(loc="upper left", frameon=True, facecolor="#ffffff", edgecolor=PALETTE["grid"], fontsize=8.8)

    return save_figure(fig, OUT_DIR / "fig16-jackson-retry-cliff.png")


def fig17_mva_bounds():
    d1, d2, z = 0.1, 0.2, 1.0
    n_max = 15
    n1 = n2 = 0.0
    xs = []
    ns = np.arange(1, n_max + 1)
    for n in ns:
        t1 = d1 * (1.0 + n1)
        t2 = d2 * (1.0 + n2)
        x = n / (z + t1 + t2)
        n1 = x * t1
        n2 = x * t2
        xs.append(x)
    xs = np.array(xs)

    n_line = np.linspace(0, n_max, 200)
    bound_slope = n_line / (z + d1 + d2)
    bound_ceil = np.full_like(n_line, 1.0 / max(d1, d2))

    fig, ax = new_figure(
        "封閉網路 MVA：精確吞吐與漸近上界",
        "2 站基準：D₁ = 0.1 s、D₂ = 0.2 s、Z = 1 s；上界 min(N/1.3, 5)，拐點 N* = 6.5",
        figsize=(8.6, 4.7),
    )

    ax.plot(n_line, np.minimum(bound_slope, bound_ceil), color=PALETTE["muted"], lw=1.6, ls="--", label="漸近上界 min(N / 1.3, 5)", zorder=2)
    ax.plot(n_line, bound_ceil, color=PALETTE["muted"], lw=0.9, ls=":", alpha=0.7, zorder=1)
    ax.axvline(6.5, color=PALETTE["accent"], ls=":", lw=1.1, zorder=1)
    ax.plot(ns, xs, color=PALETTE["blue"], lw=2.5, marker="o", markersize=5.5, label="MVA 精確解 X(N)", zorder=4)

    # Gap at N = 6
    x6 = xs[5]
    b6 = 6.0 / 1.3
    ax.plot([6, 6], [x6, b6], color=PALETTE["red"], lw=1.6, zorder=5)
    ax.annotate(
        f"最大差距 18.4%\n({x6:.2f} vs {b6:.2f})",
        xy=(6, (x6 + b6) / 2),
        xytext=(8.3, 3.05),
        fontsize=8.6,
        color=PALETTE["red"],
        ha="left",
        bbox={"boxstyle": "round,pad=0.28", "fc": PALETTE["wash"], "ec": PALETTE["red"], "lw": 0.9},
        arrowprops={"arrowstyle": "->", "color": PALETTE["red"], "lw": 1.0},
    )

    ax.annotate(
        f"N = 12：{xs[11]:.2f}/s\n(差天花板 1.5%)",
        xy=(12, xs[11]),
        xytext=(12.2, 4.10),
        fontsize=8.3,
        color=PALETTE["ink"],
        ha="center",
        arrowprops={"arrowstyle": "-", "color": PALETTE["muted"], "lw": 0.9},
    )

    ax.text(6.65, 0.35, "拐點 N* = 6.5", fontsize=8.5, color=PALETTE["accent"], ha="left")
    ax.text(0.4, 5.14, "瓶頸天花板 1/D_max = 5/s", fontsize=8.3, color=PALETTE["muted"], ha="left")

    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 5.6)
    ax.set_xticks(range(0, 16, 2))
    ax.set_xlabel("並行顧客數 N", fontsize=10, labelpad=6)
    ax.set_ylabel("系統吞吐 X(N) (req/s)", fontsize=10, labelpad=6)
    ax.legend(loc="lower right", frameon=True, facecolor="#ffffff", edgecolor=PALETTE["grid"], fontsize=8.8)

    return save_figure(fig, OUT_DIR / "fig17-mva-bounds.png")


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    builders = [
        fig08_rho_hockey_stick,
        fig09_pooling_comparison,
        fig12_pk_variance_bill,
        fig15_heavy_tail_loglog,
        fig16_jackson_retry_cliff,
        fig17_mva_bounds,
    ]
    for fn in builders:
        out = fn()
        print(f"Saved: {out}")


if __name__ == "__main__":
    main()
