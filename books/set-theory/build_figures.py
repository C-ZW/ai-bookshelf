"""Generate editorial Matplotlib figures for 《不只一種無限》 (sets).

Run from repo root or books/set-theory/:
    python3 books/set-theory/build_figures.py
"""

import sys
from pathlib import Path

import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = Path(__file__).resolve().parent / "book-src" / "figures"


def pi_pair(a: int, b: int) -> int:
    """Canonical Cantor pairing function on N_0 x N_0."""
    return (a + b) * (a + b + 1) // 2 + b


def build_fig03_diagonal_grid():
    apply_editorial_style()
    fig, ax = new_figure(
        r"康托爾對角線配對：$\mathbb{N}_0 \times \mathbb{N}_0 \to \mathbb{N}_0$",
        r"沿對角線 $a + b = s$ 依序編號；$\pi(a, b) = (a + b)(a + b + 1)/2 + b$，特例 $\pi(2, 3) = 18$",
        figsize=(7.6, 6.2),
        y_grid=False,
    )

    max_s = 5
    pts = []
    for s in range(max_s + 1):
        diag = [(s - b, b) for b in range(s + 1)]
        pts.extend(diag)

    # Light diagonal guide lines
    for s in range(1, max_s + 1):
        ax.plot(
            [0, s],
            [s, 0],
            color=PALETTE["grid"],
            lw=1.4,
            zorder=1,
        )

    # Connect enumeration path with smooth arrows between consecutive points
    for i in range(len(pts) - 1):
        a0, b0 = pts[i]
        a1, b1 = pts[i + 1]
        is_jump = (a1 + b1) != (a0 + b0)
        color = PALETTE["muted"] if is_jump else PALETTE["blue"]
        ls = (0, (3, 3)) if is_jump else "-"
        lw = 1.1 if is_jump else 1.8
        alpha = 0.55 if is_jump else 0.85
        ax.annotate(
            "",
            xy=(a1, b1),
            xytext=(a0, b0),
            arrowprops=dict(
                arrowstyle="-|>",
                color=color,
                lw=lw,
                linestyle=ls,
                alpha=alpha,
                shrinkA=11,
                shrinkB=11,
                mutation_scale=11,
            ),
            zorder=2,
        )

    # Plot nodes with π(a,b) labels inside
    for a, b in pts:
        val = pi_pair(a, b)
        is_target = (a, b) == (2, 3)
        fc = PALETTE["accent"] if is_target else PALETTE["bg"]
        ec = PALETTE["accent"] if is_target else PALETTE["blue"]
        tc = "#ffffff" if is_target else PALETTE["ink"]
        size = 540 if is_target else 440
        ax.scatter([a], [b], s=size, facecolor=fc, edgecolor=ec, lw=1.8 if is_target else 1.4, zorder=3)
        ax.text(
            a,
            b,
            str(val),
            ha="center",
            va="center",
            fontsize=8.8 if is_target else 8.3,
            fontweight=700 if is_target else 600,
            color=tc,
            zorder=4,
        )

    # Callout for π(2, 3) = 18
    ax.annotate(
        r"$\pi(2, 3) = 18$" + "\n(a=2, b=3)",
        xy=(2.18, 3.16),
        xytext=(3.35, 4.15),
        fontsize=9.5,
        fontweight=600,
        color=PALETTE["accent"],
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["accent"], lw=1.0),
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.2, connectionstyle="arc3,rad=0.15"),
        zorder=5,
    )

    ax.set_xlim(-0.55, 5.65)
    ax.set_ylim(-0.55, 5.65)
    ax.set_xticks(range(max_s + 1))
    ax.set_yticks(range(max_s + 1))
    ax.set_xlabel("a（第一座標）", fontsize=10, color=PALETTE["ink"], labelpad=8)
    ax.set_ylabel("b（第二座標）", fontsize=10, color=PALETTE["ink"], labelpad=8)
    ax.set_aspect("equal")
    ax.spines["left"].set_color(PALETTE["muted"])

    # Legend note at bottom-right outside points
    ax.text(
        5.5,
        5.35,
        "實線：同一條對角線內遞增\n虛線：跳到下一條對角線起點",
        ha="right",
        va="top",
        fontsize=8.3,
        color=PALETTE["muted"],
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.9),
    )

    save_figure(fig, OUT_DIR / "fig03-diagonal-grid.png", strict_glyphs=True, tight_rect=(0, 0, 1, 0.92))


