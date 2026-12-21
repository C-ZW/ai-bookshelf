"""Generate publication-grade editorial PNG figures for 《決定卻測不準》 (chaos-c).

Uses the shared repository styling helper tools/md-reader/plot_style.py with
strict_glyphs=True so every Traditional Chinese label renders cleanly with zero
missing glyphs.

Outputs PNGs directly into book-src/figures/:
  - ch03-divergence.png
  - ch05-cobweb.png
  - ch07-bifurcation.png
  - ch08-feigenbaum-zoom.png
  - ch11-lorenz.png
  - ch14-lyapunov.png
"""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

BOOK_DIR = Path(__file__).resolve().parent
FIG_DIR = BOOK_DIR / "book-src" / "figures"
REPO_ROOT = BOOK_DIR.parents[1]
sys.path.insert(0, str(REPO_ROOT / "tools" / "md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402


def logistic_traj(x0, r, n):
    xs = [x0]
    for _ in range(n):
        xs.append(r * xs[-1] * (1.0 - xs[-1]))
    return np.array(xs)


def logistic_attractor(rmin, rmax, npts=3000, trans=800, keep=300):
    R = np.linspace(rmin, rmax, npts)
    x = 0.5 * np.ones_like(R)
    for _ in range(trans):
        x = R * x * (1.0 - x)
    rr, xx = [], []
    for _ in range(keep):
        x = R * x * (1.0 - x)
        rr.append(R.copy())
        xx.append(x.copy())
    return np.concatenate(rr), np.concatenate(xx)


def build_ch03_divergence():
    n = 40
    a = logistic_traj(0.200, 4.0, n)
    b = logistic_traj(0.201, 4.0, n)
    t = np.arange(n + 1)

    fig, ax = new_figure(
        "起點差千分之一，十步內分道揚鑣",
        "Logistic 映射 r = 4：比較 $x_0$ = 0.200 與 $x_0$ = 0.201 的軌跡",
        figsize=(8.6, 4.4),
    )
    ax.axvspan(0, 8, color=PALETTE["wash"], alpha=0.95, zorder=0)
    ax.axvline(8, color=PALETTE["muted"], lw=0.9, ls="--", zorder=1)
    ax.plot(t, a, "-o", ms=3.0, lw=1.6, color=PALETTE["blue"], label="$x_0$ = 0.200", zorder=3)
    ax.plot(t, b, "-o", ms=3.0, lw=1.6, color=PALETTE["red"], label="$x_0$ = 0.201", zorder=4)

    ax.text(
        4.0,
        1.045,
        "前 0–8 步仍接近",
        ha="center",
        va="bottom",
        fontsize=9.2,
        color=PALETTE["muted"],
    )
    ax.annotate(
        f"第 8 步差 {abs(a[8] - b[8]):.4f}",
        xy=(8, b[8]),
        xytext=(12.2, 0.08),
        fontsize=8.8,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=0.9),
        zorder=6,
    )
    ax.annotate(
        f"第 10 步差 {abs(a[10] - b[10]):.4f}",
        xy=(10, b[10]),
        xytext=(13.6, 1.03),
        fontsize=8.8,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=0.9),
    )

    ax.set_xlabel("迭代步數 n", fontsize=10)
    ax.set_ylabel("狀態值 $x_n$", fontsize=10)
    ax.set_xlim(-0.5, 40.5)
    ax.set_ylim(-0.04, 1.15)
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9.2)
    return save_figure(fig, FIG_DIR / "ch03-divergence.png")


