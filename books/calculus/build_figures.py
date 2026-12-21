"""Generate editorial figures for《馴服無限》into book-src/figures/."""

import math
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

FIG_DIR = Path(__file__).parent / "book-src/figures"


def make_fig04_secant_tangent():
    """ch04: Secant lines on y = x^2 at A(3, 9) converging to tangent slope 6."""
    fig, ax = new_figure(
        "割線收斂到切線：y = $x^2$ 在 x = 3",
        "固定 A(3, 9)，當 h 縮小，割線斜率 6 + h 沿著 7 → 6.5 → 6.1 逼近切線斜率 f'(3) = 6",
        figsize=(8.6, 4.9),
    )

    x = np.linspace(1.4, 4.35, 300)
    ax.plot(x, x**2, color=PALETTE["ink"], lw=2.3, label="$y = x^2$", zorder=3)

    x0, y0 = 3.0, 9.0
    xs_line = np.linspace(1.5, 4.3, 100)

    secants = [
        (1.0, PALETTE["purple"], "--", 1.35, "割線 h = 1（斜率 7.0）"),
        (0.5, PALETTE["teal"], "-.", 1.5, "割線 h = 0.5（斜率 6.5）"),
        (0.1, PALETTE["blue"], ":", 1.8, "割線 h = 0.1（斜率 6.1）"),
    ]
    for h, color, ls, lw, label in secants:
        slope = 6.0 + h
        ax.plot(xs_line, y0 + slope * (xs_line - x0), color=color, ls=ls, lw=lw, label=label, zorder=2)
        ax.scatter([x0 + h], [(x0 + h) ** 2], color=color, s=36, zorder=5, edgecolor=PALETTE["bg"], linewidth=0.8)

    # Tangent line y = 6x - 9
    ax.plot(xs_line, y0 + 6.0 * (xs_line - x0), color=PALETTE["accent"], lw=2.2, label="切線 h → 0（斜率 6）", zorder=4)

    # Anchor point A(3, 9)
    ax.scatter([x0], [y0], color=PALETTE["accent"], s=65, zorder=6, edgecolor=PALETTE["bg"], linewidth=1.2)
    ax.annotate(
        "A (3, 9)",
        xy=(x0, y0),
        xytext=(2.32, 10.6),
        fontsize=9.5,
        fontweight=600,
        color=PALETTE["ink"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )

    # Label B for h = 1
    ax.annotate(
        "B (4, 16)",
        xy=(4.0, 16.0),
        xytext=(3.42, 17.1),
        fontsize=9,
        color=PALETTE["purple"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["purple"], lw=0.9),
    )

    # Guide lines for h=1 step
    ax.plot([3.0, 4.0], [9.0, 9.0], color=PALETTE["grid"], ls="--", lw=1.0, zorder=1)
    ax.plot([4.0, 4.0], [9.0, 16.0], color=PALETTE["grid"], ls="--", lw=1.0, zorder=1)
    ax.text(3.5, 8.2, "h = 1", fontsize=8.5, color=PALETTE["muted"], ha="center")
    ax.text(4.06, 12.5, r"$\Delta y = 7$", fontsize=8.5, color=PALETTE["muted"], va="center")

    ax.set_xlim(1.5, 4.35)
    ax.set_ylim(1.5, 19.2)
    ax.set_xlabel("x", fontsize=10)
    ax.set_ylabel("y", fontsize=10)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.8)

    return save_figure(fig, FIG_DIR / "fig04-secant-tangent.png", tight_rect=(0, 0, 1, 0.90))


