"""Generate publication-grade editorial figures for qgen 《問題誕生之前》.

Run from repo root:
    python3 books/question-genesis/build_figures.py
"""

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402

OUT_DIR = ROOT / "book-src/figures"


def build_fig07_m31_rotation():
    """ch07: Vera Rubin's flat M31 rotation curve vs predicted Keplerian falloff."""
    # Exact representative data points cited in ch07 (3.0–24.0 kpc, ~200 km/s)
    r_obs = np.array([3.0, 8.5, 12.0, 15.0, 16.0, 20.0, 24.0])
    v_obs = np.array([195, 220, 210, 210, 225, 215, 205])

    # Smooth Keplerian curve anchored near inner peak (v = 220 km/s at r = 5 kpc)
    r_kep = np.linspace(5.0, 25.0, 200)
    v_kep = 220.0 * np.sqrt(5.0 / r_kep)

    # Interpolated flat curve for shading gap (5–24 kpc)
    r_fill = np.linspace(5.0, 24.0, 200)
    v_obs_interp = np.interp(r_fill, r_obs, v_obs)
    v_kep_interp = 220.0 * np.sqrt(5.0 / r_fill)

    fig, ax = new_figure(
        "仙女座星系（M31）旋轉曲線：實測平坦 vs 克卜勒預期",
        "Rubin & Ford (1970) 觀測 67 個 Hα 發射區（3–24 kpc）｜可見星光衰減，外圍速度卻拒絕下滑",
        figsize=(8.6, 4.7),
    )

    ax.fill_between(
        r_fill,
        v_kep_interp,
        v_obs_interp,
        color=PALETTE["wash"],
        alpha=0.95,
        zorder=1,
        label="理論缺口 → 額外隱形質量 M(r) ∝ r",
    )
    ax.plot(
        r_kep,
        v_kep,
        color=PALETTE["muted"],
        lw=2.0,
        ls="--",
        zorder=2,
        label="克卜勒預期：v ∝ 1/√r（僅計發光星體）",
    )
    ax.plot(
        r_obs,
        v_obs,
        color=PALETTE["blue"],
        lw=2.5,
        marker="o",
        markersize=7,
        markerfacecolor="#ffffff",
        markeredgewidth=2.1,
        zorder=3,
        label="M31 實測發射區速度（代表性測點）",
    )

    # Annotate key points cleanly without overlap
    ax.annotate(
        "205 km/s\n(24 kpc)",
        xy=(24.0, 205),
        xytext=(21.3, 242),
        fontsize=9,
        color=PALETTE["blue"],
        fontweight=600,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.0),
    )
    ax.annotate(
        "預期跌至 ~100 km/s",
        xy=(24.0, 220.0 * np.sqrt(5.0 / 24.0)),
        xytext=(19.2, 72),
        fontsize=9,
        color=PALETTE["muted"],
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )
    ax.text(
        16.8,
        158,
        "看不見的質量差\n（暗物質暈）",
        fontsize=9.2,
        color=PALETTE["accent"],
        fontweight=600,
        ha="center",
        va="center",
    )

    ax.set_xlim(1.5, 26.0)
    ax.set_ylim(50, 285)
    ax.set_xlabel("距星系中心半徑 r（千秒差距, kpc）", fontsize=10)
    ax.set_ylabel("軌道旋轉速度 v（km/s）", fontsize=10)
    ax.legend(loc="lower left", frameon=False, fontsize=8.8)
    return save_figure(fig, OUT_DIR / "fig07-m31-rotation.png", strict_glyphs=True)