def build_fig05_interval_bijection():
    apply_editorial_style()
    fig, ax = new_figure(
        r"開區間與整條實數線の一一對應：$(0, 1) \to \mathbb{R}$".replace("の", "的"),
        r"$f(x) = \tan(\pi(x - \frac{1}{2}))$：把長度為 1 的有限區間無縫拉展成 $(-\infty, +\infty)$",
        figsize=(8.6, 4.7),
        y_grid=True,
    )

    x = np.linspace(0.032, 0.968, 1200)
    y = np.tan(np.pi * (x - 0.5))

    # Asymptotes
    ax.axvline(0.0, color=PALETTE["red"], lw=1.4, linestyle="--", alpha=0.85, zorder=2)
    ax.axvline(1.0, color=PALETTE["red"], lw=1.4, linestyle="--", alpha=0.85, zorder=2)
    ax.axhline(0.0, color=PALETTE["muted"], lw=1.0, alpha=0.7, zorder=1)

    # Curve
    ax.plot(x, y, color=PALETTE["blue"], lw=2.4, zorder=3, label=r"$f(x) = \tan(\pi(x - \frac{1}{2}))$")

    # Sample anchor points
    anchors = [
        (0.25, -1.0, r"$(0.25,\,-1)$", (0.29, -2.5)),
        (0.50, 0.0, r"$(0.50,\,0)$", (0.54, -1.6)),
        (0.75, 1.0, r"$(0.75,\,1)$", (0.61, 3.0)),
    ]
    for ax_x, ax_y, lbl, txt_xy in anchors:
        ax.scatter([ax_x], [ax_y], s=58, facecolor=PALETTE["accent"], edgecolor="#ffffff", lw=1.3, zorder=5)
        ax.annotate(
            lbl,
            xy=(ax_x, ax_y),
            xytext=txt_xy,
            fontsize=9.2,
            color=PALETTE["ink"],
            fontweight=600,
            arrowprops=dict(arrowstyle="-", color=PALETTE["muted"], lw=0.9),
            zorder=5,
        )

    # Asymptote annotations
    ax.text(
        0.025,
        -7.8,
        r"$x \to 0^+ \implies f(x) \to -\infty$".replace(r"\implies", r"\rightarrow"),
        fontsize=8.8,
        color=PALETTE["red"],
        ha="left",
        va="bottom",
        bbox=dict(boxstyle="round,pad=0.28", facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], lw=0.8),
    )
    ax.text(
        0.975,
        7.8,
        r"$x \to 1^- \implies f(x) \to +\infty$".replace(r"\implies", r"\rightarrow"),
        fontsize=8.8,
        color=PALETTE["red"],
        ha="right",
        va="top",
        bbox=dict(boxstyle="round,pad=0.28", facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], lw=0.8),
    )

    ax.set_xlim(-0.08, 1.08)
    ax.set_ylim(-8.5, 8.5)
    ax.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticks([-8, -4, -1, 0, 1, 4, 8])
    ax.set_xlabel(r"$x \in (0, 1)$（不含端點 0 與 1）", fontsize=10, color=PALETTE["ink"], labelpad=6)
    ax.set_ylabel(r"$f(x) \in \mathbb{R}$", fontsize=10, color=PALETTE["ink"], labelpad=6)
    ax.legend(loc="upper left", bbox_to_anchor=(0.08, 0.96), frameon=True, facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], fontsize=9.2)

    save_figure(fig, OUT_DIR / "fig05-interval-bijection.png", strict_glyphs=True, tight_rect=(0, 0, 1, 0.91))