def make_fig07_riemann_sum():
    """ch07: Three-panel Right Riemann sums for y = x^2 on [0, 1], n = 4, 16, 64."""
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 4.25), dpi=220, sharey=True)
    fig.patch.set_facecolor(PALETTE["bg"])

    fig.suptitle(
        "右黎曼和逼近真實面積：$\\int_0^1 x^2\\,dx = 1/3 \\approx 0.33333$",
        x=0.04,
        y=0.955,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.84,
        "以右端點為高（$R_n$）；誤差 = $1/(2n) + 1/(6n^2)$，切片越密、超出曲線的橘色面積越薄",
        fontsize=9.5,
        color=PALETTE["muted"],
    )

    xs = np.linspace(0, 1, 300)
    ys = xs**2

    for ax, n in zip(axes, [4, 16, 64]):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)

        dx = 1.0 / n
        r_sum = 0.0
        for k in range(1, n + 1):
            x_left = (k - 1) * dx
            x_right = k * dx
            h = x_right**2
            r_sum += h * dx
            edge_lw = 0.8 if n <= 16 else 0.25
            rect = Rectangle(
                (x_left, 0),
                dx,
                h,
                facecolor=PALETTE["accent"],
                alpha=0.22,
                edgecolor=PALETTE["accent"],
                linewidth=edge_lw,
                zorder=2,
            )
            ax.add_patch(rect)

        ax.fill_between(xs, ys, 0, color=PALETTE["blue"], alpha=0.14, zorder=1)
        ax.plot(xs, ys, color=PALETTE["blue"], lw=2.0, zorder=3)

        err = r_sum - (1.0 / 3.0)
        ax.set_title(f"n = {n}", fontsize=10.5, fontweight=600, color=PALETTE["ink"], pad=6)
        ax.text(
            0.04,
            0.91,
            f"$R_{{{n}}} = {r_sum:.5f}$\n誤差 $+{err:.5f}$",
            transform=ax.transAxes,
            fontsize=8.3,
            va="top",
            color=PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.28", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.8),
        )
        ax.set_xlim(0, 1.02)
        ax.set_ylim(0, 1.08)
        ax.set_xticks([0, 0.5, 1])
        ax.set_xlabel("x", fontsize=9.5)

    axes[0].set_ylabel("y", fontsize=9.5)

    return save_figure(fig, FIG_DIR / "fig07-riemann-sum.png", tight_rect=(0, 0, 1, 0.80))


def _taylor_sin(x, max_deg):
    s = np.zeros_like(x, dtype=float)
    for k in range((max_deg - 1) // 2 + 1):
        p = 2 * k + 1
        s += ((-1) ** k) * (x**p) / math.factorial(p)
    return s


def make_fig09_taylor_sin():
    """ch09: Taylor polynomial approximations P_1, P_3, P_5, P_7 to sin(x)."""
    fig, ax = new_figure(
        "泰勒多項式逼近 sin(x)：項數越多，貼合範圍越寬",
        "在 x = 0 展開；每多一項奇數冪，近似曲線就從原點向外多貼合一段",
        figsize=(8.6, 4.7),
    )

    x = np.linspace(-2 * np.pi, 2 * np.pi, 500)
    y_true = np.sin(x)

    # Highlight fdlibm range-reduction window [-pi/4, pi/4]
    ax.axvspan(-np.pi / 4, np.pi / 4, color=PALETTE["wash"], zorder=0, label=r"範圍縮減區間 $[-\pi/4, \pi/4]$")

    ax.axhline(0, color=PALETTE["grid"], lw=0.9, zorder=1)
    ax.axvline(0, color=PALETTE["grid"], lw=0.9, zorder=1)

    ax.plot(x, y_true, color=PALETTE["ink"], lw=2.6, label="sin(x)", zorder=4)

    styles = [
        (1, PALETTE["red"], "--", 1.5, r"$P_1(x) = x$"),
        (3, PALETTE["purple"], "-.", 1.6, r"$P_3(x) = x - x^3/3!$"),
        (5, PALETTE["teal"], "--", 1.7, r"$P_5(x)$（到 $x^5/5!$）"),
        (7, PALETTE["blue"], "-", 1.9, r"$P_7(x)$（到 $x^7/7!$）"),
    ]
    for deg, color, ls, lw, label in styles:
        ax.plot(x, _taylor_sin(x, deg), color=color, ls=ls, lw=lw, label=label, zorder=3)

    # Mark x = 0.5 worked example from ch09
    ax.scatter([0.5], [math.sin(0.5)], color=PALETTE["accent"], s=45, zorder=6, edgecolor=PALETTE["bg"], lw=0.9)
    ax.annotate(
        "x = 0.5\n(誤差 $5.4 \\times 10^{-9}$ at $P_7$)",
        xy=(0.5, math.sin(0.5)),
        xytext=(1.15, -1.55),
        fontsize=8.3,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=0.9),
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], lw=0.8),
    )

    ax.set_xlim(-2 * np.pi, 2 * np.pi)
    ax.set_ylim(-2.15, 2.15)
    ax.set_xticks([-2 * np.pi, -np.pi, -np.pi / 4, 0, np.pi / 4, np.pi, 2 * np.pi])
    ax.set_xticklabels([r"$-2\pi$", r"$-\pi$", r"$-\pi/4$", "0", r"$\pi/4$", r"$\pi$", r"$2\pi$"], fontsize=9)
    ax.set_xlabel("x（弧度）", fontsize=10)
    ax.set_ylabel("y", fontsize=10)
    ax.legend(
        loc="upper left",
        ncol=2,
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=8.3,
    )

    return save_figure(fig, FIG_DIR / "fig09-taylor-sin.png", tight_rect=(0, 0, 1, 0.90))