def build_ch05_cobweb():
    r = 2.5
    x = np.linspace(0.0, 1.0, 500)
    fig, ax = new_figure(
        "蛛網圖：在曲線與對角線間彈跳收斂",
        "Logistic 映射 r = 2.5，從 $x_0$ = 0.1 出發收斂至穩定不動點 x* = 0.6",
        figsize=(6.4, 6.0),
        y_grid=True,
    )
    ax.plot(x, r * x * (1.0 - x), color=PALETTE["blue"], lw=2.2, label="y = 2.5x(1 − x)", zorder=2)
    ax.plot(x, x, color=PALETTE["muted"], lw=1.2, ls="--", label="y = x", zorder=2)

    xi = 0.1
    cx, cy = [xi], [0.0]
    for _ in range(35):
        fx = r * xi * (1.0 - xi)
        cx += [xi, fx]
        cy += [fx, fx]
        xi = fx
    ax.plot(cx, cy, color=PALETTE["red"], lw=1.2, alpha=0.88, label="迭代軌跡", zorder=3)

    xstar = 1.0 - 1.0 / r
    ax.plot([xstar], [xstar], "o", ms=7, color=PALETTE["ink"], zorder=5)
    ax.annotate(
        "不動點 x* = 0.6",
        xy=(xstar, xstar),
        xytext=(0.66, 0.42),
        fontsize=9.5,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["ink"], lw=0.9),
        zorder=6,
    )
    ax.annotate(
        "起點 $x_0$ = 0.1",
        xy=(0.1, 0.0),
        xytext=(0.14, 0.07),
        fontsize=8.8,
        color=PALETTE["muted"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=0.9),
    )

    ax.set_xlabel("$x_n$", fontsize=10)
    ax.set_ylabel("$x_{n+1}$", fontsize=10)
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.set_aspect("equal", adjustable="box")
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9.0)
    return save_figure(fig, FIG_DIR / "ch05-cobweb.png", tight_rect=(0, 0, 1, 0.90))


def build_ch07_bifurcation():
    rr, xx = logistic_attractor(2.8, 4.0, npts=3200, trans=700, keep=300)
    fig, ax = new_figure(
        "Logistic 映射分岔圖：從秩序走向混沌",
        "控制參數 $r \\in [2.8, 4.0]$，丟棄前 700 步暫態後繪製 300 個長期落點",
        figsize=(9.2, 5.2),
        y_grid=False,
    )
    ax.scatter(rr, xx, s=0.05, color=PALETTE["ink"], alpha=0.35, marker=".", linewidths=0, rasterized=True)

    landmarks = [
        (3.0, "$r_1$ = 3", 0.0),
        (3.4495, "$r_2$ = 1+$\\sqrt{6}$", -0.02),
        (3.56995, "$r_\\infty$ ≈ 3.57", 0.03),
        (3.8284, "1+$\\sqrt{8}$", 0.0),
    ]
    for rc, lbl, dx in landmarks:
        ax.axvline(rc, ymin=0.0, ymax=0.925, color=PALETTE["accent"], lw=0.9, ls="--", alpha=0.72)
        ax.text(
            rc + dx,
            1.022,
            lbl,
            color=PALETTE["accent"],
            fontsize=8.6,
            ha="center",
            va="bottom",
            bbox=dict(boxstyle="round,pad=0.15", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.95),
        )

    ax.set_xlabel("控制參數 r", fontsize=10)
    ax.set_ylabel("長期落點 x", fontsize=10)
    ax.set_xlim(2.8, 4.0)
    ax.set_ylim(0.0, 1.09)
    return save_figure(fig, FIG_DIR / "ch07-bifurcation.png")