def build_fig08_ordinal_embedding():
    apply_editorial_style()
    fig, ax = new_figure(
        r"可數序數的保序幾何嵌入：把無限序型壓進 $[0, 1)$",
        r"每個刻度代表一個序數位置；雖然長度全有限，但「順序結構（order type）」嚴格不同",
        figsize=(8.8, 4.9),
        y_grid=False,
    )

    rows = [
        (3.0, r"$\omega$", PALETTE["blue"]),
        (2.0, r"$\omega + 1$", PALETTE["teal"]),
        (1.0, r"$2\omega = \omega + \omega$", PALETTE["purple"]),
        (0.0, r"$\omega^2$", PALETTE["accent"]),
    ]

    for y, label, color in rows:
        # Base line
        ax.plot([0.0, 1.0], [y, y], color=PALETTE["grid"], lw=2.0, zorder=1)
        ax.text(-0.03, y, label, ha="right", va="center", fontsize=11, fontweight=600, color=PALETTE["ink"])

    # Row 3: ω -> 1 - 2^{-n}
    y = 3.0
    xs_w = [1.0 - 2.0 ** (-n) for n in range(14)]
    for i, xv in enumerate(xs_w):
        h = 0.16 if i < 3 else 0.13
        ax.plot([xv, xv], [y - h, y + h], color=PALETTE["blue"], lw=1.6 if i < 4 else 1.0, zorder=3)
    for i, lbl in [(0, "0"), (1, "1"), (2, "2"), (3, "3")]:
        ax.text(xs_w[i], y + 0.23, lbl, ha="center", va="bottom", fontsize=8.5, color=PALETTE["muted"])
    ax.text(0.955, y + 0.23, "⋯", ha="center", va="bottom", fontsize=10, color=PALETTE["blue"])
    ax.scatter([1.0], [y], s=42, facecolor=PALETTE["bg"], edgecolor=PALETTE["muted"], lw=1.2, zorder=4)
    ax.text(1.02, y, "無最大元", ha="left", va="center", fontsize=8.2, color=PALETTE["muted"])

    # Row 2: ω + 1 -> ω in [0, 0.84) + point at 0.84
    y = 2.0
    xs_w1 = [0.84 * (1.0 - 2.0 ** (-n)) for n in range(14)]
    for i, xv in enumerate(xs_w1):
        h = 0.16 if i < 3 else 0.13
        ax.plot([xv, xv], [y - h, y + h], color=PALETTE["teal"], lw=1.5 if i < 4 else 1.0, zorder=3)
    for i, lbl in [(0, "0"), (1, "1"), (2, "2")]:
        ax.text(xs_w1[i], y + 0.23, lbl, ha="center", va="bottom", fontsize=8.5, color=PALETTE["muted"])
    # The +1 element at ω
    ax.plot([0.84, 0.84], [y - 0.21, y + 0.21], color=PALETTE["accent"], lw=2.5, zorder=4)
    ax.scatter([0.84], [y], s=48, facecolor=PALETTE["accent"], edgecolor="#ffffff", lw=1.0, zorder=5)
    ax.text(0.84, y + 0.26, r"$\omega$", ha="center", va="bottom", fontsize=9.8, fontweight=700, color=PALETTE["accent"])
    ax.text(0.87, y - 0.02, "（最大元）", ha="left", va="center", fontsize=8.0, color=PALETTE["accent"])

    # Row 1: 2ω -> [0, 0.5) and [0.5, 1.0)
    y = 1.0
    for block_idx, offset in [(0, 0.0), (1, 0.5)]:
        xs_blk = [offset + 0.5 * (1.0 - 2.0 ** (-n)) for n in range(12)]
        for i, xv in enumerate(xs_blk):
            h = 0.16 if i == 0 else 0.12
            ax.plot([xv, xv], [y - h, y + h], color=PALETTE["purple"], lw=1.6 if i < 3 else 0.9, zorder=3)
    ax.text(0.0, y + 0.23, "0", ha="center", va="bottom", fontsize=8.5, color=PALETTE["muted"])
    ax.text(0.25, y + 0.23, "1", ha="center", va="bottom", fontsize=8.5, color=PALETTE["muted"])
    ax.plot([0.5, 0.5], [y - 0.22, y + 0.22], color=PALETTE["accent"], lw=2.2, zorder=4)
    ax.text(0.5, y + 0.26, r"$\omega$", ha="center", va="bottom", fontsize=9.6, fontweight=700, color=PALETTE["accent"])
    ax.text(0.75, y + 0.23, r"$\omega + 1$", ha="center", va="bottom", fontsize=8.4, color=PALETTE["muted"])
    ax.scatter([1.0], [y], s=42, facecolor=PALETTE["bg"], edgecolor=PALETTE["muted"], lw=1.2, zorder=4)
    ax.text(1.02, y, "裡面 1 個極限點", ha="left", va="center", fontsize=8.0, color=PALETTE["muted"])

    # Row 0: ω² -> ω copies packed in [1 - 2^{-k}, 1 - 2^{-(k+1)})
    y = 0.0
    for k in range(6):
        lo = 1.0 - 2.0 ** (-k)
        hi = 1.0 - 2.0 ** (-(k + 1))
        width = hi - lo
        xs_k = [lo + width * (1.0 - 2.0 ** (-n)) for n in range(10)]
        for i, xv in enumerate(xs_k):
            h = 0.18 if i == 0 else 0.10
            lw = 1.9 if i == 0 else 0.75
            c = PALETTE["accent"] if i == 0 else PALETTE["muted"]
            ax.plot([xv, xv], [y - h, y + h], color=c, lw=lw, zorder=3)
    for k, lbl in [(0, "0"), (1, r"$\omega$"), (2, r"$\omega \cdot 2$"), (3, r"$\omega \cdot 3$")]:
        lo = 1.0 - 2.0 ** (-k)
        ax.text(lo, y + 0.25, lbl, ha="center", va="bottom", fontsize=8.8, fontweight=600, color=PALETTE["accent"] if k > 0 else PALETTE["muted"])
    ax.text(0.955, y + 0.25, "⋯", ha="center", va="bottom", fontsize=10, color=PALETTE["accent"])
    ax.scatter([1.0], [y], s=42, facecolor=PALETTE["bg"], edgecolor=PALETTE["muted"], lw=1.2, zorder=4)
    ax.text(1.02, y, "無窮個極限點", ha="left", va="center", fontsize=8.0, color=PALETTE["muted"])

    # Axis ticks along bottom for [0, 1]
    ax.set_xlim(-0.22, 1.24)
    ax.set_ylim(-0.55, 3.62)
    ax.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticklabels(["0", "0.25", "0.5", "0.75", "1"])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("實數區間 [0, 1) 上的保序映射位置", fontsize=9.8, color=PALETTE["ink"], labelpad=8)

    save_figure(fig, OUT_DIR / "fig08-ordinal-embedding.png", strict_glyphs=True, tight_rect=(0, 0, 1, 0.91))