def _square_fourier(x, n_terms):
    s = np.zeros_like(x, dtype=float)
    for j in range(n_terms):
        k = 2 * j + 1
        s += np.sin(k * x) / k
    return (4.0 / np.pi) * s


def make_fig11_fourier_gibbs():
    """ch11: Square-wave Fourier partial sums (N = 1, 5, 25) and the ~8.95% Gibbs overshoot."""
    fig, ax = new_figure(
        "方波的傅立葉部分和與 Gibbs 過衝（約 8.95%）",
        r"跳躍高度為 2（−1 到 +1）；$S_N$ 取前 N 個奇次諧波，項數增加只讓耳朵變窄、不變矮",
        figsize=(8.6, 4.7),
    )

    x = np.linspace(0, 2 * np.pi, 2000)
    sq = np.where((x > 0) & (x < np.pi), 1.0, np.where(x > np.pi, -1.0, 0.0))

    ax.plot(x, sq, color=PALETTE["ink"], lw=1.4, ls="--", alpha=0.65, label="目標方波（±1）", zorder=1)
    ax.plot(x, _square_fourier(x, 1), color=PALETTE["muted"], lw=1.5, ls=":", label="N = 1（僅 sin x）", zorder=2)
    ax.plot(x, _square_fourier(x, 5), color=PALETTE["teal"], lw=1.6, label="N = 5（到 sin 9x/9）", zorder=3)
    y25 = _square_fourier(x, 25)
    ax.plot(x, y25, color=PALETTE["blue"], lw=1.9, label="N = 25（到 sin 49x/49）", zorder=4)

    # Gibbs limit horizontal guide
    gibbs_peak = 1.17898
    ax.axhline(gibbs_peak, color=PALETTE["accent"], lw=1.0, ls="--", alpha=0.75, zorder=2)

    # Find first peak of N=25 near x=0+
    mask = (x > 0.01) & (x < 0.35)
    idx_peak = np.argmax(y25[mask])
    xp = x[mask][idx_peak]
    yp = y25[mask][idx_peak]
    ax.scatter([xp], [yp], color=PALETTE["accent"], s=42, zorder=6, edgecolor=PALETTE["bg"], lw=0.8)

    ax.annotate(
        "Gibbs 過衝極限 ≈ 1.1790\n(+0.1790 / 2 ≈ 8.95%)",
        xy=(xp, yp),
        xytext=(0.45, 1.38),
        fontsize=8.6,
        color=PALETTE["accent"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.1),
        bbox=dict(boxstyle="round,pad=0.28", facecolor=PALETTE["wash"], edgecolor=PALETTE["accent"], lw=0.8),
    )

    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-1.42, 1.78)
    ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"], fontsize=9.5)
    ax.set_xlabel("x（一個週期）", fontsize=10)
    ax.set_ylabel("y", fontsize=10)
    ax.legend(
        loc="upper right",
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=8.5,
    )

    return save_figure(fig, FIG_DIR / "fig11-fourier-gibbs.png", tight_rect=(0, 0, 1, 0.90))


def _phi(x):
    return np.exp(-0.5 * x**2) / np.sqrt(2.0 * np.pi)