def build_ch08_feigenbaum_zoom():
    r1, x1 = logistic_attractor(2.9, 3.56995, npts=2600, trans=1200, keep=350)
    r2, x2 = logistic_attractor(3.54, 3.569, npts=2600, trans=1500, keep=450)
    mask = (x2 > 0.86) & (x2 < 0.96)

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.6), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    for ax in (a1, a2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])

    a1.scatter(r1, x1, s=0.06, color=PALETTE["ink"], alpha=0.36, marker=".", linewidths=0, rasterized=True)
    a1.add_patch(
        Rectangle(
            (3.54, 0.86),
            0.029,
            0.10,
            fill=False,
            edgecolor=PALETTE["red"],
            lw=1.4,
        )
    )
    a1.set_title("整體倍週期級聯（紅框為放大區）", loc="left", fontsize=10, color=PALETTE["muted"], pad=8)
    a1.set_xlabel("控制參數 r", fontsize=10)
    a1.set_ylabel("長期落點 x", fontsize=10)
    a1.set_xlim(2.9, 3.56995)
    a1.set_ylim(0.0, 1.0)

    a2.scatter(r2[mask], x2[mask], s=0.10, color=PALETTE["blue"], alpha=0.45, marker=".", linewidths=0, rasterized=True)
    a2.set_title("局部放大：相同的分岔形狀重演", loc="left", fontsize=10, color=PALETTE["muted"], pad=8)
    a2.set_xlabel("控制參數 r", fontsize=10)
    a2.set_ylabel("長期落點 x", fontsize=10)
    a2.set_xlim(3.54, 3.569)
    a2.set_ylim(0.86, 0.96)

    fig.suptitle(
        "費根堡自相似：每代分岔間距以 δ ≈ 4.669 收縮",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    return save_figure(fig, FIG_DIR / "ch08-feigenbaum-zoom.png", tight_rect=(0, 0, 1, 0.90))


def build_ch11_lorenz():
    sigma, rho, beta = 10.0, 28.0, 8.0 / 3.0

    def f(s):
        x, y, z = s
        return np.array([sigma * (y - x), x * (rho - z) - y, x * y - beta * z])

    dt = 0.005
    N = 24000
    s = np.array([1.0, 1.0, 1.0])
    pts = np.empty((N, 3))
    for i in range(N):
        k1 = f(s)
        k2 = f(s + 0.5 * dt * k1)
        k3 = f(s + 0.5 * dt * k2)
        k4 = f(s + dt * k3)
        s = s + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        pts[i] = s

    fig, ax = new_figure(
        "勞侖次奇異吸子（x–z 投影）",
        "參數 σ = 10、ρ = 28、β = 8/3：有界、永不重複、也不自交",
        figsize=(7.2, 5.4),
        y_grid=False,
    )
    ax.plot(pts[400:, 0], pts[400:, 2], lw=0.45, color=PALETTE["blue"], alpha=0.82)
    ax.set_xlabel("x", fontsize=10)
    ax.set_ylabel("z", fontsize=10)
    ax.set_xlim(-22, 22)
    ax.set_ylim(0, 52)
    return save_figure(fig, FIG_DIR / "ch11-lorenz.png")


def build_ch14_lyapunov():
    R = np.linspace(2.8, 4.0, 3000)

    x = 0.5 * np.ones_like(R)
    for _ in range(600):
        x = R * x * (1.0 - x)
    rr, xx = [], []
    for _ in range(250):
        x = R * x * (1.0 - x)
        rr.append(R.copy())
        xx.append(x.copy())
    rr = np.concatenate(rr)
    xx = np.concatenate(xx)

    x = 0.5 * np.ones_like(R)
    for _ in range(500):
        x = R * x * (1.0 - x)
    lyap = np.zeros_like(R)
    M = 800
    for _ in range(M):
        x = R * x * (1.0 - x)
        lyap += np.log(np.abs(R * (1.0 - 2.0 * x)) + 1e-12)
    lyap /= M

    fig, (a1, a2) = plt.subplots(2, 1, figsize=(9.2, 6.4), sharex=True, dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    for ax in (a1, a2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])

    a1.scatter(rr, xx, s=0.05, color=PALETTE["ink"], alpha=0.35, marker=".", linewidths=0, rasterized=True)
    a1.set_title("分岔圖（長期落點 x）", loc="left", fontsize=10, color=PALETTE["muted"], pad=6)
    a1.set_ylabel("x", fontsize=10)
    a1.set_ylim(0.0, 1.0)

    a2.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)
    a2.axhline(0.0, color=PALETTE["red"], lw=1.1, ls="--", zorder=2)
    a2.plot(R, lyap, color=PALETTE["blue"], lw=0.9, zorder=3)
    a2.fill_between(R, 0.0, lyap, where=(lyap > 0), color=PALETTE["accent"], alpha=0.18, zorder=1)
    a2.set_title("李雅普諾夫指數 λ（λ < 0 穩定，λ > 0 混沌）", loc="left", fontsize=10, color=PALETTE["muted"], pad=6)
    a2.set_ylabel("λ", fontsize=10)
    a2.set_xlabel("控制參數 r", fontsize=10)
    a2.set_ylim(-2.0, 1.0)
    a2.set_xlim(2.8, 4.0)

    fig.suptitle(
        "分岔圖與李雅普諾夫指數對照",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    return save_figure(fig, FIG_DIR / "ch14-lyapunov.png", tight_rect=(0, 0, 1, 0.91))


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    builders = [
        build_ch03_divergence,
        build_ch05_cobweb,
        build_ch07_bifurcation,
        build_ch08_feigenbaum_zoom,
        build_ch11_lorenz,
        build_ch14_lyapunov,
    ]
    for fn in builders:
        out = fn()
        print(f"wrote {out}")


if __name__ == "__main__":
    main()
