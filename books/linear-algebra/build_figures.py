"""Generate 6 editorial-grade figures for 《矩陣是動詞》 (linear-algebra).

Usage:
    python3 books/linear-algebra/build_figures.py
"""

from pathlib import Path
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon
import numpy as np

BOOK_ROOT = Path(__file__).resolve().parent
REPO_ROOT = BOOK_ROOT.parents[1]
sys.path.insert(0, str(REPO_ROOT / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, save_figure  # noqa: E402

OUT_DIR = BOOK_ROOT / "book-src" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

S = np.array([[2.0, 1.0], [1.0, 2.0]])


def _style_axes(ax, xlim, ylim, show_grid=False, ticks=True):
    ax.set_facecolor(PALETTE["bg"])
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(PALETTE["grid"])
    ax.spines["bottom"].set_color(PALETTE["grid"])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axhline(0, color=PALETTE["muted"], lw=0.75, alpha=0.55, zorder=1)
    ax.axvline(0, color=PALETTE["muted"], lw=0.75, alpha=0.55, zorder=1)
    if show_grid:
        ax.grid(True, color=PALETTE["grid"], lw=0.75, alpha=0.85, zorder=0)
    if not ticks:
        ax.set_xticks([])
        ax.set_yticks([])
    else:
        ax.tick_params(labelsize=8.5, colors=PALETTE["muted"], length=3)


def _arrow(ax, xy, color, start=(0, 0), lw=2.2, scale=13, zorder=5, ls="-", alpha=1.0):
    arr = FancyArrowPatch(
        start,
        xy,
        arrowstyle="-|>",
        mutation_scale=scale,
        linewidth=lw,
        linestyle=ls,
        color=color,
        alpha=alpha,
        shrinkA=0,
        shrinkB=0,
        zorder=zorder,
    )
    ax.add_patch(arr)
    return arr


def _label(ax, x, y, text, color, fontsize=9, ha="left", va="center", weight=600, box=True):
    kw = dict(color=color, fontsize=fontsize, ha=ha, va=va, fontweight=weight, zorder=7)
    if box:
        kw["bbox"] = dict(boxstyle="round,pad=0.18", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.88)
    ax.text(x, y, text, **kw)


def _draw_transformed_grid(ax, M, lo=-4, hi=4, color=PALETTE["grid"], lw=0.85):
    vals = np.arange(lo, hi + 1)
    for k in vals:
        p = M @ np.array([[k, k], [lo, hi]])
        q = M @ np.array([[lo, hi], [k, k]])
        ax.plot(p[0], p[1], color=color, lw=lw, zorder=0)
        ax.plot(q[0], q[1], color=color, lw=lw, zorder=0)


def fig_ch01_grid_to_S():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.4, 4.9), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])

    panels = [
        (axL, np.eye(2), "變換前：標準單位方格網 (I)"),
        (axR, S, "變換後：S = [[2, 1], [1, 2]]"),
    ]
    for ax, M, title in panels:
        _draw_transformed_grid(ax, M, lo=-5, hi=5, color=PALETTE["grid"], lw=0.9)
        sq = (M @ np.array([[0, 1, 1, 0], [0, 0, 1, 1]])).T
        poly = Polygon(
            sq,
            closed=True,
            facecolor=PALETTE["accent"],
            alpha=0.16,
            edgecolor=PALETTE["accent"],
            lw=1.8,
            zorder=2,
        )
        ax.add_patch(poly)
        e1 = M @ np.array([1.0, 0.0])
        e2 = M @ np.array([0.0, 1.0])
        _arrow(ax, e1, PALETTE["red"], lw=2.4, scale=14, zorder=6)
        _arrow(ax, e2, PALETTE["blue"], lw=2.4, scale=14, zorder=6)
        ax.scatter([0], [0], s=22, color=PALETTE["ink"], zorder=7)
        ax.set_title(title, loc="left", fontsize=10.5, fontweight=600, color=PALETTE["ink"], pad=8)
        _style_axes(ax, (-2.5, 4.2), (-2.0, 4.2), show_grid=False, ticks=True)
        ax.set_xticks(range(-2, 5))
        ax.set_yticks(range(-2, 5))

    _label(axL, 1.12, -0.32, "e1 (1, 0)", PALETTE["red"], fontsize=9, ha="left")
    _label(axL, -0.18, 1.25, "e2 (0, 1)", PALETTE["blue"], fontsize=9, ha="right")
    _label(axL, 0.5, 0.5, "面積 = 1", PALETTE["accent"], fontsize=8.5, ha="center", box=False)

    _label(axR, 2.15, 0.72, "Se1 (2, 1)", PALETTE["red"], fontsize=9, ha="left")
    _label(axR, 0.85, 2.35, "Se2 (1, 2)", PALETTE["blue"], fontsize=9, ha="right")
    _label(axR, 1.5, 1.5, "面積 = 3", PALETTE["accent"], fontsize=9.2, ha="center", box=True)
    axR.scatter([3], [3], s=24, color=PALETTE["accent"], zorder=6)
    _label(axR, 3.05, 3.28, "(3, 3)", PALETTE["accent"], fontsize=8.5, ha="center")

    fig.suptitle(
        "線性變換：方格網還是方格網",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.888,
        "原點不動、格線維持平行等距；兩基向量的去向就是矩陣 S 的兩行，單位面積放大為 3 倍",
        fontsize=9.5,
        color=PALETTE["muted"],
        ha="left",
    )
    return save_figure(fig, OUT_DIR / "ch01-grid-to-S.png", tight_rect=(0.01, 0.01, 0.99, 0.855))


