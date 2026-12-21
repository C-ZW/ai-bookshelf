"""Generate publication-grade editorial figures for 《錯誤理論的解剖》 (wrong).

All numbers are taken strictly from book-src/ch02, ch10, ch17, and ch18.
Uses shared styling from tools/md-reader/plot_style.py with strict_glyphs=True.
"""

import sys
from pathlib import Path

import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
TOOLS_DIR = BOOK_DIR.parents[1] / "tools" / "md-reader"
sys.path.insert(0, str(TOOLS_DIR))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

FIG_DIR = BOOK_DIR / "book-src" / "figures"


def build_fig02_mars_8arcmin():
    """Mars orbit comparison (schematic e=0.093) and the 8' discrepancy vs Tycho's 1–2' precision."""
    apply_editorial_style()
    fig, (ax_orb, ax_bar) = plt.subplots(
        1,
        2,
        figsize=(9.2, 4.45),
        dpi=220,
        gridspec_kw={"width_ratios": [1.0, 1.18], "wspace": 0.34},
    )
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "火星軌道：為何 8 角分的誤差殺死了圓形軌道",
        x=0.035,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.035,
        0.878,
        "圓形均衡點模型在八分點（octant）留下的 8′ 殘差，遠大於第谷 1–2′ 的觀測精度（ch02）",
        ha="left",
        fontsize=9.6,
        color=PALETTE["muted"],
    )

    # --- Left panel: Schematic orbit geometry ---
    ax_orb.set_facecolor(PALETTE["bg"])
    ax_orb.set_aspect("equal")
    ax_orb.axis("off")

    theta = np.linspace(0, 2 * np.pi, 400)
    a = 1.0
    # Visual exaggeration so readers can actually see elliptical deviation from circle
    e_vis = 0.30
    b_vis = a * np.sqrt(1 - e_vis**2)
    c_vis = a * e_vis

    # Reference circle centered at origin
    cx = a * np.cos(theta)
    cy = a * np.sin(theta)
    # Ellipse with focus at (+c_vis, 0) -> center at (0, 0)
    ex = a * np.cos(theta)
    ey = b_vis * np.sin(theta)

    ax_orb.plot(cx, cy, ls="--", lw=1.6, color=PALETTE["muted"], label="參考正圓軌道（圓形模型）", zorder=2)
    ax_orb.plot(ex, ey, lw=2.3, color=PALETTE["blue"], label="克卜勒橢圓軌道（真實形狀）", zorder=3)

    # Highlight octant points (45 deg, 135 deg, 225 deg, 315 deg)
    oct_angles = np.deg2rad([45, 135, 225, 315])
    ox_e = a * np.cos(oct_angles)
    oy_e = b_vis * np.sin(oct_angles)
    ox_c = a * np.cos(oct_angles)
    oy_c = a * np.sin(oct_angles)
    for k in range(4):
        ax_orb.plot(
            [ox_e[k], ox_c[k]],
            [oy_e[k], oy_c[k]],
            color=PALETTE["red"],
            lw=2.0,
            zorder=4,
        )
        ax_orb.scatter([ox_e[k]], [oy_e[k]], color=PALETTE["blue"], s=24, zorder=5)
        ax_orb.scatter([ox_c[k]], [oy_c[k]], color=PALETTE["red"], s=24, zorder=5)

    # Sun at focus (+c_vis, 0) and center O
    ax_orb.scatter([c_vis], [0], s=140, color=PALETTE["accent"], edgecolor="#ffffff", lw=1.2, zorder=6)
    ax_orb.text(c_vis, -0.17, "太陽\n(焦點)", ha="center", va="top", fontsize=8.3, color=PALETTE["accent"], fontweight=600)
    ax_orb.scatter([0], [0], s=26, color=PALETTE["muted"], marker="+", zorder=5)
    ax_orb.text(-0.04, -0.12, "圓心 O", ha="right", va="top", fontsize=7.8, color=PALETTE["muted"])

    # Annotate octant gap
    ax_orb.annotate(
        "八分點殘差區\n（偏差最大處）",
        xy=(ox_c[0], 0.5 * (oy_e[0] + oy_c[0])),
        xytext=(0.76, 1.07),
        ha="center",
        fontsize=8.2,
        color=PALETTE["red"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.2),
    )

    ax_orb.set_xlim(-1.26, 1.32)
    ax_orb.set_ylim(-1.28, 1.32)
    ax_orb.legend(loc="lower center", bbox_to_anchor=(0.5, -0.06), frameon=False, fontsize=8.0, ncol=1)
    ax_orb.text(
        0.5,
        -0.19,
        "註：火星真實偏心率 e ≈ 0.093；圖中橢圓扁率為便於辨識略作放大",
        transform=ax_orb.transAxes,
        ha="center",
        fontsize=7.3,
        color=PALETTE["muted"],
    )

    # --- Right panel: Angular error / precision comparison ---
    ax_bar.set_facecolor(PALETTE["bg"])
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)
    ax_bar.spines["left"].set_color(PALETTE["grid"])
    ax_bar.spines["bottom"].set_color(PALETTE["muted"])
    ax_bar.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    labels = [
        "第谷・布拉赫\n觀測精度",
        "克卜勒圓形模型\n八分點殘差",
        "第谷之前\n肉眼星表誤差",
    ]
    y_pos = np.array([0, 1, 2])

    # Subtle vertical band for Tycho's precision (1–2')
    ax_bar.axvspan(1.0, 2.0, color=PALETTE["teal"], alpha=0.14, zorder=1)

    # Tycho range bar (1 to 2 arcmin)
    ax_bar.barh(0, 1.0, left=1.0, height=0.46, color=PALETTE["teal"], zorder=3, alpha=0.92)
    ax_bar.plot([0, 1.0], [0, 0], color=PALETTE["teal"], lw=2.0, ls=":", zorder=2)
    ax_bar.text(2.35, 0, "1–2′", va="center", ha="left", fontsize=9.8, fontweight=600, color=PALETTE["teal"])

    # Kepler 8' residual
    ax_bar.barh(1, 8.0, height=0.46, color=PALETTE["red"], zorder=3, alpha=0.92)
    ax_bar.text(8.3, 1, "8′（約滿月直徑 1/4）", va="center", ha="left", fontsize=9.2, fontweight=600, color=PALETTE["red"])

    # Pre-Tycho ~10'+ error
    ax_bar.barh(2, 10.0, height=0.46, color=PALETTE["muted"], zorder=3, alpha=0.58)
    ax_bar.text(10.3, 2, "約 10′ 以上", va="center", ha="left", fontsize=9.2, color=PALETTE["muted"])

    # Arrow highlighting 8' vs 1-2' gap
    ax_bar.annotate(
        "",
        xy=(8.0, 0.50),
        xytext=(2.0, 0.50),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["ink"], lw=1.3),
    )
    ax_bar.text(5.0, 0.55, "遠超觀測誤差 → 無法靠補丁遮蓋", ha="center", va="bottom", fontsize=7.9, color=PALETTE["ink"])

    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels(labels, fontsize=9.0, color=PALETTE["ink"])
    ax_bar.set_xlim(0, 14.8)
    ax_bar.set_ylim(-0.55, 2.55)
    ax_bar.set_xlabel("角度誤差 / 殘差（角分，1° = 60′；滿月直徑約 30′）", fontsize=8.8, color=PALETTE["muted"])
    ax_bar.set_xticks([0, 2, 4, 6, 8, 10, 12])
    ax_bar.set_xticklabels(["0′", "2′", "4′", "6′", "8′", "10′", "12′"], fontsize=8.6)
    ax_bar.tick_params(axis="y", length=0)

    out = save_figure(fig, FIG_DIR / "fig02-mars-8arcmin.png", tight_rect=(0.01, 0.05, 0.99, 0.85))
    print(f"saved {out}")


