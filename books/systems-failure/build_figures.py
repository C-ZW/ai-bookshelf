"""Generate publication-grade editorial figures for 《正常意外》 (systems-failure).

Outputs PNGs to books/systems-failure/book-src/figures/ using the shared
tools/md-reader/plot_style.py stylesheet.
"""

import sys
from pathlib import Path

import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
REPO_ROOT = BOOK_DIR.parents[1]
sys.path.insert(0, str(REPO_ROOT / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

FIG_DIR = BOOK_DIR / "book-src/figures"


def build_fig01_perrow():
    """Fig 01: Perrow (1984) 2D quadrant — interactive complexity x tight coupling."""
    fig, ax = new_figure(
        "Perrow 正常意外二維象限：本書代表事故落點",
        "越往右上（高互動複雜度 × 緊耦合），事故越是系統內建性質（示意座標，非精確量化）",
        figsize=(8.8, 5.4),
        y_grid=False,
    )

    # Quadrant background tint: highlight top-right ("正常意外的家")
    ax.axvspan(0.5, 1.0, ymin=0.5, ymax=1.0, color=PALETTE["red"], alpha=0.07, zorder=0)
    ax.axvspan(0.0, 0.5, ymin=0.0, ymax=0.5, color=PALETTE["teal"], alpha=0.04, zorder=0)

    # Center dividers
    ax.axhline(0.5, color=PALETTE["muted"], lw=1.0, ls="--", alpha=0.6, zorder=1)
    ax.axvline(0.5, color=PALETTE["muted"], lw=1.0, ls="--", alpha=0.6, zorder=1)

    # Quadrant titles
    q_kw = dict(fontsize=9.5, color=PALETTE["muted"], fontweight=600, alpha=0.9)
    ax.text(0.03, 0.94, "緊耦合 × 低互動複雜度", **q_kw)
    ax.text(0.97, 0.94, "緊耦合 × 高互動複雜度\n「正常意外的家」", ha="right", va="top",
            fontsize=9.5, color=PALETTE["red"], fontweight=600)
    ax.text(0.03, 0.05, "鬆耦合 × 低互動複雜度", **q_kw)
    ax.text(0.97, 0.05, "鬆耦合 × 高互動複雜度", ha="right", **q_kw)

    # Representative cases: (x=complexity, y=coupling, label, color, dx, dy, ha)
    cases = [
        # Classical reference benchmarks (muted)
        (0.18, 0.72, "水壩／鐵路", PALETTE["muted"], 0, 12, "center"),
        (0.17, 0.25, "製造業／郵局", PALETTE["muted"], 0, 12, "center"),
        (0.75, 0.24, "大學／研發機構", PALETTE["muted"], 0, 12, "center"),
        # Book cases (top-right & neighbors)
        (0.84, 0.81, "車諾比 (ch17)", PALETTE["red"], 10, 0, "left"),
        (0.74, 0.79, "三哩島 (ch16)", PALETTE["red"], -10, 0, "right"),
        (0.91, 0.73, "閃電崩盤 (ch11)", PALETTE["accent"], -10, 0, "right"),
        (0.70, 0.69, "Cloudflare (ch10)", PALETTE["accent"], -10, 0, "right"),
        (0.87, 0.63, "CrowdStrike (ch13)", PALETTE["accent"], -10, 0, "right"),
        (0.65, 0.61, "737 MAX (ch04)", PALETTE["blue"], -10, 0, "right"),
        (0.58, 0.82, "挑戰者號 (ch14)", PALETTE["purple"], 0, 11, "center"),
        (0.56, 0.55, "德州電網 (ch12)", PALETTE["blue"], 10, 0, "left"),
        (0.36, 0.58, "金姆利滑翔機 (ch07)", PALETTE["teal"], 0, 11, "center"),
        (0.31, 0.38, "VSE 截斷 (ch21)", PALETTE["teal"], 0, 12, "center"),
        (0.46, 0.86, "阿波羅 11〔正面〕\n(ch22)", PALETTE["teal"], -10, -4, "right"),
    ]

    for x, y, label, color, dx, dy, ha in cases:
        is_ref = color == PALETTE["muted"]
        marker = "D" if "正面" in label else ("s" if is_ref else "o")
        size = 42 if is_ref else 68
        ax.scatter(x, y, s=size, color=color, marker=marker, zorder=4,
                   edgecolors=PALETTE["bg"], linewidths=1.2)
        ax.annotate(
            label,
            (x, y),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha,
            va="center",
            fontsize=8.3 if not is_ref else 8.0,
            fontweight=600 if not is_ref else 400,
            color=PALETTE["ink"] if not is_ref else PALETTE["muted"],
            zorder=5,
        )

    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.set_xticks([0.1, 0.5, 0.9])
    ax.set_xticklabels(["低（線性、可預測）", "中", "高（非線性、非預期交互）"], fontsize=9)
    ax.set_yticks([0.1, 0.5, 0.9])
    ax.set_yticklabels(["鬆\n（有緩衝）", "中", "緊\n（無餘裕）"], fontsize=9)
    ax.set_xlabel("互動複雜度（Interactive Complexity）", fontsize=10.5, labelpad=8, color=PALETTE["ink"])
    ax.set_ylabel("耦合度（Coupling）", fontsize=10.5, labelpad=8, color=PALETTE["ink"])
    ax.spines["left"].set_color(PALETTE["muted"])
    ax.spines["bottom"].set_color(PALETTE["muted"])

    return save_figure(fig, FIG_DIR / "fig01-perrow-quadrant.png", tight_rect=(0.01, 0.01, 0.99, 0.91))


def build_fig10_regex():
    """Fig 10: Regex backtracking step growth (log scale)."""
    fig, ax = new_figure(
        "Regex 比對步數對數曲線：線性 vs 多項式 vs 指數爆炸",
        "「比不中」的輸入長度 n 增加時，不同引擎與量詞結構的工作量成長對照（對數 y 軸，理論量級示意）",
        figsize=(8.6, 4.7),
    )

    n = np.arange(1, 31)
    dfa_linear = 2 * n + 1
    poly_overlap = 1.3 * (n ** 2) + 6 * n + 10  # matches ~23 @ n=3, ~555 @ n=20 order of magnitude
    poly_cubic = 0.65 * (n ** 3) + 20           # ~5,353 @ n=20 order of magnitude
    exp_nested = 2.0 ** n

    ax.plot(n, dfa_linear, color=PALETTE["teal"], lw=2.3, label="DFA / RE2（線性 O(n)）")
    ax.plot(n, poly_overlap, color=PALETTE["blue"], lw=2.3, label=".*.*=.* 重疊量詞（約多項式 O(n²)）")
    ax.plot(n, poly_cubic, color=PALETTE["accent"], lw=2.1, ls="--", label=".*.*=.*; 變體（更高次多項式）")
    ax.plot(n, exp_nested, color=PALETTE["red"], lw=2.3, label="(a+)+ 巢狀量詞（指數 O(2^n)）")

    # Highlight Cloudflare postmortem anchor points (approximate n from text table)
    ax.scatter([3, 20], [23, 555], color=PALETTE["blue"], s=44, zorder=5,
               edgecolors=PALETTE["bg"], linewidths=1.0)
    ax.annotate("x=x → 23 步", (3, 23), xytext=(10, -22), textcoords="offset points",
                fontsize=8.2, color=PALETTE["blue"], fontweight=600)
    ax.annotate("20 個 x → 555 步", (20, 555), xytext=(-6, -16), textcoords="offset points",
                ha="right", fontsize=8.2, color=PALETTE["blue"], fontweight=600)

    ax.scatter([20], [5353], color=PALETTE["accent"], s=44, zorder=5,
               edgecolors=PALETTE["bg"], linewidths=1.0)
    ax.annotate("帶分號變體 → 5,353 步", (20, 5353), xytext=(-10, 8), textcoords="offset points",
                ha="right", fontsize=8.2, color=PALETTE["accent"], fontweight=600)

    ax.set_yscale("log")
    ax.set_ylim(1, 2e9)
    ax.set_xlim(1, 30.5)
    ax.set_xlabel("輸入字串長度 n（字元數）", fontsize=10, color=PALETTE["ink"])
    ax.set_ylabel("回溯／比對步數（對數刻度）", fontsize=10, color=PALETTE["ink"])

    # Horizontal CPU-timeout hint line
    ax.axhline(1e6, color=PALETTE["muted"], lw=1.0, ls=":", alpha=0.8, zorder=1)
    ax.text(1.5, 1.4e6, "示意：單一請求 CPU 明顯卡頓門檻（百萬步量級）", fontsize=7.9, color=PALETTE["muted"])

    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"],
              edgecolor=PALETTE["grid"], fontsize=8.5)

    return save_figure(fig, FIG_DIR / "fig10-regex-backtracking.png", tight_rect=(0.01, 0.01, 0.99, 0.91))


def build_fig14_challenger():
    """Fig 14: Challenger O-ring distress vs launch temperature (survivorship bias)."""
    # Canonical 23 prior shuttle flights (field-joint primary O-rings distressed)
    temps_no_dmg = np.array([66, 67, 67, 67, 68, 69, 70, 70, 72, 73, 75, 76, 76, 78, 79, 81])
    cnt_no_dmg = np.zeros_like(temps_no_dmg)

    temps_dmg = np.array([53, 57, 58, 63, 70, 70, 75])
    cnt_dmg = np.array([2, 1, 1, 1, 1, 1, 1])

    # Small deterministic y-jitter only for overlapping zero points so each flight is visible
    y_no_dmg_vis = cnt_no_dmg + np.array([
        0.00, -0.04, 0.00, 0.04, 0.00, 0.00, -0.03, 0.03,
        0.00, 0.00, 0.00, -0.03, 0.03, 0.00, 0.00, 0.00
    ])
    # Slight x-jitter for two flights at 70°F with 1 incident
    temps_dmg_vis = np.array([53.0, 57.0, 58.0, 63.0, 69.7, 70.3, 75.0])

    fig, axes = None, None
    import matplotlib.pyplot as plt
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.3), dpi=220, sharey=True)
    fig.patch.set_facecolor(PALETTE["bg"])

    fig.suptitle(
        "挑戰者號 O-ring 損傷 vs 發射溫度：把「零損傷」丟掉會看見什麼？",
        x=0.035, y=0.965, ha="left", fontsize=12.8, fontweight=600, color=PALETTE["ink"],
    )
    fig.text(
        0.035, 0.885,
        "先前 23 次太空梭發射紀錄（依 Rogers 委員會／標準 O-ring 資料集示意，主環熱損傷次數）",
        fontsize=9.3, color=PALETTE["muted"],
    )

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)
        ax.set_ylim(-0.25, 2.55)
        ax.set_yticks([0, 1, 2])
        ax.set_xlabel("發射時氣溫（°F）", fontsize=9.5, color=PALETTE["ink"])

    # Left panel: Only damaged flights (survivorship / selection bias)
    ax1.set_title("只看有損傷的 7 次飛行（偏差視角）", loc="left", fontsize=10, color=PALETTE["muted"], pad=8)
    ax1.scatter(temps_dmg_vis, cnt_dmg, s=66, color=PALETTE["accent"], zorder=4,
                edgecolors=PALETTE["bg"], linewidths=1.1)
    m1, b1 = np.polyfit(temps_dmg, cnt_dmg, 1)
    xs1 = np.linspace(50, 82, 50)
    ax1.plot(xs1, m1 * xs1 + b1, color=PALETTE["accent"], lw=1.6, ls="--", alpha=0.8)
    ax1.text(64.5, 2.34, "趨勢線看似下滑／平緩\n「溫度與損傷無關？」", fontsize=8.4, color=PALETTE["accent"], va="top")
    ax1.set_xlim(49, 84)
    ax1.set_ylabel("單次發射 O-ring 損傷數", fontsize=9.8, color=PALETTE["ink"])

    # Right panel: All 23 flights + 36°F Challenger launch line
    ax2.set_title("放回全部 23 次飛行（含零損傷的 16 次）", loc="left", fontsize=10, color=PALETTE["ink"], pad=8)
    ax2.axvspan(31, 53, color=PALETTE["red"], alpha=0.07, zorder=0)
    ax2.scatter(temps_no_dmg, y_no_dmg_vis, s=52, color=PALETTE["blue"], alpha=0.72, zorder=3,
                edgecolors=PALETTE["bg"], linewidths=0.8, label="零損傷（16 次）")
    ax2.scatter(temps_dmg_vis, cnt_dmg, s=66, color=PALETTE["red"], zorder=4,
                edgecolors=PALETTE["bg"], linewidths=1.1, label="有損傷（7 次）")
    ax2.axvline(53, color=PALETTE["accent"], lw=1.3, ls=":", zorder=2)
    ax2.text(53.6, 2.38, "工程師紅線\n53°F", fontsize=7.9, color=PALETTE["accent"], va="top")
    ax2.axvline(36, color=PALETTE["red"], lw=2.0, ls="--", zorder=2)
    ax2.text(36.7, 2.38, "挑戰者發射\n~36°F\n(無歷史樣本)", fontsize=7.9, color=PALETTE["red"],
             va="top", fontweight=600)
    ax2.set_xlim(31, 84)
    ax2.legend(loc="center right", bbox_to_anchor=(0.99, 0.56), frameon=True,
               facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.0)

    return save_figure(fig, FIG_DIR / "fig14-challenger-orings.png", tight_rect=(0.01, 0.01, 0.99, 0.87))