def fig_ch05_transformation_gallery():
    gallery = [
        ("縮放  [[2, 0], [0, 2]]", np.array([[2.0, 0.0], [0.0, 2.0]]), (0.0, -0.55), (-0.15, 0.45), "ha1"),
        ("剪切  [[1, 1], [0, 1]]", np.array([[1.0, 1.0], [0.0, 1.0]]), (0.05, -0.52), (-0.15, 0.48), "ha2"),
        ("旋轉 90°  [[0, -1], [1, 0]]", np.array([[0.0, -1.0], [1.0, 0.0]]), (0.18, 0.35), (-0.05, -0.52), "ha3"),
        ("反射  [[1, 0], [0, -1]]", np.array([[1.0, 0.0], [0.0, -1.0]]), (0.12, 0.42), (0.18, -0.45), "ha4"),
        ("投影  [[1, 0], [0, 0]]", np.array([[1.0, 0.0], [0.0, 0.0]]), (0.15, 0.46), (-0.1, -0.52), "ha5"),
        ("脊椎 S  [[2, 1], [1, 2]]", S, (0.0, -0.52), (-0.25, 0.45), "ha6"),
    ]

    fig, axes = plt.subplots(2, 3, figsize=(10.6, 7.2), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])

    for ax, (title, M, off1, off2, key) in zip(axes.ravel(), gallery):
        _draw_transformed_grid(ax, M, lo=-4, hi=4, color=PALETTE["grid"], lw=0.8)
        sq = (M @ np.array([[0, 1, 1, 0], [0, 0, 1, 1]])).T
        if abs(np.linalg.det(M)) > 1e-9:
            ax.add_patch(
                Polygon(
                    sq,
                    closed=True,
                    facecolor=PALETTE["accent"],
                    alpha=0.14,
                    edgecolor=PALETTE["accent"],
                    lw=1.3,
                    zorder=2,
                )
            )
        else:
            # Projection collapses the square onto a line segment on the x-axis.
            ax.plot([-3.1, 3.1], [0, 0], color=PALETTE["accent"], lw=2.2, alpha=0.55, zorder=2)

        e1 = M @ np.array([1.0, 0.0])
        e2 = M @ np.array([0.0, 1.0])
        _arrow(ax, e1, PALETTE["red"], lw=2.2, scale=12, zorder=6)
        if np.linalg.norm(e2) > 1e-9:
            _arrow(ax, e2, PALETTE["blue"], lw=2.2, scale=12, zorder=6)
        else:
            ax.scatter([0], [0], s=48, facecolors=PALETTE["bg"], edgecolors=PALETTE["blue"], lw=2.0, zorder=7)

        ax.scatter([0], [0], s=18, color=PALETTE["ink"], zorder=8)
        _style_axes(ax, (-3.1, 3.2), (-3.1, 3.2), show_grid=False, ticks=False)
        ax.set_title(title, fontsize=10, fontweight=600, color=PALETTE["ink"], pad=7)

        e1_str = f"e1→({int(round(e1[0]))},{int(round(e1[1]))})"
        e2_str = f"e2→({int(round(e2[0]))},{int(round(e2[1]))})"

        ha1 = "center" if key in ("ha1", "ha2", "ha6") else "left"
        if key == "ha3":
            _label(ax, e1[0] + 0.22, e1[1] + 0.15, e1_str, PALETTE["red"], fontsize=8.2, ha="left")
            _label(ax, e2[0] - 0.1, e2[1] - 0.52, e2_str, PALETTE["blue"], fontsize=8.2, ha="center")
        elif key == "ha5":
            _label(ax, 1.35, 0.58, e1_str, PALETTE["red"], fontsize=8.2, ha="center")
            _label(ax, -0.1, -0.62, e2_str, PALETTE["blue"], fontsize=8.2, ha="center")
        elif key == "ha6":
            _label(ax, e1[0] - 0.1, e1[1] - 0.52, e1_str, PALETTE["red"], fontsize=8.2, ha="center")
            _label(ax, e2[0] - 0.15, e2[1] + 0.45, e2_str, PALETTE["blue"], fontsize=8.2, ha="center")
        elif key == "ha1":
            _label(ax, e1[0] - 0.1, e1[1] - 0.55, e1_str, PALETTE["red"], fontsize=8.2, ha="center")
            _label(ax, e2[0] + 0.18, e2[1] + 0.42, e2_str, PALETTE["blue"], fontsize=8.2, ha="left")
        else:
            _label(ax, e1[0] + off1[0], e1[1] + off1[1], e1_str, PALETTE["red"], fontsize=8.2, ha=ha1)
            _label(ax, e2[0] + off2[0], e2[1] + off2[1], e2_str, PALETTE["blue"], fontsize=8.2, ha="center")

    fig.suptitle(
        "六種 2×2 線性變換的動物園",
        x=0.03,
        y=0.965,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.03,
        0.912,
        "紅箭頭是 e1 的去向（第 1 行），藍箭頭是 e2 的去向（第 2 行）；矩陣的兩行直接畫出整個空間如何變形",
        fontsize=9.5,
        color=PALETTE["muted"],
        ha="left",
    )
    return save_figure(fig, OUT_DIR / "ch05-transformation-gallery.png", tight_rect=(0.01, 0.01, 0.99, 0.885))


