"""Build 5 editorial figures for《圓的影子》into book-src/figures/.

Usage:
    python3 books/trig/build_figures.py
"""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import hsv_to_rgb

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = Path(__file__).resolve().parent / "book-src/figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def fig02_unit_circle_wave():
    """Coupled unit circle (left) and sin/cos wave projection (right)."""
    apply_editorial_style()
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.2, 4.4), dpi=220,
        gridspec_kw={"width_ratios": [1.0, 1.55], "wspace": 0.16},
    )
    fig.patch.set_facecolor(PALETTE["bg"])

    # Left: Unit circle
    ax1.set_facecolor(PALETTE["bg"])
    ax1.set_aspect("equal")
    t = np.linspace(0, 2 * np.pi, 400)
    ax1.plot(np.cos(t), np.sin(t), color=PALETTE["ink"], lw=1.6, zorder=2)
    ax1.axhline(0, color=PALETTE["grid"], lw=1.0, zorder=1)
    ax1.axvline(0, color=PALETTE["grid"], lw=1.0, zorder=1)

    # Highlight angle theta = pi/6 (30 deg)
    theta0 = np.pi / 6
    x0, y0 = np.cos(theta0), np.sin(theta0)
    ax1.plot([0, x0], [0, y0], color=PALETTE["accent"], lw=2.4, zorder=4)
    ax1.plot([x0, x0], [0, y0], color=PALETTE["red"], lw=2.0, linestyle="--", zorder=3)
    ax1.plot([0, x0], [0, 0], color=PALETTE["blue"], lw=2.2, zorder=3)
    ax1.scatter([x0], [y0], color=PALETTE["accent"], s=58, zorder=5, edgecolor="white", lw=1.2)

    # Angle arc
    arc = np.linspace(0, theta0, 60)
    ax1.plot(0.28 * np.cos(arc), 0.28 * np.sin(arc), color=PALETTE["accent"], lw=1.4)
    ax1.text(0.33, 0.08, r"$\theta = \pi/6$", fontsize=9.2, color=PALETTE["accent"], fontweight=600)

    # Key angle dots on unit circle
    key_angles = [
        (np.pi / 2, r"$\pi/2$", (0.06, 1.09)),
        (np.pi, r"$\pi$", (-1.18, 0.05)),
        (3 * np.pi / 2, r"$3\pi/2$", (0.06, -1.17)),
    ]
    for ang, lbl, (tx, ty) in key_angles:
        ax1.scatter([np.cos(ang)], [np.sin(ang)], color=PALETTE["muted"], s=24, zorder=4)
        ax1.text(tx, ty, lbl, fontsize=8.5, color=PALETTE["muted"])

    # Horizontal projection line from P on circle to wave y(theta0)
    ax1.plot([x0, 1.32], [y0, y0], color=PALETTE["red"], lw=1.2, linestyle=":", zorder=2)

    ax1.text(x0 / 2, -0.14, r"$\cos\theta = \frac{\sqrt{3}}{2}$", fontsize=8.6,
             color=PALETTE["blue"], ha="center")
    ax1.text(x0 + 0.05, y0 / 2, r"$\sin\theta$", fontsize=8.6,
             color=PALETTE["red"], ha="left", va="center")
    ax1.text(x0 + 0.05, y0 + 0.09, r"$P$", fontsize=9.5, color=PALETTE["ink"], fontweight=600)

    ax1.set_xlim(-1.32, 1.32)
    ax1.set_ylim(-1.32, 1.32)
    ax1.set_xticks([-1, 0, 1])
    ax1.set_yticks([-1, 0, 1])
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.spines["left"].set_color(PALETTE["grid"])
    ax1.spines["bottom"].set_color(PALETTE["grid"])
    ax1.set_title("單位圓上的旋轉點", loc="left", fontsize=10.5, color=PALETTE["ink"], pad=8)

    # Right: Waves
    ax2.set_facecolor(PALETTE["bg"])
    th = np.linspace(0, 2 * np.pi, 500)
    ax2.axhline(0, color=PALETTE["muted"], lw=0.9, zorder=1)
    ax2.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)

    ax2.plot(th, np.sin(th), color=PALETTE["red"], lw=2.3, label=r"$\sin\theta$（縱影子）", zorder=3)
    ax2.plot(th, np.cos(th), color=PALETTE["blue"], lw=2.0, linestyle="-.", label=r"$\cos\theta$（橫影子）", zorder=3)

    # Horizontal projection lines at key angles
    proj_angles = [np.pi / 6, np.pi / 2, np.pi, 3 * np.pi / 2]
    for ang in proj_angles:
        val = np.sin(ang)
        ax2.scatter([ang], [val], color=PALETTE["red"], s=36, zorder=5, edgecolor="white", lw=0.9)
        ax2.plot([ang, ang], [0, val], color=PALETTE["red"], lw=0.9, alpha=0.35, linestyle="--")

    # Dotted connector matching left circle height at theta0
    ax2.plot([0, theta0], [y0, y0], color=PALETTE["red"], lw=1.2, linestyle=":", zorder=2)
    ax2.scatter([theta0], [np.sin(theta0)], color=PALETTE["accent"], s=58, zorder=6,
                edgecolor="white", lw=1.2)
    ax2.annotate(
        r"$\sin(\pi/6) = 1/2$",
        xy=(theta0, np.sin(theta0)),
        xytext=(theta0 + 0.35, 0.72),
        fontsize=8.8,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
    )

    # Also mark peak / trough horizontal guide lines
    ax2.plot([0, np.pi / 2], [1, 1], color=PALETTE["grid"], lw=0.9, linestyle=":")
    ax2.plot([0, 3 * np.pi / 2], [-1, -1], color=PALETTE["grid"], lw=0.9, linestyle=":")

    ax2.set_xlim(0, 2 * np.pi + 0.15)
    ax2.set_ylim(-1.32, 1.32)
    ax2.set_xticks([0, np.pi / 6, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax2.set_xticklabels([r"$0$", r"$\pi/6$", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
    ax2.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax2.set_xlabel(r"角度 $\theta$（弧度）", fontsize=9.8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.spines["left"].set_color(PALETTE["grid"])
    ax2.spines["bottom"].set_color(PALETTE["muted"])
    ax2.legend(loc="lower left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.8)
    ax2.set_title("展開成時間軸上的波形", loc="left", fontsize=10.5, color=PALETTE["ink"], pad=8)

    # Draw subtle bridge line across subplot gap connecting P to wave start
    fig.suptitle(
        "單位圓與正弦／餘弦波的投影對應",
        x=0.04, y=0.96, ha="left", fontsize=13.5, fontweight=600, color=PALETTE["ink"],
    )
    fig.text(
        0.04, 0.89,
        "左圖圓上一點 P 的高度就是 sin θ，水平座標就是 cos θ；繞圓一圈展開成右圖完整週期。",
        fontsize=9.4, color=PALETTE["muted"],
    )
    fig.subplots_adjust(left=0.06, right=0.97, bottom=0.14, top=0.79, wspace=0.18)
    return save_figure(fig, OUT_DIR / "fig02-unit-circle-wave.png", tight_rect=None)


def fig07_euler_complex():
    """Complex plane showing unit circle, e^{i theta} = cos + i sin, and angle addition."""
    apply_editorial_style()
    fig, ax = new_figure(
        "複數平面上的 Euler 公式與角度相加",
        r"$e^{i\theta} = \cos\theta + i\sin\theta$；單位圓上複數相乘就是輻角相加（$45^\circ + 30^\circ = 75^\circ$）",
        figsize=(7.6, 5.8),
        y_grid=False,
    )
    ax.set_aspect("equal")

    # Subtle polar grid rings
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=PALETTE["ink"], lw=1.7, zorder=2, label=r"單位圓 $|z|=1$")
    ax.axhline(0, color=PALETTE["muted"], lw=1.0, zorder=1)
    ax.axvline(0, color=PALETTE["muted"], lw=1.0, zorder=1)

    # Vectors on unit circle: theta1 = 45 deg, theta2 = 30 deg, sum = 75 deg
    th1 = np.radians(45)
    th2 = np.radians(30)
    ths = th1 + th2

    vectors = [
        (th2, PALETTE["teal"], r"$z_2 = e^{i\cdot 30^\circ}$", (0.93, 0.44)),
        (th1, PALETTE["blue"], r"$z_1 = e^{i\cdot 45^\circ} = \cos 45^\circ + i\sin 45^\circ$", (0.76, 0.78)),
        (ths, PALETTE["accent"], r"$z_1 \cdot z_2 = e^{i\cdot 75^\circ}$", (0.31, 1.07)),
    ]

    for ang, color, label, (tx, ty) in vectors:
        cx, cy = np.cos(ang), np.sin(ang)
        ax.annotate(
            "", xy=(cx, cy), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=color, lw=2.3, mutation_scale=15),
            zorder=4,
        )
        ax.scatter([cx], [cy], color=color, s=42, zorder=5, edgecolor="white", lw=1.0)
        ax.text(tx, ty, label, fontsize=8.9, color=color, fontweight=600)

    # Dashed projection lines for z1 (cos 45, sin 45)
    c1, s1 = np.cos(th1), np.sin(th1)
    ax.plot([c1, c1], [0, s1], color=PALETTE["blue"], lw=1.2, linestyle="--", alpha=0.75, zorder=2)
    ax.plot([0, c1], [s1, s1], color=PALETTE["blue"], lw=1.2, linestyle="--", alpha=0.75, zorder=2)
    ax.text(c1, -0.09, r"$\cos 45^\circ$", fontsize=8.4, color=PALETTE["blue"], ha="center")
    ax.text(-0.04, s1, r"$i\sin 45^\circ$", fontsize=8.4, color=PALETTE["blue"], ha="right", va="center")

    # Angle arcs showing 30 deg, 45 deg, and +30 deg rotation from 45 to 75
    a_30 = np.linspace(0, th2, 50)
    a_45 = np.linspace(0, th1, 50)
    a_add = np.linspace(th1, ths, 50)
    ax.plot(0.30 * np.cos(a_30), 0.30 * np.sin(a_30), color=PALETTE["teal"], lw=1.4)
    ax.plot(0.46 * np.cos(a_45), 0.46 * np.sin(a_45), color=PALETTE["blue"], lw=1.4)
    ax.plot(0.62 * np.cos(a_add), 0.62 * np.sin(a_add), color=PALETTE["accent"], lw=1.8)

    ax.text(0.32, 0.06, r"$30^\circ$", fontsize=8.2, color=PALETTE["teal"],
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.8, pad=0.6))
    ax.text(0.45, 0.19, r"$45^\circ$", fontsize=8.2, color=PALETTE["blue"],
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.8, pad=0.6))
    ax.text(0.28, 0.62, r"$+30^\circ$", fontsize=8.6, color=PALETTE["accent"], fontweight=600)

    # Reference points on axes
    ax.text(1.04, -0.08, r"$1$", fontsize=9.0, color=PALETTE["muted"])
    ax.text(-1.12, -0.08, r"$-1$", fontsize=9.0, color=PALETTE["muted"])
    ax.text(0.05, 1.06, r"$i$", fontsize=9.0, color=PALETTE["muted"])
    ax.text(0.05, -1.10, r"$-i$", fontsize=9.0, color=PALETTE["muted"])

    ax.set_xlabel(r"實軸 $\mathrm{Re}$", fontsize=10.0)
    ax.set_ylabel(r"虛軸 $\mathrm{Im}$", fontsize=10.0)
    ax.set_xlim(-1.25, 1.55)
    ax.set_ylim(-1.20, 1.25)
    ax.spines["left"].set_color(PALETTE["grid"])
    ax.spines["bottom"].set_color(PALETTE["grid"])

    # Formula callout box (in open top-left quadrant away from -i)
    ax.text(
        -1.18, 0.98,
        r"$e^{i\cdot 45^\circ} \cdot e^{i\cdot 30^\circ} = e^{i(45^\circ + 30^\circ)} = e^{i\cdot 75^\circ}$",
        fontsize=8.6,
        color=PALETTE["ink"],
        va="top",
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=1.0),
    )

    return save_figure(fig, OUT_DIR / "fig07-euler-complex.png", tight_rect=(0, 0, 1, 0.90))


def fig09_harmonic_synthesis():
    """Superposition of 3 sinusoidal harmonics with amplitude, frequency, and phase shift."""
    apply_editorial_style()
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(9.0, 5.4), dpi=220, sharex=True,
        gridspec_kw={"height_ratios": [1.0, 1.15], "hspace": 0.22},
    )
    fig.patch.set_facecolor(PALETTE["bg"])

    t = np.linspace(0, 2 * np.pi, 600)
    y1 = 1.0 * np.sin(1 * t)
    y2 = 0.55 * np.sin(2 * t + np.pi / 3)
    y3 = 0.35 * np.sin(3 * t - np.pi / 4)
    ysum = y1 + y2 + y3

    # Top: individual harmonics
    ax1.set_facecolor(PALETTE["bg"])
    ax1.axhline(0, color=PALETTE["muted"], lw=0.8, zorder=1)
    ax1.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)
    ax1.plot(t, y1, color=PALETTE["blue"], lw=2.0, label=r"$y_1(t) = 1.0\sin(t)$（基頻）")
    ax1.plot(t, y2, color=PALETTE["teal"], lw=1.8, linestyle="--",
             label=r"$y_2(t) = 0.55\sin(2t + \pi/3)$（倍頻、超前相位）")
    ax1.plot(t, y3, color=PALETTE["purple"], lw=1.7, linestyle=":",
             label=r"$y_3(t) = 0.35\sin(3t - \pi/4)$（三倍頻、落後相位）")
    ax1.set_ylim(-1.3, 1.55)
    ax1.set_ylabel("分量振幅", fontsize=9.8)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.spines["left"].set_color(PALETTE["grid"])
    ax1.spines["bottom"].set_color(PALETTE["grid"])
    ax1.legend(loc="upper right", ncol=1, fontsize=8.3, frameon=True,
               facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"])
    ax1.set_title("三個獨立諧波：各自有振幅 A、頻率 ω 與相位 φ", loc="left",
                  fontsize=10.2, color=PALETTE["ink"], pad=6)

    # Bottom: composite wave
    ax2.set_facecolor(PALETTE["bg"])
    ax2.axhline(0, color=PALETTE["muted"], lw=0.8, zorder=1)
    ax2.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)
    ax2.fill_between(t, 0, ysum, color=PALETTE["accent"], alpha=0.10, zorder=1)
    ax2.plot(t, y1, color=PALETTE["blue"], lw=1.0, alpha=0.35, label=r"參考基頻 $y_1$")
    ax2.plot(t, ysum, color=PALETTE["accent"], lw=2.5, label=r"合成波 $y = y_1 + y_2 + y_3$", zorder=4)

    # Mark global peak of composite wave
    imax = int(np.argmax(ysum))
    ax2.scatter([t[imax]], [ysum[imax]], color=PALETTE["accent"], s=44, zorder=5,
                edgecolor="white", lw=1.0)
    ax2.annotate(
        f"合成峰值 ≈ {ysum[imax]:.2f}",
        xy=(t[imax], ysum[imax]),
        xytext=(t[imax] + 0.45, ysum[imax] + 0.12),
        fontsize=8.8,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
    )

    ax2.set_ylim(-1.85, 2.05)
    ax2.set_ylabel("合成振幅", fontsize=9.8)
    ax2.set_xlabel(r"時間／相位 $t$（弧度）", fontsize=9.8)
    ax2.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax2.set_xticklabels([r"$0$", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.spines["left"].set_color(PALETTE["grid"])
    ax2.spines["bottom"].set_color(PALETTE["muted"])
    ax2.legend(loc="upper right", fontsize=8.6, frameon=True,
               facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"])
    ax2.set_title("疊加結果：週期不變，波形卻能組合出豐富形狀", loc="left",
                  fontsize=10.2, color=PALETTE["ink"], pad=6)

    fig.suptitle(
        "諧波疊加：振幅、頻率與相位如何合成複合波",
        x=0.04, y=0.96, ha="left", fontsize=13.5, fontweight=600, color=PALETTE["ink"],
    )
    return save_figure(fig, OUT_DIR / "fig09-harmonic-synthesis.png", tight_rect=(0.01, 0.01, 0.99, 0.91))


def fig11_small_angle_error():
    """sin(theta) vs theta and relative error |(sin theta - theta) / sin theta| with 1% marker."""
    apply_editorial_style()
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(9.8, 4.6), dpi=220,
        gridspec_kw={"wspace": 0.24},
    )
    fig.patch.set_facecolor(PALETTE["bg"])

    # Exact 1% threshold for |(sin(x) - x)/sin(x)| = 0.01
    grid = np.linspace(1e-4, 0.6, 50000)
    rel_grid = np.abs((np.sin(grid) - grid) / np.sin(grid))
    idx_1pct = int(np.argmin(np.abs(rel_grid - 0.01)))
    x_1pct = grid[idx_1pct]
    deg_1pct = np.degrees(x_1pct)

    # Left: sin theta vs theta
    th = np.linspace(0, 1.1, 400)
    ax1.set_facecolor(PALETTE["bg"])
    ax1.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)
    ax1.plot(th, th, color=PALETTE["muted"], lw=1.8, linestyle="--", label=r"$y = \theta$（線性近似）")
    ax1.plot(th, np.sin(th), color=PALETTE["blue"], lw=2.4, label=r"$y = \sin\theta$")
    ax1.axvline(x_1pct, color=PALETTE["red"], lw=1.1, linestyle=":", zorder=2)
    ax1.scatter([x_1pct], [np.sin(x_1pct)], color=PALETTE["red"], s=42, zorder=5, edgecolor="white", lw=0.9)
    ax1.annotate(
        f"$\\theta \\approx {x_1pct:.3f}$ rad\n($\\approx {deg_1pct:.1f}^\\circ$)",
        xy=(x_1pct, np.sin(x_1pct)),
        xytext=(x_1pct + 0.16, 0.12),
        fontsize=8.4,
        color=PALETTE["red"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
    )
    ax1.set_xlim(0, 1.1)
    ax1.set_ylim(0, 1.12)
    ax1.set_xlabel(r"角度 $\theta$（弧度）", fontsize=9.8)
    ax1.set_ylabel("函數值", fontsize=9.8)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.spines["left"].set_color(PALETTE["grid"])
    ax1.spines["bottom"].set_color(PALETTE["muted"])
    ax1.legend(loc="upper left", fontsize=8.8, frameon=True,
               facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"])
    ax1.set_title(r"小角時 $\sin\theta$ 緊貼直線 $\theta$", loc="left", fontsize=10.2, color=PALETTE["ink"], pad=8)

    # Right: relative error %
    th2 = np.linspace(0.01, 0.65, 500)
    rel_pct = np.abs((np.sin(th2) - th2) / np.sin(th2)) * 100.0
    ax2.set_facecolor(PALETTE["bg"])
    ax2.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)
    ax2.fill_between(th2, 0, rel_pct, where=(th2 <= x_1pct), color=PALETTE["teal"], alpha=0.14)
    ax2.plot(th2, rel_pct, color=PALETTE["accent"], lw=2.3,
             label=r"$|(\sin\theta - \theta)/\sin\theta|$")
    ax2.axhline(1.0, color=PALETTE["red"], lw=1.3, linestyle="--", label="1% 誤差門檻")
    ax2.axvline(x_1pct, color=PALETTE["red"], lw=1.1, linestyle=":")
    ax2.scatter([x_1pct], [1.0], color=PALETTE["red"], s=46, zorder=5, edgecolor="white", lw=0.9)
    ax2.annotate(
        rf"$\theta \approx {x_1pct:.3f}$ rad（{deg_1pct:.1f}°）",
        xy=(x_1pct, 1.0),
        xytext=(0.04, 3.05),
        fontsize=8.6,
        color=PALETTE["red"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor=PALETTE["grid"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
    )
    ax2.text(0.025, 0.30, "誤差 < 1%\n可用小角近似", fontsize=7.9, color=PALETTE["teal"], fontweight=600,
             bbox=dict(facecolor="white", edgecolor="none", alpha=0.78, pad=0.8))

    ax2.set_xlim(0, 0.65)
    ax2.set_ylim(0, 8.0)
    ax2.set_xlabel(r"角度 $\theta$（弧度）", fontsize=9.8)
    ax2.set_ylabel("相對誤差（%）", fontsize=9.8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.spines["left"].set_color(PALETTE["grid"])
    ax2.spines["bottom"].set_color(PALETTE["muted"])
    ax2.legend(loc="upper left", fontsize=8.6, frameon=True,
               facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"])
    ax2.set_title("相對誤差隨角度加速放大", loc="left", fontsize=10.2, color=PALETTE["ink"], pad=8)

    fig.suptitle(
        r"小角近似 $\sin\theta \approx \theta$ 與 1% 相對誤差界線",
        x=0.04, y=0.96, ha="left", fontsize=13.5, fontweight=600, color=PALETTE["ink"],
    )
    fig.subplots_adjust(left=0.07, right=0.97, bottom=0.14, top=0.81, wspace=0.22)
    return save_figure(fig, OUT_DIR / "fig11-small-angle-error.png", tight_rect=None)


def fig14_atan2_quadrants():
    """Clean 2D four-quadrant angle map of atan2(y, x) in (-pi, pi] highlighting branch cut."""
    apply_editorial_style()
    fig, ax = new_figure(
        r"$\mathrm{atan2}(y, x) \in (-\pi, \pi]$ 的四象限角度地圖與分支切口",
        "負 x 軸為左開右閉分支切口：上方取 +π，下方逼近 −π",
        figsize=(7.6, 6.2),
        y_grid=False,
    )
    ax.set_aspect("equal")

    # Background soft cyclic HSV angle map
    n = 360
    xs = np.linspace(-1.25, 1.25, n)
    ys = np.linspace(-1.25, 1.25, n)
    X, Y = np.meshgrid(xs, ys)
    ang = np.arctan2(Y, X)
    hue = (ang + np.pi) / (2 * np.pi)
    sat = np.full_like(hue, 0.36)
    val = np.full_like(hue, 0.98)
    rgb = hsv_to_rgb(np.dstack([hue, sat, val]))
    # Mask outside a soft circle radius 1.15 for clean editorial look
    mask = X**2 + Y**2 > 1.18**2
    rgb[mask] = 1.0
    ax.imshow(rgb, extent=[-1.25, 1.25, -1.25, 1.25], origin="lower", zorder=0)

    # Coordinate axes
    ax.axhline(0, color=PALETTE["ink"], lw=1.1, zorder=2)
    ax.axvline(0, color=PALETTE["ink"], lw=1.1, zorder=2)

    # Branch cut on negative x-axis
    ax.plot([-1.18, -0.04], [0, 0], color=PALETTE["red"], lw=3.0, linestyle="--", zorder=4,
            label=r"分支切口（$x < 0, y = 0$）")

    # Highlight +pi (included) above and -pi (excluded) below
    ax.annotate(
        r"$+\pi$（包含）",
        xy=(-0.72, 0.03), xytext=(-1.16, 0.25),
        fontsize=9.2, fontweight=600, color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=PALETTE["red"], lw=1.0),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1),
        zorder=6,
    )
    ax.annotate(
        r"$-\pi$（不包含，極限）",
        xy=(-0.72, -0.03), xytext=(-1.20, -0.32),
        fontsize=9.0, fontweight=600, color=PALETTE["red"],
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=PALETTE["red"], lw=1.0, linestyle="--"),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1),
        zorder=6,
    )

    # Origin undefined marker
    ax.scatter([0], [0], s=62, facecolor="white", edgecolor=PALETTE["red"], lw=2.0, zorder=6)
    ax.text(0.06, -0.13, "(0, 0) 未定義", fontsize=8.0, color=PALETTE["red"], fontweight=600,
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.85))

    # Quadrant labels
    quads = [
        (0.56, 0.62, "象限 I\n" + r"$x>0,\; y\geq 0$" + "\n" + r"$[0,\; \pi/2)$"),
        (-0.58, 0.62, "象限 II\n" + r"$x<0,\; y\geq 0$" + "\n" + r"$(\pi/2,\; \pi]$"),
        (-0.58, -0.62, "象限 III\n" + r"$x<0,\; y<0$" + "\n" + r"$(-\pi,\; -\pi/2)$"),
        (0.56, -0.62, "象限 IV\n" + r"$x>0,\; y<0$" + "\n" + r"$(-\pi/2,\; 0)$"),
    ]
    for qx, qy, qtxt in quads:
        ax.text(
            qx, qy, qtxt,
            ha="center", va="center", fontsize=9.0, color=PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor=PALETTE["grid"], alpha=0.90),
            zorder=5,
        )

    # Reference rays at +/- pi/4, +/- 3pi/4
    for deg, lbl in [(45, r"$+\pi/4$"), (135, r"$+3\pi/4$"), (-135, r"$-3\pi/4$"), (-45, r"$-\pi/4$")]:
        rad = np.radians(deg)
        ax.plot([0, 1.15 * np.cos(rad)], [0, 1.15 * np.sin(rad)], color=PALETTE["ink"],
                lw=0.8, linestyle=":", alpha=0.45, zorder=2)
        ax.text(1.24 * np.cos(rad), 1.24 * np.sin(rad), lbl, fontsize=8.4,
                ha="center", va="center", color=PALETTE["muted"])

    # Cardinal angle labels
    pill = dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.88)
    ax.text(1.24, 0.0, r"$0$", fontsize=9.4, va="center", ha="center", fontweight=600, color=PALETTE["ink"], bbox=pill)
    ax.text(0.0, 1.24, r"$+\pi/2$", fontsize=9.2, ha="center", va="center", fontweight=600, color=PALETTE["ink"], bbox=pill)
    ax.text(0.0, -1.25, r"$-\pi/2$", fontsize=9.2, ha="center", va="center", fontweight=600, color=PALETTE["ink"], bbox=pill)

    ax.set_xlim(-1.42, 1.42)
    ax.set_ylim(-1.38, 1.38)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    ax.set_xlabel("x", fontsize=10.0)
    ax.set_ylabel("y", fontsize=10.0)
    ax.spines["left"].set_color(PALETTE["grid"])
    ax.spines["bottom"].set_color(PALETTE["grid"])
    ax.legend(loc="lower right", fontsize=8.3, frameon=True,
              facecolor="white", edgecolor=PALETTE["grid"])

    return save_figure(fig, OUT_DIR / "fig14-atan2-quadrants.png", tight_rect=(0, 0, 1, 0.89))


def main():
    builders = [
        fig02_unit_circle_wave,
        fig07_euler_complex,
        fig09_harmonic_synthesis,
        fig11_small_angle_error,
        fig14_atan2_quadrants,
    ]
    for fn in builders:
        out = fn()
        print(f"saved {out}")


if __name__ == "__main__":
    main()