def build_fig10_cold_fusion_gap():
    """Log-scale comparison of expected D-D neutron flux vs 1989 measured flux (ch10)."""
    apply_editorial_style()
    fig, ax = new_figure(
        "冷融合「熱量 vs 核灰燼」對帳單：8 到 10 個數量級的鴻溝",
        "宣稱超額熱為數瓦至數十瓦時，標準氘–氘（D–D）核融合預期中子通量 vs 1989 年實測（ch10）",
        figsize=(8.8, 4.35),
        y_grid=False,
    )
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)
    ax.set_xscale("log")

    # Y positions
    y_meas = 0.35
    y_exp = 1.25

    # Expected range: 10^11 to 10^14 neutrons/s
    ax.barh(
        y_exp,
        width=10**14 - 10**11,
        left=10**11,
        height=0.42,
        color=PALETTE["red"],
        alpha=0.88,
        zorder=3,
    )
    ax.scatter([10**11, 10**14], [y_exp, y_exp], color=PALETTE["red"], s=42, zorder=4)
    ax.text(
        10**12.5,
        y_exp + 0.30,
        r"$10^{11}$ 至 $10^{14}$ 個 / 秒",
        ha="center",
        va="bottom",
        fontsize=10.2,
        fontweight=600,
        color=PALETTE["red"],
    )
    ax.text(
        10**12.5,
        y_exp - 0.28,
        "數分鐘內足以致死的輻射劑量",
        ha="center",
        va="top",
        fontsize=8.3,
        color=PALETTE["muted"],
        bbox=dict(facecolor=PALETTE["bg"], edgecolor="none", pad=1.2),
        zorder=4,
    )

    # Measured value: ~10^4 neutrons/s
    ax.barh(
        y_meas,
        width=10**4 - 10**2,
        left=10**2,
        height=0.42,
        color=PALETTE["blue"],
        alpha=0.86,
        zorder=3,
    )
    ax.scatter([10**4], [y_meas], color=PALETTE["blue"], s=58, zorder=4)
    ax.text(
        10**4.25,
        y_meas,
        r"約 $10^{4}$ 個 / 秒（一萬顆）",
        ha="left",
        va="center",
        fontsize=9.8,
        fontweight=600,
        color=PALETTE["blue"],
    )
    ax.text(
        10**4.25,
        y_meas - 0.31,
        "兩人安然出席記者會",
        ha="left",
        va="top",
        fontsize=8.3,
        color=PALETTE["muted"],
    )

    # Gap bracket from 10^4 to 10^11 (text cites exact book figure: 8-10 orders)
    y_gap = 0.78
    ax.plot([10**4, 10**4], [y_meas + 0.22, y_gap + 0.08], ls=":", lw=1.1, color=PALETTE["muted"], zorder=2)
    ax.plot([10**11, 10**11], [y_exp - 0.22, y_gap + 0.08], ls=":", lw=1.1, color=PALETTE["muted"], zorder=2)
    ax.annotate(
        "",
        xy=(10**11, y_gap),
        xytext=(10**4, y_gap),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["ink"], lw=1.6),
        zorder=5,
    )
    ax.text(
        10**7.5,
        y_gap + 0.07,
        "帳面落差：8 到 10 個數量級（一億至一百億倍）",
        ha="center",
        va="bottom",
        fontsize=9.2,
        fontweight=600,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.8),
        zorder=6,
    )

    ax.set_yticks([y_meas, y_exp])
    ax.set_yticklabels(
        [
            "1989 年實測報告\n（弗萊許曼與龐斯）",
            "理論要求\n（標準 D–D 融合）",
        ],
        fontsize=9.5,
        color=PALETTE["ink"],
    )
    ax.tick_params(axis="y", length=0)

    ax.set_xlim(10**2, 10**15.6)
    ax.set_ylim(-0.18, 1.88)
    ticks = [10**2, 10**4, 10**6, 10**8, 10**10, 10**12, 10**14]
    ax.set_xticks(ticks)
    ax.set_xticklabels([rf"$10^{{{int(np.log10(t))}}}$" for t in ticks], fontsize=9.0)
    ax.set_xlabel("中子通量（個 / 秒，對數尺度）", fontsize=9.2, color=PALETTE["muted"])

    fig.text(
        0.04,
        0.025,
        "註：標準 D–D 融合兩條主路徑機率各占約一半：³He + n（3.27 MeV）、³H + p（4.03 MeV）。",
        fontsize=7.8,
        color=PALETTE["muted"],
    )

    out = save_figure(fig, FIG_DIR / "fig10-cold-fusion-gap.png", tight_rect=(0.01, 0.06, 0.99, 0.91))
    print(f"saved {out}")