def fig_ch11_eigenvectors():
    fig, ax = plt.subplots(figsize=(7.0, 6.2), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])

    _style_axes(ax, (-1.8, 5.8), (-2.3, 4.6), show_grid=True, ticks=True)
    ax.set_xticks(range(-1, 6))
    ax.set_yticks(range(-2, 5))

    # Invariant lines (eigenspaces)
    t = np.linspace(-3.0, 5.0, 2)
    ax.plot(t, t, color=PALETTE["red"], lw=1.25, ls="--", alpha=0.65, zorder=2, label="不變線 y = x  (λ = 3)")
    ax.plot(t, -t, color=PALETTE["blue"], lw=1.25, ls="--", alpha=0.65, zorder=2, label="不變線 y = -x  (λ = 1)")

    # Generic vector (2, 0) -> (4, 2)
    v_gen = np.array([2.0, 0.0])
    Sv_gen = S @ v_gen
    _arrow(ax, v_gen, PALETTE["muted"], lw=1.9, scale=12, zorder=4)
    _arrow(ax, Sv_gen, PALETTE["ink"], lw=2.4, scale=14, zorder=5)
    # Curved visual cue showing direction change
    arc = FancyArrowPatch(
        (2.0, 0.0),
        (3.88, 1.90),
        connectionstyle="arc3,rad=0.22",
        arrowstyle="-|>",
        mutation_scale=10,
        lw=1.1,
        ls=":",
        color=PALETTE["muted"],
        zorder=3,
    )
    ax.add_patch(arc)
    _label(ax, 2.0, -0.45, "一般向量 (2, 0)", PALETTE["muted"], fontsize=8.8, ha="center")
    _label(ax, 4.1, 2.35, "S(2, 0) = (4, 2)\n被轉離原本方向", PALETTE["ink"], fontsize=8.8, ha="center")

    # Eigenvector (1, 1) -> (3, 3)
    v1 = np.array([1.0, 1.0])
    Sv1 = S @ v1
    _arrow(ax, Sv1, PALETTE["red"], lw=2.5, scale=14, zorder=5)
    _arrow(ax, v1, PALETTE["bg"], lw=3.8, scale=13, zorder=6)
    _arrow(ax, v1, PALETTE["red"], lw=2.0, scale=12, zorder=7)
    _label(ax, 0.65, 1.32, "(1, 1)", PALETTE["red"], fontsize=8.8, ha="right")
    _label(ax, 3.15, 3.45, "S(1, 1) = (3, 3)\n原地拉伸 ×3", PALETTE["red"], fontsize=8.9, ha="center")

    # Eigenvector (1, -1) -> (1, -1)
    v2 = np.array([1.0, -1.0])
    _arrow(ax, v2, PALETTE["blue"], lw=2.5, scale=14, zorder=6)
    _label(ax, 1.25, -1.25, "S(1, -1) = (1, -1)\n長度與方向都不變 (λ = 1)", PALETTE["blue"], fontsize=8.8, ha="left")

    ax.scatter([0], [0], s=26, color=PALETTE["ink"], zorder=8)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.8)

    fig.suptitle(
        "脊椎矩陣 S 的兩條不變線與特徵向量",
        x=0.05,
        y=0.96,
        ha="left",
        fontsize=13.2,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.05,
        0.908,
        "紅、藍向量留在各自的虛線上（純伸縮）；灰色一般向量被轉離原本方向",
        fontsize=9.5,
        color=PALETTE["muted"],
        ha="left",
    )
    return save_figure(fig, OUT_DIR / "ch11-eigenvectors.png", tight_rect=(0.02, 0.01, 0.98, 0.88))