def build_fig21_vse():
    """Fig 21: VSE Index 22-month silent truncation drift vs 1983-11-28 reset."""
    fig, ax = new_figure(
        "溫哥華證交所指數（VSE）：22 個月的靜默截斷漂移",
        "floor() 單向截斷在高頻重算下累積偏差（軌跡為依起訖基準模擬；1982-01 至 1983-11-28）",
        figsize=(8.8, 4.7),
    )

    months = np.linspace(0, 22.8, 457)  # 0 = 1982-01, 22.8 ~ 1983-11-25
    # Deterministic smooth market oscillation around linear climb from 1000 -> 1009.811 -> 1098.892
    # Wait: ch21 states recalc true value ~1009.811 on Fri 1983-11-25 and Mon 1983-11-28 open = 1098.892.
    # Show steady base reference and drift path accurately anchored at reported points.
    rng = np.random.default_rng(1983)
    market_wave = 18 * np.sin(months * 0.65) + 9 * np.sin(months * 1.9 + 0.4)
    # Taper wave to 0 at t=0 and at t=22.8 so anchor points match exactly
    taper = np.sin(np.pi * months / 22.8)
    true_curve = 1000.0 + (1009.811 - 1000.0) * (months / 22.8) + market_wave * taper
    # Drift grows nearly linearly from 0 to (1009.811 - 524.881) = 484.930
    drift = (1009.811 - 524.881) * (months / 22.8)
    floor_curve = true_curve - drift

    # Add the Monday jump point (1983-11-28 open = 1,098.892)
    m_all = np.append(months, 22.92)
    f_all = np.append(floor_curve, 1098.892)

    ax.fill_between(months, floor_curve, true_curve, color=PALETTE["red"], alpha=0.09,
                    label="靜默累積的單向誤差（最高約 485 點）")
    ax.plot(months, true_curve, color=PALETTE["teal"], lw=2.0, ls="--",
            label="無截斷基準（示意真值軌跡，≈1,009.811）")
    ax.plot(m_all, f_all, color=PALETTE["blue"], lw=2.3,
            label="實際報價（floor() 截斷 → 修正跳回）")

    # Anchor points
    ax.scatter([0], [1000.0], color=PALETTE["ink"], s=42, zorder=5)
    ax.annotate("1982-01\n基值 1,000.000", (0, 1000.0), xytext=(8, 12),
                textcoords="offset points", fontsize=8.1, color=PALETTE["ink"], fontweight=600)

    ax.scatter([22.8], [524.881], color=PALETTE["red"], s=52, zorder=5,
               edgecolors=PALETTE["bg"], linewidths=1.0)
    ax.annotate("1983-11-25 週五收盤\n524.881（監控全綠）", (22.8, 524.881),
                xytext=(-14, -6), textcoords="offset points", ha="right", va="center",
                fontsize=8.2, color=PALETTE["red"], fontweight=600)

    ax.scatter([22.92], [1098.892], color=PALETTE["accent"], s=54, zorder=5,
               edgecolors=PALETTE["bg"], linewidths=1.0)
    ax.annotate("1983-11-28 週一開盤\n1,098.892（修正後跳回）", (22.92, 1098.892),
                xytext=(-12, 8), textcoords="offset points", ha="right", va="bottom",
                fontsize=8.2, color=PALETTE["accent"], fontweight=600)

    ax.set_xlim(-0.8, 24.3)
    ax.set_ylim(400, 1220)
    ax.set_xticks([0, 6, 12, 18, 22.8])
    ax.set_xticklabels(["1982-01", "1982-07", "1983-01", "1983-07", "1983-11"], fontsize=9)
    ax.set_xlabel("時間（月）", fontsize=10, color=PALETTE["ink"])
    ax.set_ylabel("指數點數", fontsize=10, color=PALETTE["ink"])
    ax.legend(loc="lower left", frameon=True, facecolor=PALETTE["bg"],
              edgecolor=PALETTE["grid"], fontsize=8.2)

    return save_figure(fig, FIG_DIR / "fig21-vse-drift.png", tight_rect=(0.01, 0.01, 0.99, 0.91))


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    for fn in (build_fig01_perrow, build_fig10_regex, build_fig14_challenger, build_fig21_vse):
        out = fn()
        print(f"saved {out}")


if __name__ == "__main__":
    main()