def build_fig10_richardson_coastline():
    """ch10: Richardson log-log coastline length vs ruler step size."""
    eps = np.geomspace(10, 1000, 100)
    # Normalize all curves at ε = 1000 km for clear visual slope comparison
    base = 1000.0
    l_britain = base * (eps / 1000.0) ** (1.0 - 1.25)  # D ≈ 1.25
    l_sa = base * (eps / 1000.0) ** (1.0 - 1.02)       # D ≈ 1.02
    l_circle = np.full_like(eps, base)                 # D = 1.00

    fig, ax = new_figure(
        "理查森效應：尺規越短，海岸線越長",
        "雙對數座標下的冪律 L(ε) ∝ ε^(1−D)｜橫軸與縱軸皆為對數刻度（以 ε = 1,000 km 為基準歸一化）",
        figsize=(8.6, 4.7),
    )
    ax.grid(True, which="both", axis="y", color=PALETTE["grid"], lw=0.7, zorder=0)

    ax.plot(
        eps,
        l_britain,
        color=PALETTE["accent"],
        lw=2.6,
        label="英國西海岸（崎嶇礁岸）  D ≈ 1.25",
    )
    ax.plot(
        eps,
        l_sa,
        color=PALETTE["blue"],
        lw=2.2,
        ls="-",
        label="南非海岸（平緩海岸）      D ≈ 1.02",
    )
    ax.plot(
        eps,
        l_circle,
        color=PALETTE["muted"],
        lw=1.8,
        ls="--",
        label="平滑圓周（歐氏幾何）      D = 1.00",
    )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(8.5, 1250)
    ax.set_ylim(750, 4400)

    # Clear tick formatting
    ax.set_xticks([10, 50, 100, 500, 1000])
    ax.set_xticklabels(["10", "50", "100", "500", "1,000"])
    ax.set_yticks([1000, 1500, 2000, 3000, 4000])
    ax.set_yticklabels(["1.0×", "1.5×", "2.0×", "3.0×", "4.0×"])

    # Highlight value at ε = 10 km
    val_10 = float(l_britain[0])
    ax.scatter([10], [val_10], color=PALETTE["accent"], s=45, zorder=4)
    ax.annotate(
        f"步長縮小百倍\n總長度膨脹至 {val_10 / base:.2f}×",
        xy=(10, val_10),
        xytext=(24, 3250),
        fontsize=9,
        color=PALETTE["accent"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
    )

    # Arrow indicating ruler refinement direction
    ax.annotate(
        "",
        xy=(14, 835),
        xytext=(160, 835),
        arrowprops=dict(arrowstyle="->", color=PALETTE["ink"], lw=1.2),
    )
    ax.text(55, 865, "尺規更精細 → 長度不收斂", fontsize=8.8, color=PALETTE["ink"], ha="center")

    ax.set_xlabel("分規步長 ε（公里，對數刻度）", fontsize=10)
    ax.set_ylabel("相對總長度 L(ε) / L(1,000 km)", fontsize=10)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    return save_figure(fig, OUT_DIR / "fig10-richardson-coastline.png", strict_glyphs=True)


def build_fig13_wald_bomber_density():
    """ch13: Horizontal bar chart of returning WWII bomber bullet-hole density."""
    zones = [
        "其餘部位（含主機翼）\nRest of plane",
        "機身主體\nFuselage",
        "燃油系統\nFuel system",
        "發動機\nEngines",
    ]
    densities = [1.80, 1.73, 1.55, 1.11]
    colors = [PALETTE["grid"], PALETTE["muted"], PALETTE["blue"], PALETTE["red"]]

    fig, ax = new_figure(
        "返航轟炸機彈孔密度：彈孔最少處最該加裝甲",
        "經典教學算例（Ellenberg, 2014 轉述瓦爾德原理）｜單位：每平方英尺平均彈孔數（僅計生還返航機）",
        figsize=(8.6, 4.3),
        y_grid=False,
    )
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    y_pos = np.arange(len(zones))
    bars = ax.barh(y_pos, densities, height=0.58, color=colors, edgecolor="none", zorder=3)

    for i, (bar, val) in enumerate(zip(bars, densities)):
        text_color = PALETTE["red"] if i == 3 else PALETTE["ink"]
        ax.text(
            val + 0.035,
            bar.get_y() + bar.get_height() / 2,
            f"{val:.2f}",
            va="center",
            ha="left",
            fontsize=10.5,
            fontweight=600,
            color=text_color,
        )

    # Callout on engines bar (stop arrow cleanly to the right of the "1.11" label)
    ax.annotate(
        "生還樣本彈孔最少 → 致命率最高\n（中彈者多已墜毀，無法進入統計）\n優先加裝防彈裝甲",
        xy=(1.33, 3.0),
        xytext=(1.88, 2.82),
        fontsize=8.8,
        color=PALETTE["red"],
        fontweight=600,
        va="center",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#fdf3f1", edgecolor=PALETTE["red"], lw=1.0),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.2),
    )

    ax.set_yticks(y_pos)
    ax.set_yticklabels(zones, fontsize=9.8, color=PALETTE["ink"])
    ax.invert_yaxis()
    ax.set_xlim(0, 2.85)
    ax.set_xlabel("生還飛機每平方英尺平均彈孔數", fontsize=10)
    return save_figure(fig, OUT_DIR / "fig13-wald-bomber-density.png", strict_glyphs=True)


def build_fig14_average_pilot():
    """ch14: Step/decay chart of Gilbert Daniels's 4,063-pilot 10-dimension collapse."""
    dims = np.arange(1, 11)
    counts = np.array([1055, 302, 143, 73, 28, 12, 6, 3, 1, 0])
    pcts = [26.0, 7.4, 3.5, 1.8, 0.7, 0.3, 0.15, 0.07, 0.02, 0.0]
    labels = [
        "1\n身高",
        "2\n+胸圍",
        "3\n+袖長",
        "4\n+胯下長",
        "5\n+坐高",
        "6\n+臀圍",
        "7\n+膝高",
        "8\n+肘高",
        "9\n+大腿圍",
        "10\n+腰圍",
    ]

    fig, ax = new_figure(
        "「平均人」的崩塌：4,063 名飛行員跨維度篩選",
        "Daniels (1952) 美國空軍體測｜每項維度寬鬆取均值 ±0.3σ（約中央 23.6%），十項全符合者為 0 人",
        figsize=(8.6, 4.7),
    )

    bar_colors = [PALETTE["blue"]] * 9 + [PALETTE["red"]]
    ax.bar(dims, counts, width=0.64, color=bar_colors, alpha=0.88, zorder=3)
    ax.plot(dims, counts, color=PALETTE["ink"], lw=1.6, marker="o", markersize=4.5, zorder=4)

    # Annotate counts cleanly above every bar (avoiding the descending line on bar 2)
    for d, c, p in zip(dims, counts, pcts):
        if d == 1:
            txt = f"{c:,} 人\n({p:.1f}%)"
            x, y, ha = d, c + 30, "center"
        elif d == 2:
            txt = f"{c} 人\n({p:.1f}%)"
            x, y, ha = d + 0.16, c + 48, "left"
        elif d == 3:
            txt = f"{c} 人\n({p:.1f}%)"
            x, y, ha = d + 0.08, c + 34, "center"
        elif d == 10:
            txt = "0 人\n(0.0%)"
            x, y, ha = d, c + 32, "center"
        else:
            txt = f"{c}"
            x, y, ha = d, c + 24, "center"
        color = PALETTE["red"] if d == 10 else PALETTE["ink"]
        ax.text(
            x,
            y,
            txt,
            ha=ha,
            va="bottom",
            fontsize=8.3 if d in (1, 2, 3, 10) else 8.5,
            fontweight=600 if d in (1, 10) else 400,
            color=color,
        )

    ax.annotate(
        "十項維度全部落在平均區間：\n整整 0 人（徹底歸零）",
        xy=(10, 8),
        xytext=(7.3, 620),
        fontsize=9.3,
        color=PALETTE["red"],
        fontweight=600,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#fdf3f1", edgecolor=PALETTE["red"], lw=1.0),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.2, connectionstyle="arc3,rad=0.18"),
    )

    ax.set_xticks(dims)
    ax.set_xticklabels(labels, fontsize=8.8, color=PALETTE["ink"])
    ax.set_xlim(0.4, 10.6)
    ax.set_ylim(0, 1260)
    ax.set_ylabel("累計符合「平均」之飛行員人數", fontsize=10)
    ax.set_xlabel("累計檢驗的身體維度數", fontsize=10)
    return save_figure(fig, OUT_DIR / "fig14-average-pilot.png", strict_glyphs=True)


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    outputs = [
        build_fig07_m31_rotation(),
        build_fig10_richardson_coastline(),
        build_fig13_wald_bomber_density(),
        build_fig14_average_pilot(),
    ]
    for path in outputs:
        print(f"Saved: {path}")


if __name__ == "__main__":
    main()