def fig_ch16_least_squares():
    xs = np.array([1.0, 2.0, 3.0])
    ys = np.array([1.0, 2.0, 2.0])
    a, b = 2.0 / 3.0, 1.0 / 2.0
    fit = lambda x: a + b * x

    fig, ax = plt.subplots(figsize=(7.6, 4.9), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    ax.set_facecolor(PALETTE["bg"])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(PALETTE["grid"])
    ax.spines["bottom"].set_color(PALETTE["muted"])
    ax.grid(True, color=PALETTE["grid"], lw=0.85, zorder=0)

    xl = np.array([0.35, 3.65])
    ax.plot(xl, fit(xl), color=PALETTE["blue"], lw=2.3, zorder=3, label="最小平方配適線  y = 2/3 + (1/2)x")

    offsets = [
        (0.10, -0.02, "left", "r1 = -1/6  (-0.17)"),
        (0.10, 0.02, "left", "r2 = +1/3  (+0.33)"),
        (0.10, -0.02, "left", "r3 = -1/6  (-0.17)"),
    ]
    for x, y, (dx, dy, ha, txt) in zip(xs, ys, offsets):
        yh = fit(x)
        ax.plot([x, x], [y, yh], color=PALETTE["red"], ls="--", lw=1.9, zorder=4)
        _label(ax, x + dx, (y + yh) / 2 + dy, txt, PALETTE["red"], fontsize=8.8, ha=ha)

    ax.scatter(xs, ys, s=64, color=PALETTE["ink"], zorder=6, label="資料點 (1,1), (2,2), (3,2)")
    ax.scatter(
        xs,
        fit(xs),
        s=58,
        facecolors=PALETTE["bg"],
        edgecolors=PALETTE["blue"],
        lw=2.0,
        zorder=5,
        label="配適值 (7/6, 5/3, 13/6)",
    )

    ax.text(
        0.55,
        2.55,
        "殘差總和：r1 + r2 + r3 = -1/6 + 1/3 - 1/6 = 0",
        fontsize=9,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=1.0),
    )

    ax.set_xlabel("x", fontsize=10, color=PALETTE["muted"])
    ax.set_ylabel("y", fontsize=10, color=PALETTE["muted"])
    ax.set_xlim(0.25, 4.15)
    ax.set_ylim(0.4, 2.85)
    ax.set_xticks([0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4])
    ax.set_yticks([0.5, 1.0, 1.5, 2.0, 2.5])
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.8)

    fig.suptitle(
        "最小平方配適：最不委屈三點的一條直線",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.2,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.886,
        "三點不共線時無解；紅色虛線為沿 y 方向的垂直殘差，最小化平方和等效於殘差正交於模型空間",
        fontsize=9.5,
        color=PALETTE["muted"],
        ha="left",
    )
    return save_figure(fig, OUT_DIR / "ch16-least-squares.png", tight_rect=(0.02, 0.01, 0.98, 0.855))