def make_fig15_quadrature_error():
    """ch15: Log-log quadrature error vs step size h on integral_0^1 phi(x) dx."""
    # Exact value of integral_0^1 phi(x) dx = 0.5 * erf(1 / sqrt(2))
    exact = 0.5 * math.erf(1.0 / math.sqrt(2.0))

    ns = np.array([2, 4, 8, 16, 32, 64, 128, 256, 512])
    hs = 1.0 / ns

    err_left = []
    err_mid = []
    err_trap = []
    err_simp = []

    for n in ns:
        h = 1.0 / n
        x_nodes = np.linspace(0.0, 1.0, n + 1)
        y_nodes = _phi(x_nodes)

        left_val = h * np.sum(y_nodes[:-1])
        x_mids = x_nodes[:-1] + 0.5 * h
        mid_val = h * np.sum(_phi(x_mids))
        trap_val = h * (0.5 * y_nodes[0] + np.sum(y_nodes[1:-1]) + 0.5 * y_nodes[-1])
        # Composite Simpson's rule (n is even)
        simp_val = (h / 3.0) * (
            y_nodes[0] + y_nodes[-1] + 4.0 * np.sum(y_nodes[1:-1:2]) + 2.0 * np.sum(y_nodes[2:-2:2])
        )

        err_left.append(abs(left_val - exact))
        err_mid.append(abs(mid_val - exact))
        err_trap.append(abs(trap_val - exact))
        err_simp.append(abs(simp_val - exact))

    fig, ax = new_figure(
        r"數值積分誤差對步長 h（log-log）：$\int_0^1 \varphi(x)\,dx$",
        "雙對數座標下斜率即收斂階數；左矩形 $O(h)$、中點與梯形 $O(h^2)$、辛普森 $O(h^4)$",
        figsize=(8.6, 4.8),
    )

    ax.loglog(hs, err_left, marker="s", ms=5.0, lw=1.8, color=PALETTE["muted"], label="左矩形法 $O(h)$")
    ax.loglog(hs, err_trap, marker="^", ms=5.5, lw=1.9, color=PALETTE["accent"], label="梯形法 $O(h^2)$")
    ax.loglog(hs, err_mid, marker="o", ms=5.0, lw=1.9, color=PALETTE["teal"], label="中點法 $O(h^2)$")
    ax.loglog(hs, err_simp, marker="D", ms=5.0, lw=2.1, color=PALETTE["blue"], label="辛普森法 $O(h^4)$")

    # Reference slope labels positioned cleanly off the curves (no overlap)
    ax.text(
        4.2e-2, 9.0e-3, "斜率 1：$O(h)$", fontsize=8.6, color=PALETTE["muted"],
        ha="center", va="bottom",
        bbox=dict(boxstyle="round,pad=0.18", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.85),
    )
    ax.text(
        4.5e-2, 3.0e-6, "斜率 2：$O(h^2)$", fontsize=8.6, color=PALETTE["teal"],
        ha="center", va="top",
        bbox=dict(boxstyle="round,pad=0.18", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.85),
    )
    ax.text(
        6.5e-2, 2.0e-9, "斜率 4：$O(h^4)$", fontsize=8.6, color=PALETTE["blue"],
        ha="center", va="top",
        bbox=dict(boxstyle="round,pad=0.18", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.85),
    )

    ax.grid(True, which="major", color=PALETTE["grid"], lw=0.9, zorder=0)
    ax.set_xlabel("步長 h = 1/n", fontsize=10)
    ax.set_ylabel("絕對誤差 $|I_{approx} - I_{exact}|$", fontsize=10)
    ax.set_ylim(1e-14, 2e-1)
    ax.legend(
        loc="upper left",
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=8.8,
    )

    return save_figure(fig, FIG_DIR / "fig15-quadrature-error.png", tight_rect=(0, 0, 1, 0.90))


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    for fn in (
        make_fig04_secant_tangent,
        make_fig07_riemann_sum,
        make_fig09_taylor_sin,
        make_fig11_fourier_gibbs,
        make_fig15_quadrature_error,
    ):
        out = fn()
        print(f"Generated: {out}")


if __name__ == "__main__":
    main()