def build_fig11_cumulative_hierarchy():
    apply_editorial_style()
    fig, (ax_cone, ax_bar) = plt.subplots(
        1, 2, figsize=(9.4, 4.9), dpi=220, gridspec_kw={"width_ratios": [1.15, 1.0]}
    )
    fig.patch.set_facecolor(PALETTE["bg"])

    fig.suptitle(
        r"累積階層 $V$：集合宇宙的逐層生長與冪集爆炸",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )

    # ---- Left panel: nested cumulative cone ----
    ax_cone.set_facecolor(PALETTE["bg"])
    ax_cone.set_title(
        r"由下往上逐層定義：$V_{\alpha+1} = \mathcal{P}(V_\alpha)$",
        loc="left",
        fontsize=10,
        color=PALETTE["muted"],
        pad=10,
    )

    # Draw expanding trapezoid bands representing V_1..V_4, V_omega, V_{omega+1}, V_{omega+2}
    levels = [
        (0.0, 0.30, "V₀ = ∅", "", "#ebe5d8"),
        (0.62, 0.62, "V₁", "|V₁| = 1", "#dce6f0"),
        (1.24, 0.94, "V₂", "|V₂| = 2", "#cfe0ee"),
        (1.86, 1.26, "V₃", "|V₃| = 4", "#bfd7eb"),
        (2.48, 1.58, "V₄", "|V₄| = 16", "#a8cbe6"),
        (3.18, 1.94, r"$V_\omega$", "所有遺傳有限集", "#f4e5d3"),
        (3.90, 2.31, r"$V_{\omega+1}$", r"$\mathbb{N}$ 在此層出現", "#ecd2b4"),
        (4.62, 2.68, r"$V_{\omega+2}$", r"$\mathcal{P}(\mathbb{N}),\ \mathbb{R}$ 在此層", "#e3ba90"),
    ]

    # Dashed cone outer boundary
    ax_cone.plot([-0.30, -2.90], [0, 5.05], color=PALETTE["muted"], lw=1.1, linestyle="--", alpha=0.65, zorder=1)
    ax_cone.plot([0.30, 2.90], [0, 5.05], color=PALETTE["muted"], lw=1.1, linestyle="--", alpha=0.65, zorder=1)

    for i in range(1, len(levels)):
        y0, w0, _, _, _ = levels[i - 1]
        y1, w1, lbl, note, fc = levels[i]
        poly = patches.Polygon(
            [(-w0, y0), (w0, y0), (w1, y1), (-w1, y1)],
            closed=True,
            facecolor=fc,
            edgecolor=PALETTE["bg"],
            lw=1.3,
            zorder=2,
        )
        ax_cone.add_patch(poly)
        yc = (y0 + y1) / 2
        if note:
            ax_cone.text(-0.22, yc, lbl, ha="right", va="center", fontsize=8.8, fontweight=700, color=PALETTE["ink"], zorder=4)
            ax_cone.text(-0.08, yc, note, ha="left", va="center", fontsize=7.9, color=PALETTE["muted"], zorder=4)
        else:
            ax_cone.text(0, yc, lbl, ha="center", va="center", fontsize=8.8, fontweight=700, color=PALETTE["ink"], zorder=4)

    # V_0 dot at apex
    ax_cone.scatter([0], [0.0], s=44, facecolor=PALETTE["accent"], edgecolor="#ffffff", lw=1.0, zorder=5)
    ax_cone.text(0.24, -0.05, r"$V_0 = \emptyset$（0 個元素）", ha="left", va="top", fontsize=8.5, fontweight=600, color=PALETTE["accent"])

    # Open top label
    ax_cone.text(0, 5.02, "⋯ 向上永無止境（沒有全集）⋯", ha="center", va="bottom", fontsize=8.5, color=PALETTE["muted"], fontweight=600)

    ax_cone.set_xlim(-3.0, 3.0)
    ax_cone.set_ylim(-0.45, 5.45)
    ax_cone.axis("off")

    # ---- Right panel: finite |V_n| on log10 scale ----
    ax_bar.set_facecolor(PALETTE["bg"])
    ax_bar.set_title(
        r"有限層基數 $|V_n| = 2^{|V_{n-1}|}$（對數座標）",
        loc="left",
        fontsize=10,
        color=PALETTE["muted"],
        pad=10,
    )
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)
    ax_bar.spines["left"].set_color(PALETTE["grid"])
    ax_bar.spines["bottom"].set_color(PALETTE["muted"])
    ax_bar.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)

    ns = [0, 1, 2, 3, 4, 5]
    exact = [0, 1, 2, 4, 16, 65536]
    # Use log10(val) for >=1 and small height 0.05 placeholder for 0 so V_0 is visible
    heights = [0.0, 0.08, np.log10(2), np.log10(4), np.log10(16), np.log10(65536)]
    bar_colors = [PALETTE["grid"], PALETTE["blue"], PALETTE["blue"], PALETTE["blue"], PALETTE["teal"], PALETTE["accent"]]

    bars = ax_bar.bar(ns, heights, width=0.58, color=bar_colors, edgecolor=PALETTE["bg"], lw=0.8, zorder=3)
    for n, val, h in zip(ns, exact, heights):
        lbl = f"{val:,}"
        y_txt = max(h, 0.05) + 0.14
        ax_bar.text(
            n,
            y_txt,
            lbl,
            ha="center",
            va="bottom",
            fontsize=8.6,
            fontweight=700 if n == 5 else 600,
            color=PALETTE["accent"] if n == 5 else PALETTE["ink"],
        )

    # Note about V_6
    ax_bar.text(
        0.04,
        0.84,
        r"下一層 $|V_6| = 2^{65536}$" + "\n約有 19,729 位十進位數字",
        transform=ax_bar.transAxes,
        fontsize=8.4,
        color=PALETTE["accent"],
        va="top",
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["accent"], lw=0.9),
    )

    ax_bar.set_xticks(ns)
    ax_bar.set_xticklabels([f"$V_{n}$" for n in ns], fontsize=9.8, color=PALETTE["ink"])
    ax_bar.set_ylim(0, 5.75)
    ax_bar.set_yticks([0, 1, 2, 3, 4, 5])
    ax_bar.set_yticklabels(["1", "10", "100", "1k", "10k", "100k"], fontsize=8.8)
    ax_bar.set_ylabel("元素個數（對數刻度）", fontsize=9.5, color=PALETTE["ink"], labelpad=4)

    save_figure(fig, OUT_DIR / "fig11-cumulative-hierarchy.png", strict_glyphs=True, tight_rect=(0, 0, 1, 0.91))


def main():
    build_fig03_diagonal_grid()
    build_fig05_interval_bijection()
    build_fig08_ordinal_embedding()
    build_fig11_cumulative_hierarchy()
    print(f"Generated 4 figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