def fig_ch18_quadratic_ellipse():
    c = 3.0
    th = np.linspace(0, 2 * np.pi, 400)
    circle = np.vstack([np.cos(th), np.sin(th)])
    Q = np.array([[1.0, 1.0], [1.0, -1.0]]) / np.sqrt(2.0)
    lam = np.array([3.0, 1.0])
    ellipse = Q @ (np.sqrt(c / lam)[:, None] * circle)

    fig, ax = plt.subplots(figsize=(6.8, 6.3), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    _style_axes(ax, (-2.35, 2.35), (-2.35, 2.35), show_grid=True, ticks=True)
    ax.set_xticks([-2, -1, 0, 1, 2])
    ax.set_yticks([-2, -1, 0, 1, 2])

    ax.fill(ellipse[0], ellipse[1], color=PALETTE["blue"], alpha=0.08, zorder=1)
    ax.plot(ellipse[0], ellipse[1], color=PALETTE["blue"], lw=2.3, zorder=3, label="等值線  x^T S x = 3")

    t = np.linspace(-2.15, 2.15, 2)
    ax.plot(t, -t, color=PALETTE["red"], ls="--", lw=1.25, alpha=0.65, zorder=2)
    ax.plot(t, t, color=PALETTE["teal"], ls="--", lw=1.25, alpha=0.65, zorder=2)

    # Right-angle square marker at origin rotated 45 deg
    s_len = 0.22
    u1 = np.array([1.0, 1.0]) / np.sqrt(2.0)
    u2 = np.array([1.0, -1.0]) / np.sqrt(2.0)
    corner = np.vstack([s_len * u1, s_len * (u1 + u2), s_len * u2])
    ax.plot(corner[:, 0], corner[:, 1], color=PALETTE["muted"], lw=1.1, zorder=3)

    # Semi-axis vectors
    v_long = np.sqrt(c / 1.0) * u2
    v_short = np.sqrt(c / 3.0) * u1
    _arrow(ax, v_long, PALETTE["red"], lw=2.4, scale=14, zorder=5)
    _arrow(ax, v_short, PALETTE["teal"], lw=2.4, scale=14, zorder=5)
    ax.scatter([0], [0], s=24, color=PALETTE["ink"], zorder=6)

    _label(
        ax,
        1.15,
        -1.78,
        "長軸沿 (1, -1)\n半軸 √3 ≈ 1.73  (λ = 1)",
        PALETTE["red"],
        fontsize=8.8,
        ha="center",
    )
    _label(
        ax,
        1.08,
        1.16,
        "短軸沿 (1, 1)\n半軸 1  (λ = 3)",
        PALETTE["teal"],
        fontsize=8.8,
        ha="center",
    )

    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.8)

    fig.suptitle(
        "二次型 x^T S x = 3：斜橢圓與正交主軸",
        x=0.05,
        y=0.96,
        ha="left",
        fontsize=13.2,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.05,
        0.908,
        "對稱矩陣的特徵向量彼此正交；特徵值越大，等值線越貼近原點（短軸），軸比 1 : √3",
        fontsize=9.5,
        color=PALETTE["muted"],
        ha="left",
    )
    return save_figure(fig, OUT_DIR / "ch18-quadratic-ellipse.png", tight_rect=(0.02, 0.01, 0.98, 0.88))


