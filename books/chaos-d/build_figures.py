"""Generate editorial PNG figures for《蝴蝶的鐵律》(chaos-d)."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = Path(__file__).parent / "book-src/figures"


def _logistic(x, r):
    return r * x * (1.0 - x)


def build_fig06_stability_cobweb():
    """Side-by-side cobweb: |f'(x*)| < 1 (stable) vs |f'(x*)| > 1 (unstable)."""
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(9.4, 4.4), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "不動點穩定判據：斜率 |f'(x*)| 決定吸引或排斥",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )

    configs = [
        {
            "ax": axes[0],
            "r": 2.8,
            "x0": 0.15,
            "steps": 18,
            "title": "穩定螺旋收斂  r = 2.8（|f'(x*)| = 0.8 < 1）",
            "color": PALETTE["teal"],
            "note": "越轉越貼近\nx* = 1 − 1/r ≈ 0.643",
            "note_xy": (0.28, 0.82),
        },
        {
            "ax": axes[1],
            "r": 3.25,
            "x0": 0.66,
            "steps": 14,
            "title": "不穩定發散  r = 3.25（|f'(x*)| = 1.25 > 1）",
            "color": PALETTE["red"],
            "note": "離不動點越來越遠\n落入週期 2 震盪",
            "note_xy": (0.08, 0.82),
        },
    ]

    xs = np.linspace(0, 1, 400)
    for cfg in configs:
        ax = cfg["ax"]
        r = cfg["r"]
        x_star = 1.0 - 1.0 / r
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(color=PALETTE["grid"], lw=0.8, alpha=0.7, zorder=0)

        ax.plot(xs, _logistic(xs, r), color=PALETTE["blue"], lw=2.0, label="y = r x (1 − x)", zorder=2)
        ax.plot([0, 1], [0, 1], color=PALETTE["muted"], lw=1.2, ls="--", label="y = x", zorder=2)

        # Cobweb path
        cx, cy = [cfg["x0"]], [0.0]
        x = cfg["x0"]
        for _ in range(cfg["steps"]):
            y = _logistic(x, r)
            cx.extend([x, y])
            cy.extend([y, y])
            x = y
        ax.plot(cx, cy, color=cfg["color"], lw=1.25, alpha=0.88, zorder=3)
        ax.scatter([cfg["x0"]], [0.0], color=cfg["color"], s=28, zorder=5)
        ax.scatter([x_star], [x_star], color=PALETTE["ink"], s=40, zorder=6, label="不動點 x*")

        ax.annotate(
            cfg["note"],
            xy=(x_star, x_star),
            xytext=cfg["note_xy"],
            fontsize=8.5,
            color=PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["wash"], ec=PALETTE["grid"], lw=0.8),
            arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=0.9),
            zorder=7,
        )

        ax.set_title(cfg["title"], loc="left", fontsize=9.8, color=PALETTE["muted"], pad=8)
        ax.set_xlabel("$x_n$", fontsize=9.5)
        ax.set_ylabel("$x_{n+1}$", fontsize=9.5)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_aspect("equal", adjustable="box")
        ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8)

    return save_figure(fig, OUT_DIR / "fig06-stability-cobweb.png", tight_rect=(0, 0, 1, 0.90))


def build_fig09_period3_zoom():
    """Bifurcation zoom into the period-3 window r in [3.82, 3.86]."""
    fig, ax = new_figure(
        "週期三窗口放大圖：混沌海中的切線分岔孤島",
        "邏輯斯諦映射 r ∈ [3.82, 3.86]；在 r = 1 + √8 ≈ 3.8284 憑空誕生穩定週期 3，隨後倍週期 3→6→12",
        figsize=(9.0, 4.6),
        y_grid=False,
    )

    rs = np.linspace(3.82, 3.86, 1600)
    x = np.full_like(rs, 0.5)
    for _ in range(700):
        x = _logistic(x, rs)

    pts_r = []
    pts_x = []
    for _ in range(180):
        x = _logistic(x, rs)
        pts_r.append(rs)
        pts_x.append(x)

    all_r = np.concatenate(pts_r)
    all_x = np.concatenate(pts_x)
    ax.scatter(all_r, all_x, s=0.18, color=PALETTE["blue"], alpha=0.45, rasterized=True, linewidths=0)

    r_p3 = 1.0 + np.sqrt(8.0)
    ax.axvline(r_p3, color=PALETTE["accent"], lw=1.4, ls="--", zorder=4)
    ax.text(
        r_p3 - 0.0007,
        0.77,
        "切線分岔\n$r = 1+\\sqrt{8}$\n≈ 3.8284",
        ha="right",
        va="center",
        fontsize=8.6,
        color=PALETTE["accent"],
        bbox=dict(boxstyle="round,pad=0.3", fc=PALETTE["wash"], ec=PALETTE["accent"], lw=0.8),
        zorder=5,
    )

    # Mark r=3.83 (period-3), and approximate period-doubling region inside window
    ax.axvline(3.83, color=PALETTE["teal"], lw=1.0, ls=":", zorder=4)
    ax.annotate(
        "r = 3.83\n週期 3 穩定軌道",
        xy=(3.83, 0.5047),
        xytext=(3.8325, 0.64),
        fontsize=8.5,
        color=PALETTE["teal"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=0.9),
        bbox=dict(boxstyle="round,pad=0.25", fc=PALETTE["bg"], ec=PALETTE["teal"], lw=0.7),
        zorder=6,
    )

    ax.annotate(
        "窗內倍週期\n3 → 6 → 12 → 混沌",
        xy=(3.848, 0.49),
        xytext=(3.844, 0.72),
        ha="center",
        fontsize=8.5,
        color=PALETTE["red"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=0.9),
        bbox=dict(boxstyle="round,pad=0.25", fc=PALETTE["wash"], ec=PALETTE["red"], lw=0.7),
        zorder=6,
    )

    ax.set_xlabel("控制參數 r", fontsize=10)
    ax.set_ylabel("長期落點 x", fontsize=10)
    ax.set_xlim(3.82, 3.86)
    ax.set_ylim(0.10, 0.99)
    return save_figure(fig, OUT_DIR / "fig09-period3-zoom.png")


def build_fig10_phase_portraits():
    """2x2 phase portrait gallery: stable sink, saddle, center, stable limit cycle."""
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(8.8, 7.6), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "相空間四種經典幾何肖像",
        x=0.04,
        y=0.965,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )

    grid_n = 15
    gx = np.linspace(-2.0, 2.0, grid_n)
    gy = np.linspace(-2.0, 2.0, grid_n)
    X, Y = np.meshgrid(gx, gy)

    panels = [
        {
            "ax": axes[0, 0],
            "title": "穩定匯點（Stable Sink）",
            "field": lambda x, y: (-0.8 * x - 1.0 * y, 1.0 * x - 0.8 * y),
            "color": PALETTE["teal"],
            "starts": [(1.8, 0.2), (-1.8, -0.2), (0.3, 1.8), (-0.3, -1.8)],
            "note": "所有軌跡螺旋收斂至原點",
        },
        {
            "ax": axes[0, 1],
            "title": "鞍點（Saddle Point）",
            "field": lambda x, y: (x, -y),
            "color": PALETTE["red"],
            "starts": [(0.15, 1.8), (-0.15, 1.8), (0.15, -1.8), (-0.15, -1.8)],
            "note": "沿 y 軸吸入、沿 x 軸甩出",
        },
        {
            "ax": axes[1, 0],
            "title": "中心點（Center）",
            "field": lambda x, y: (y, -x),
            "color": PALETTE["blue"],
            "starts": [(0.6, 0.0), (1.1, 0.0), (1.6, 0.0)],
            "note": "守恆系統的閉合等能圈",
        },
        {
            "ax": axes[1, 1],
            "title": "穩定極限環（Stable Limit Cycle）",
            "field": lambda x, y: (x * (1.2 - x * x - y * y) - y, y * (1.2 - x * x - y * y) + x),
            "color": PALETTE["accent"],
            "starts": [(0.15, 0.0), (1.9, 0.0)],
            "note": "內外軌跡皆貼上 r ≈ 1.1 的環",
        },
    ]

    for p in panels:
        ax = p["ax"]
        U, V = p["field"](X, Y)
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(color=PALETTE["grid"], lw=0.7, alpha=0.6)

        ax.streamplot(
            X,
            Y,
            U,
            V,
            color=p["color"],
            density=1.15,
            linewidth=1.05,
            arrowsize=0.95,
        )
        ax.scatter([0], [0], color=PALETTE["ink"], s=32, zorder=6)

        if "極限環" in p["title"]:
            theta = np.linspace(0, 2 * np.pi, 200)
            r_lc = np.sqrt(1.2)
            ax.plot(r_lc * np.cos(theta), r_lc * np.sin(theta), color=PALETTE["ink"], lw=1.6, ls="--", zorder=5)

        ax.set_title(p["title"], loc="left", fontsize=10.3, fontweight=600, color=PALETTE["ink"], pad=6)
        ax.set_xlabel("位置 x", fontsize=9)
        ax.set_ylabel("速度 y", fontsize=9)
        ax.set_xlim(-2.0, 2.0)
        ax.set_ylim(-2.0, 2.0)
        ax.set_aspect("equal", adjustable="box")
        ax.text(
            0.0,
            -1.78,
            p["note"],
            ha="center",
            va="bottom",
            fontsize=8.2,
            color=PALETTE["muted"],
            bbox=dict(boxstyle="round,pad=0.22", fc=PALETTE["bg"], ec=PALETTE["grid"], alpha=0.92, lw=0.7),
            zorder=7,
        )

    return save_figure(fig, OUT_DIR / "fig10-phase-portraits.png", tight_rect=(0, 0, 1, 0.93))


def build_fig13_box_counting():
    """Box-counting log-log plot comparing 1D line, Koch curve (1.262), Cantor set (0.631)."""
    fig, ax = new_figure(
        "盒計數法雙對數圖：斜率就是碎形維度 D",
        "log N(ε) 對 log(1/ε) 的線性關係；比較線段（D = 1）、Koch 曲線（D ≈ 1.262）與 Cantor 集（D ≈ 0.631）",
        figsize=(8.6, 4.7),
    )

    k = np.arange(0, 7)
    inv_eps = 3.0 ** k
    log_x = np.log(inv_eps)

    curves = [
        ("Koch 曲線  D = ln4 / ln3 ≈ 1.262", 4.0 ** k, PALETTE["accent"], "o", (5.2, 7.6)),
        ("一維線段  D = 1.000", 3.0 ** k, PALETTE["blue"], "s", (5.45, 5.2)),
        ("Cantor 集  D = ln2 / ln3 ≈ 0.631", 2.0 ** k, PALETTE["teal"], "^", (5.2, 3.0)),
    ]

    for label, counts, color, marker, text_pos in curves:
        log_y = np.log(counts)
        ax.plot(log_x, log_y, color=color, lw=2.2, marker=marker, markersize=6, label=label, zorder=3)

    # Slope triangle hint on Koch
    ax.annotate(
        "每將尺度縮小 3 倍：\nKoch 需要 4 倍盒子數",
        xy=(log_x[4], np.log(4.0 ** 4)),
        xytext=(2.1, 6.7),
        fontsize=8.6,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.3", fc=PALETTE["wash"], ec=PALETTE["grid"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
        zorder=5,
    )

    ax.set_xlabel("ln(1/ε)（觀察尺度越往右越細）", fontsize=10)
    ax.set_ylabel("ln N(ε)（覆蓋所需盒子數的對數）", fontsize=10)
    ax.set_xlim(-0.2, 7.0)
    ax.set_ylim(-0.3, 9.0)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9.2)
    return save_figure(fig, OUT_DIR / "fig13-box-counting.png")


def build_fig15_predictability_horizon():
    """Error growth δ(t) = δ0 * exp(λt) saturation & predictability horizon for 10^-3 vs 10^-6."""
    fig, ax = new_figure(
        "可預測地平線：精度提升一千倍，時間只多買一點點",
        r"以勞侖次 $\lambda_1 \approx 0.9056$ 示意誤差指數放大 $\delta(t) = \delta_0 e^{\lambda t}$，直到飽和水準 $\delta_{\mathrm{sat}} = 1$",
        figsize=(8.8, 4.7),
    )

    lam = 0.9056
    t = np.linspace(0, 20, 500)
    delta_sat = 1.0

    # Two initial accuracies with smooth logistic saturation to mimic attractor-diameter saturation
    d1 = 1e-3
    d2 = 1e-6
    err1 = delta_sat / (1.0 + (delta_sat / d1 - 1.0) * np.exp(-lam * t))
    err2 = delta_sat / (1.0 + (delta_sat / d2 - 1.0) * np.exp(-lam * t))

    t1 = np.log(delta_sat / d1) / lam  # ~7.63
    t2 = np.log(delta_sat / d2) / lam  # ~15.26

    ax.semilogy(t, err1, color=PALETTE["red"], lw=2.3, label="初始誤差 $10^{-3}$", zorder=3)
    ax.semilogy(t, err2, color=PALETTE["blue"], lw=2.3, label="初始誤差 $10^{-6}$（精度提升 1000 倍）", zorder=3)

    ax.axhline(delta_sat, color=PALETTE["ink"], lw=1.2, ls="--", alpha=0.8, label="系統尺度飽和（預報失效）")
    ax.axvline(t1, color=PALETTE["red"], lw=1.1, ls=":", alpha=0.85)
    ax.axvline(t2, color=PALETTE["blue"], lw=1.1, ls=":", alpha=0.85)

    # Highlight ΔT
    ax.annotate(
        "",
        xy=(t2, 2e-5),
        xytext=(t1, 2e-5),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["accent"], lw=1.8),
    )
    ax.text(
        (t1 + t2) / 2,
        3.5e-5,
        f"只多買 ΔT ≈ {t2 - t1:.1f} 單位時間\n(ln 1000 / λ ≈ 7.6)",
        ha="center",
        va="bottom",
        fontsize=8.6,
        color=PALETTE["accent"],
        bbox=dict(boxstyle="round,pad=0.3", fc=PALETTE["wash"], ec=PALETTE["accent"], lw=0.8),
    )

    ax.text(t1 - 0.2, 2.5e-7, f"T₁ ≈ {t1:.1f}", ha="right", fontsize=8.8, color=PALETTE["red"], fontweight=600)
    ax.text(t2 - 0.2, 4.5e-3, f"T₂ ≈ {t2:.1f}", ha="right", fontsize=8.8, color=PALETTE["blue"], fontweight=600,
            bbox=dict(boxstyle="round,pad=0.18", fc=PALETTE["bg"], ec="none", alpha=0.85))

    ax.set_xlabel("時間 t（無因次時間單位）", fontsize=10)
    ax.set_ylabel("誤差量級 δ(t)（對數刻度）", fontsize=10)
    ax.set_xlim(0, 20)
    ax.set_ylim(1e-7, 3.5)
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.8)
    return save_figure(fig, OUT_DIR / "fig15-predictability-horizon.png")


def build_fig18_ogy_control():
    """OGY control on the logistic map r = 3.8 stabilizing x* = 1 - 1/r."""
    fig, ax = new_figure(
        "OGY 混沌控制示範：用極微小的推動馴服邏輯斯諦映射",
        "r₀ = 3.8 混沌軌道在 n = 20 啟動控制；一旦落入鄰域即微調 r（|Δr| ≤ 0.04），穩定在不穩定不動點 x* ≈ 0.7368",
        figsize=(9.0, 4.6),
    )

    r0 = 3.8
    x_star = 1.0 - 1.0 / r0
    steps = 110
    start_ctrl = 20
    eps = 0.04
    max_dr = 0.04
    # Sensitivity df/dr at x*, and df/dx at x*
    a = r0 * (1.0 - 2.0 * x_star)  # 2 - r0 = -1.8
    b = x_star * (1.0 - x_star)

    x_free = np.zeros(steps)
    x_ctrl = np.zeros(steps)
    x_free[0] = 0.21
    x_ctrl[0] = 0.21
    ctrl_on = []

    for n in range(steps - 1):
        x_free[n + 1] = _logistic(x_free[n], r0)
        dr = 0.0
        if n >= start_ctrl and abs(x_ctrl[n] - x_star) < eps:
            # Linearized target: x_{n+1} - x* = a*(x_n - x*) + b*dr = 0
            dr = -(a / b) * (x_ctrl[n] - x_star)
            if abs(dr) <= max_dr:
                ctrl_on.append(n)
            else:
                dr = 0.0
        x_ctrl[n + 1] = _logistic(x_ctrl[n], r0 + dr)

    t = np.arange(steps)
    ax.plot(t, x_free, color=PALETTE["muted"], lw=1.1, alpha=0.55, ls="--", label="未控制（持續混沌）", zorder=2)
    ax.plot(t, x_ctrl, color=PALETTE["blue"], lw=1.9, label="OGY 控制軌道", zorder=3)
    ax.axhline(x_star, color=PALETTE["teal"], lw=1.2, ls=":", label=f"不穩定不動點 x* ≈ {x_star:.4f}", zorder=2)

    if ctrl_on:
        first_hit = ctrl_on[0]
        ax.axvspan(start_ctrl, first_hit, color=PALETTE["wash"], alpha=0.8, zorder=0, label="等待落入鄰域")
        ax.scatter([first_hit], [x_ctrl[first_hit]], color=PALETTE["accent"], s=48, zorder=5)
        ax.annotate(
            f"n = {first_hit} 進入鄰域\n微調 Δr 鎖定 x*",
            xy=(first_hit, x_ctrl[first_hit]),
            xytext=(first_hit + 7, 0.30),
            fontsize=8.6,
            color=PALETTE["accent"],
            arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
            bbox=dict(boxstyle="round,pad=0.3", fc=PALETTE["wash"], ec=PALETTE["accent"], lw=0.8),
            zorder=6,
        )

    ax.axvline(start_ctrl, color=PALETTE["accent"], lw=1.0, ls="--", alpha=0.7)
    ax.text(start_ctrl + 1, 0.94, "開啟控制", fontsize=8.3, color=PALETTE["accent"], va="top")

    ax.set_xlabel("迭代步數 n", fontsize=10)
    ax.set_ylabel("狀態值 $x_n$", fontsize=10)
    ax.set_xlim(0, steps - 1)
    ax.set_ylim(0.10, 1.00)
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.5, ncol=2)
    return save_figure(fig, OUT_DIR / "fig18-ogy-control.png")


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    for fn in [
        build_fig06_stability_cobweb,
        build_fig09_period3_zoom,
        build_fig10_phase_portraits,
        build_fig13_box_counting,
        build_fig15_predictability_horizon,
        build_fig18_ogy_control,
    ]:
        out = fn()
        print(f"generated {out.name}")


if __name__ == "__main__":
    main()