def build_fig17_blending_vs_particulate():
    """Genetic variance retention across generations t=0..10: blending vs Mendelian particulate (ch17)."""
    apply_editorial_style()
    fig, ax = new_figure(
        "融合遺傳 vs 顆粒遺傳：十代內的族群變異保留率",
        r"融合遺傳每代損失 50% 變異數（$\sigma_t^2 = \sigma_0^2 / 2^t$）；顆粒遺傳在哈代–溫伯格平衡下守恆（ch17）",
        figsize=(8.6, 4.45),
    )

    t = np.arange(0, 11)
    blending = 100.0 / (2.0**t)
    particulate = np.full_like(t, 100.0, dtype=float)

    # Shade lost variance region
    ax.fill_between(t, blending, particulate, color=PALETTE["red"], alpha=0.06, zorder=1)

    ax.plot(
        t,
        particulate,
        color=PALETTE["teal"],
        lw=2.5,
        marker="s",
        markersize=5.2,
        label=r"顆粒遺傳（洗撲克牌模型）：變異數完全守恆（$\sigma_t^2 = \sigma_0^2$）",
        zorder=3,
    )
    ax.plot(
        t,
        blending,
        color=PALETTE["red"],
        lw=2.5,
        marker="o",
        markersize=5.8,
        label=r"融合遺傳（倒油漆模型）：每代砍半（$\sigma_t^2 = \sigma_0^2 / 2^t$）",
        zorder=4,
    )

    # Value labels on blending curve (selected to prevent overlap)
    offsets = {
        0: (0.28, -9.0, "100%"),
        1: (0.28, 3.0, "50%"),
        2: (0.24, 3.5, "25%"),
        3: (0.18, 4.0, "12.5%"),
        4: (0.12, 4.0, "6.25%"),
        5: (0.05, 4.2, "3.125%"),
    }
    for gen, (dx, dy, txt) in offsets.items():
        ax.text(
            gen + dx,
            blending[gen] + dy,
            txt,
            ha="left" if gen == 0 else "center",
            va="bottom",
            fontsize=8.3,
            color=PALETTE["red"],
            fontweight=600,
        )

    # Subtle vertical reference at t=5 (book's 5-generation table)
    ax.axvline(5, color=PALETTE["muted"], ls=":", lw=1.0, zorder=1)
    ax.text(4.88, 52, "第 5 代\n（章節對照表終點）", fontsize=7.8, color=PALETTE["muted"], va="top", ha="right")

    # Callout at t=10
    ax.annotate(
        "第 10 代：1 / 1,024 ≈ 0.098%\n（不到千分之一，幾乎歸零）",
        xy=(10, blending[10]),
        xytext=(7.65, 29),
        ha="center",
        fontsize=8.5,
        fontweight=600,
        color=PALETTE["red"],
        bbox=dict(boxstyle="round,pad=0.30", facecolor=PALETTE["wash"], edgecolor=PALETTE["red"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.3),
    )

    ax.text(5.0, 104.2, "100%（變異不會被洗牌洗掉）", ha="center", va="bottom", fontsize=8.5, color=PALETTE["teal"], fontweight=600)

    ax.set_xticks(t)
    ax.set_xticklabels([f"第 {g} 代" if g in (0, 5, 10) else f"{g}" for g in t], fontsize=8.8)
    ax.set_xlabel("世代數 t", fontsize=9.3, color=PALETTE["muted"])
    ax.set_ylabel("剩餘遺傳變異比例（%）", fontsize=9.3, color=PALETTE["muted"])
    ax.set_ylim(-5, 118)
    ax.set_xlim(-0.35, 10.45)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"], fontsize=8.8)
    ax.legend(loc="center right", bbox_to_anchor=(0.99, 0.68), frameon=False, fontsize=8.6)

    out = save_figure(fig, FIG_DIR / "fig17-blending-vs-particulate.png")
    print(f"saved {out}")


def build_fig18_earth_age_estimates():
    """Log-scale horizontal comparison of historical Earth-age estimates cited in ch18."""
    apply_editorial_style()
    fig, ax = new_figure(
        "地球年齡估計的百年演變（對數尺度）",
        "凱爾文冷卻模型漏掉「地函對流」與「放射性放熱」兩項前提，與現代定年差逾百倍（ch18）",
        figsize=(8.8, 4.55),
        y_grid=False,
    )
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)
    ax.set_xscale("log")

    # Values in millions of years (Ma), taken strictly from ch18
    rows = [
        ("派特森（現代公認）\n隕石鉛同位素定年", 4540, None, None, PALETTE["teal"], "45.4 億年"),
        ("博爾特伍德（1907）\n早期放射性礦石定年", 2200, None, None, PALETTE["blue"], "高達 22 億年"),
        ("凱爾文（1897）\n收緊後上限", 24, 20, 40, PALETTE["red"], "2,000–4,000 萬年（傾向約 2,400 萬）"),
        ("凱爾文（1862）\n固體冷卻模型", 98, 20, 400, PALETTE["accent"], "2,000 萬–4 億年（中心值 9,800 萬）"),
        ("達爾文（1859）\n威爾德侵蝕估算", 300, None, None, PALETTE["muted"], "約 3 億年"),
    ]

    # Plot top-to-bottom chronologically
    rows_plot = list(reversed(rows))
    y_positions = np.arange(len(rows_plot))

    for y, (label, point, lo, hi, color, text_label) in zip(y_positions, rows_plot):
        # Stem from left baseline (10 Ma) to point or lo
        ax.plot([10, point], [y, y], color=color, lw=2.0, alpha=0.35, zorder=2)
        if lo is not None and hi is not None:
            # Uncertainty interval bar
            ax.plot([lo, hi], [y, y], color=color, lw=7.5, alpha=0.38, solid_capstyle="round", zorder=3)
            ax.scatter([lo, hi], [y, y], color=color, s=22, zorder=4)
            ax.scatter([point], [y], color=color, s=78, marker="D", edgecolor="#ffffff", lw=1.0, zorder=5)
            text_x = hi * 1.18
        else:
            ax.scatter([point], [y], color=color, s=86, marker="o", edgecolor="#ffffff", lw=1.0, zorder=5)
            text_x = point * 1.18

        if point >= 2000:
            # Place label to the left for rightmost points with clean background knockout
            ax.text(
                point / 1.24,
                y,
                text_label,
                va="center",
                ha="right",
                fontsize=8.8,
                fontweight=600,
                color=color,
                bbox=dict(facecolor=PALETTE["bg"], edgecolor="none", pad=1.8),
                zorder=6,
            )
        else:
            ax.text(text_x, y, text_label, va="center", ha="left", fontsize=8.6, fontweight=600, color=color)

    # Gap callout between Kelvin 1897 upper bound (40 Ma) and modern (4,540 Ma)
    ax.axvline(40, color=PALETTE["red"], ls=":", lw=1.0, alpha=0.65, zorder=1)
    ax.axvline(4540, color=PALETTE["teal"], ls=":", lw=1.0, alpha=0.65, zorder=1)
    ax.annotate(
        "",
        xy=(4540, 4.42),
        xytext=(40, 4.42),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["ink"], lw=1.3),
        annotation_clip=False,
    )
    ax.text(
        np.sqrt(40 * 4540),
        4.48,
        "現代定年比凱爾文 1897 上限大逾 100 倍",
        ha="center",
        va="bottom",
        fontsize=8.3,
        fontweight=600,
        color=PALETTE["ink"],
    )

    ax.set_yticks(y_positions)
    ax.set_yticklabels([r[0] for r in rows_plot], fontsize=8.9, color=PALETTE["ink"])
    ax.tick_params(axis="y", length=0)

    ax.set_xlim(10, 9000)
    ax.set_ylim(-0.55, 4.82)
    xticks = [10, 30, 100, 300, 1000, 3000, 4540]
    xlabels = ["1,000 萬", "3,000 萬", "1 億", "3 億", "10 億", "30 億", "45.4 億"]
    ax.set_xticks(xticks)
    ax.set_xticklabels(xlabels, fontsize=8.4)
    ax.set_xlabel("估計地球 / 礦石年齡（年，對數尺度）", fontsize=9.2, color=PALETTE["muted"])

    out = save_figure(fig, FIG_DIR / "fig18-earth-age-estimates.png", tight_rect=(0.01, 0.03, 0.99, 0.91))
    print(f"saved {out}")


def main():
    build_fig02_mars_8arcmin()
    build_fig10_cold_fusion_gap()
    build_fig17_blending_vs_particulate()
    build_fig18_earth_age_estimates()
    print("All 4 figures built successfully.")


if __name__ == "__main__":
    main()