def fig_ch19_svd_circle_ellipse():
    U, sig, Vt = np.linalg.svd(S)
    th = np.linspace(0, 2 * np.pi, 400)
    circ = np.vstack([np.cos(th), np.sin(th)])
    e1 = np.array([1.0, 0.0])
    e2 = np.array([0.0, 1.0])

    # Keep the standard right-handed visual orientation for Vt -> Sigma -> U
    panels = [
        (np.eye(2), "原始：單位圓 (I)", "單位圓半徑 1"),
        (S, "直接作用：S 送成斜橢圓", "半軸 3 與 1"),
        (np.diag(sig) @ Vt, "第 1+2 步：V^T 旋轉，再 Σ 伸縮", "對齊座標軸的正放橢圓"),
        (U @ np.diag(sig) @ Vt, "第 3 步：U 旋轉回來", "與右上圖完全重合"),
    ]

    fig, axes = plt.subplots(2, 2, figsize=(8.8, 8.2), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])

    for ax, (M, title, note) in zip(axes.ravel(), panels):
        _style_axes(ax, (-3.4, 3.4), (-3.4, 3.4), show_grid=True, ticks=True)
        ax.set_xticks([-3, -2, -1, 0, 1, 2, 3])
        ax.set_yticks([-3, -2, -1, 0, 1, 2, 3])

        P = M @ circ
        ax.plot(circ[0], circ[1], color=PALETTE["muted"], lw=1.0, ls="--", alpha=0.55, zorder=2)
        ax.fill(P[0], P[1], color=PALETTE["blue"], alpha=0.09, zorder=1)
        ax.plot(P[0], P[1], color=PALETTE["blue"], lw=2.2, zorder=3)

        _arrow(ax, M @ e1, PALETTE["red"], lw=2.2, scale=13, zorder=5)
        _arrow(ax, M @ e2, PALETTE["teal"], lw=2.2, scale=13, zorder=5)
        ax.scatter([0], [0], s=20, color=PALETTE["ink"], zorder=6)

        ax.set_title(title, loc="left", fontsize=10.2, fontweight=600, color=PALETTE["ink"], pad=7)
        ax.text(
            0.03,
            0.04,
            note,
            transform=ax.transAxes,
            fontsize=8.6,
            color=PALETTE["muted"],
            bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], lw=0.8),
        )

    fig.suptitle(
        "SVD 幾何：單位圓 → 橢圓的三步分解 (S = U Σ V^T)",
        x=0.04,
        y=0.968,
        ha="left",
        fontsize=13.2,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.928,
        "紅箭頭追蹤 e1、綠箭頭追蹤 e2，虛線圓為單位圓參考；S 對稱正定，奇異值 3 與 1 恰為其特徵值",
        fontsize=9.4,
        color=PALETTE["muted"],
        ha="left",
    )
    return save_figure(fig, OUT_DIR / "ch19-svd-circle-ellipse.png", tight_rect=(0.01, 0.01, 0.99, 0.91))


def main():
    font = apply_editorial_style()
    print(f"font={font}")
    builders = [
        fig_ch01_grid_to_S,
        fig_ch05_transformation_gallery,
        fig_ch11_eigenvectors,
        fig_ch16_least_squares,
        fig_ch18_quadratic_ellipse,
        fig_ch19_svd_circle_ellipse,
    ]
    for fn in builders:
        out = fn()
        print(f"saved={out}")


if __name__ == "__main__":
    main()
