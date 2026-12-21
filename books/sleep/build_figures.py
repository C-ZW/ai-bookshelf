"""Generate publication-grade physiology curves for《大腦每晚的維護工作》.

Uses tools/md-reader/plot_style.py for consistent editorial styling and
glyph-checked export into books/sleep/book-src/figures/.
"""

import sys
from pathlib import Path

import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BOOK_DIR.parents[1] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = BOOK_DIR / "book-src/figures"


def build_fig02_hypnogram():
    """23:00-07:00 stepped one-night hypnogram (5 cycles)."""
    # Stage levels: Wake=4, REM=3, N1=2, N2=1, N3=0
    # Tuples of (duration_min, stage_level) totaling 480 min (8h).
    segments = [
        # Cycle 1 (75 min): fast drop to deep N3, very short REM
        (4, 4), (4, 2), (10, 1), (36, 0), (14, 1), (7, 3),
        # Cycle 2 (95 min): shorter N3, longer REM
        (2, 2), (29, 1), (26, 0), (18, 1), (18, 3), (2, 4),
        # Cycle 3 (100 min): brief N3, longer REM
        (3, 2), (33, 1), (16, 0), (22, 1), (26, 3),
        # Cycle 4 (109 min): N2/REM dominance, minimal N3
        (3, 2), (43, 1), (6, 0), (18, 1), (36, 3), (3, 4),
        # Cycle 5 (101 min): N2 + long REM before waking
        (3, 2), (46, 1), (48, 3), (4, 4),
    ]
    # Normalize total to exactly 480 min
    total = sum(d for d, _ in segments)
    assert total == 480, f"Expected 480 min, got {total}"

    xs = [0.0]
    ys = [segments[0][1]]
    t = 0.0
    for dur, stage in segments:
        xs.extend([t, t + dur])
        ys.extend([stage, stage])
        t += dur
    xs_h = np.array(xs) / 60.0

    fig, ax = new_figure(
        "一夜睡眠結構圖（Hypnogram）示意",
        "23:00 入睡至 07:00 起床，5 個週期：前半夜 N3 深睡密集、後半夜 REM 拉長（個體變異大）",
        figsize=(8.8, 4.4),
        y_grid=False,
    )

    # Highlight first half vs second half subtly
    ax.axvspan(0, 4, color=PALETTE["blue"], alpha=0.05, zorder=0)
    ax.axvspan(4, 8, color=PALETTE["accent"], alpha=0.05, zorder=0)

    # Subtle horizontal guides for each stage
    for y_val in range(5):
        ax.axhline(y_val, color=PALETTE["grid"], lw=0.8, zorder=1)

    # Draw stepped curve
    ax.plot(xs_h, ys, color=PALETTE["blue"], lw=2.3, solid_capstyle="butt", zorder=3)

    # Highlight REM blocks in warm accent along the line
    t = 0.0
    for dur, stage in segments:
        if stage == 3:
            ax.plot(
                [t / 60.0, (t + dur) / 60.0],
                [stage, stage],
                color=PALETTE["accent"],
                lw=4.2,
                solid_capstyle="butt",
                zorder=4,
            )
        elif stage == 0:
            ax.plot(
                [t / 60.0, (t + dur) / 60.0],
                [stage, stage],
                color=PALETTE["teal"],
                lw=4.2,
                solid_capstyle="butt",
                zorder=4,
            )
        t += dur

    # Cycle dividers & labels
    cycle_ends_h = [75 / 60, 170 / 60, 270 / 60, 379 / 60]
    bounds = [0.0] + cycle_ends_h + [8.0]
    cycle_centers_h = [(bounds[i] + bounds[i + 1]) / 2.0 for i in range(5)]
    for x_div in cycle_ends_h:
        ax.axvline(x_div, color=PALETTE["muted"], lw=0.7, ls=":", alpha=0.55, zorder=2)
    for i, xc in enumerate(cycle_centers_h, start=1):
        ax.text(
            xc,
            4.34,
            f"週期 {i}",
            ha="center",
            va="bottom",
            fontsize=8.8,
            color=PALETTE["muted"],
        )

    ax.text(2.0, -0.36, "前半夜：N3 深睡密集（Process S 主導）", ha="center", va="center",
            fontsize=8.8, color=PALETTE["teal"], fontweight=600)
    ax.text(6.0, -0.36, "後半夜：REM 期拉長（Process C 主導）", ha="center", va="center",
            fontsize=8.8, color=PALETTE["accent"], fontweight=600)

    ax.set_yticks([0, 1, 2, 3, 4])
    ax.set_yticklabels(["N3（深睡）", "N2", "N1", "REM（快速動眼）", "清醒"],
                       fontsize=9.5, color=PALETTE["ink"])
    ax.set_xticks(range(9))
    ax.set_xticklabels(["23:00", "00:00", "01:00", "02:00", "03:00",
                        "04:00", "05:00", "06:00", "07:00"],
                       fontsize=9, color=PALETTE["muted"])
    ax.set_xlim(0, 8)
    ax.set_ylim(-0.68, 4.68)
    ax.tick_params(axis="y", length=0, pad=6)

    out = save_figure(fig, OUT_DIR / "fig02-hypnogram.png", tight_rect=(0, 0, 1, 0.90))
    return out


def build_fig03_two_process():
    """Borbély two-process model: Process S (exp rise/decay) vs Process C (24h rhythm)."""
    # Time axis from 07:00 (0h) to next day 07:00 (24h), extending to 26h? Keep clean 28h (07:00 -> next 11:00)
    t_wake_1 = np.linspace(0, 16, 400)     # 07:00 to 23:00 (16h awake)
    t_sleep = np.linspace(16, 24, 240)     # 23:00 to 07:00 (8h sleep)
    t_wake_2 = np.linspace(24, 28, 120)    # 07:00 to 11:00 (4h awake next day)
    t_all = np.concatenate([t_wake_1, t_sleep, t_wake_2])

    # Process S classic Borbély parameters (normalized to 0.05..0.95)
    tau_r = 18.2
    tau_d = 4.2
    s_min = 0.14
    s_max = 0.96
    s_start = 0.16

    s_w1 = s_max - (s_max - s_start) * np.exp(-t_wake_1 / tau_r)
    s_bed = s_w1[-1]
    s_sl = s_min + (s_bed - s_min) * np.exp(-(t_sleep - 16) / tau_d)
    s_wake2 = s_sl[-1]
    s_w2 = s_max - (s_max - s_wake2) * np.exp(-(t_wake_2 - 24) / tau_r)
    s_all = np.concatenate([s_w1, s_sl, s_w2])

    # Extended wake (pulling an all-nighter from 23:00 to 07:00+)
    t_ext = np.linspace(16, 28, 300)
    s_ext = s_max - (s_max - s_bed) * np.exp(-(t_ext - 16) / tau_r)

    # Process C plotted as "circadian alerting signal" (high in day/evening, trough around 04:00)
    # Peak alerting around 20:00 (t=13h), slight afternoon dip near 14:00 (t=7h), trough near 04:00 (t=21h).
    # Standard Borbély harmonic approximation (1st + 2nd harmonic for afternoon dip).
    c_all = (
        0.50
        + 0.25 * np.cos(2 * np.pi * (t_all - 13.0) / 24.0)
        + 0.11 * np.cos(4 * np.pi * (t_all - 16.0) / 24.0)
    )

    fig, ax = new_figure(
        "雙歷程模型：Process S 與 Process C 的 24 小時互動",
        "改繪自 Borbély (1982) 概念模型；虛線顯示熬夜未睡時，S 持續累積而清晨 C 回升帶來「第二陣清醒」",
        figsize=(8.8, 4.9),
    )

    # Sleep window shading
    ax.axvspan(16, 24, color=PALETTE["wash"], zorder=0, label="夜間睡眠窗（23:00–07:00）")

    # Curves
    ax.plot(t_all, s_all, color=PALETTE["accent"], lw=2.4, label="Process S（睡眠壓力）", zorder=4)
    ax.plot(t_ext, s_ext, color=PALETTE["accent"], lw=1.7, ls="--", alpha=0.75,
            label="熬夜時的 S（持續累積）", zorder=3)
    ax.plot(t_all, c_all, color=PALETTE["blue"], lw=2.3, label="Process C（促醒節律）", zorder=4)

    # Annotations
    # 1. Afternoon dip around 14:00 (t=7)
    idx_dip = np.argmin(np.abs(t_all - 7.0))
    ax.annotate(
        "午後凹陷\n（約 13:00–15:00）",
        xy=(7.0, c_all[idx_dip]),
        xytext=(8.6, 0.80),
        ha="center",
        fontsize=8.5,
        color=PALETTE["blue"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.0),
    )

    # 2. Bedtime gate at 23:00 (t=16)
    ax.annotate(
        "入睡窗口\nS 高且 C 轉降",
        xy=(16.0, s_bed),
        xytext=(14.4, 0.88),
        ha="center",
        fontsize=8.5,
        color=PALETTE["ink"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.85),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )

    # 3. Second wind around 07:00-09:00 (t=25.5)
    idx_sw = np.argmin(np.abs(t_all - 25.5))
    ax.annotate(
        "熬夜「第二陣清醒」\nS 仍高，但清晨 C 回升",
        xy=(25.5, c_all[idx_sw]),
        xytext=(24.0, 0.52),
        ha="center",
        fontsize=8.5,
        color=PALETTE["teal"],
        fontweight=600,
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], lw=0.8, alpha=0.92),
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.1),
    )

    ax.text(20.0, 0.99, "夜間睡眠期", ha="center", va="top", fontsize=8.8, color=PALETTE["muted"])

    tick_pos = [0, 4, 8, 12, 16, 20, 24, 28]
    tick_lbl = ["07:00", "11:00", "15:00", "19:00", "23:00", "03:00", "07:00\n(次日)", "11:00"]
    ax.set_xticks(tick_pos)
    ax.set_xticklabels(tick_lbl, fontsize=8.8, color=PALETTE["muted"])
    ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(["低", "", "中", "", "高"], fontsize=9.2, color=PALETTE["muted"])
    ax.set_ylabel("相對強度（概念刻度）", fontsize=9.5, color=PALETTE["muted"])
    ax.set_xlim(0, 28)
    ax.set_ylim(0.02, 1.06)

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.17),
        frameon=False,
        fontsize=8.6,
        ncol=4,
    )

    out = save_figure(fig, OUT_DIR / "fig03-two-process.png", tight_rect=(0, 0.03, 1, 0.90))
    return out


def build_fig08_van_dongen_2003():
    """Van Dongen et al. (2003) 14-day sleep restriction: PVT lapses vs subjective sleepiness."""
    import matplotlib.pyplot as plt

    days = np.arange(0, 15)

    # Stylized trend curves matching Van Dongen et al. (2003), SLEEP 26(2):117-126 patterns
    # Explicitly labeled in title/subtitle as 文獻趨勢示意 (not raw digitised subject data).
    # Left panel: PVT lapses (reaction time > 500 ms) per 10-min test
    pvt_8h = np.array([1.2, 1.3, 1.4, 1.5, 1.4, 1.6, 1.5, 1.7, 1.6, 1.8, 1.7, 1.9, 1.8, 2.0, 2.0])
    pvt_6h = np.array([1.3, 2.1, 2.8, 3.6, 4.3, 5.0, 5.6, 6.2, 6.8, 7.4, 8.0, 8.5, 9.0, 9.5, 10.0])
    pvt_4h = np.array([1.2, 2.9, 4.6, 6.1, 7.5, 8.8, 10.0, 11.1, 12.1, 13.0, 13.9, 14.7, 15.4, 16.0, 16.6])

    # Right panel: Stanford Sleepiness Scale (SSS, 1=alert to 7=very sleepy)
    sss_8h = np.array([2.2, 2.3, 2.3, 2.4, 2.3, 2.4, 2.4, 2.5, 2.4, 2.4, 2.5, 2.5, 2.4, 2.5, 2.5])
    sss_6h = np.array([2.2, 3.1, 3.4, 3.6, 3.7, 3.7, 3.8, 3.8, 3.8, 3.8, 3.9, 3.9, 3.9, 3.9, 3.9])
    sss_4h = np.array([2.2, 3.5, 3.9, 4.1, 4.2, 4.2, 4.3, 4.3, 4.3, 4.3, 4.4, 4.4, 4.4, 4.4, 4.4])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.4), dpi=220, sharex=True)
    fig.patch.set_facecolor(PALETTE["bg"])

    fig.suptitle(
        "連續 14 天睡眠限制：客觀失誤持續累積，主觀睏意卻提早進入平台（文獻趨勢示意）",
        x=0.04, y=0.96, ha="left", fontsize=12.4, fontweight=600, color=PALETTE["ink"],
    )
    fig.text(
        0.04, 0.895,
        "依 Van Dongen 等 (2003, SLEEP) 實驗趨勢繪製；非原始受試者資料重算",
        fontsize=9.2, color=PALETTE["muted"],
    )

    series = [
        ("每晚 4 小時", pvt_4h, sss_4h, PALETTE["red"], "o"),
        ("每晚 6 小時", pvt_6h, sss_6h, PALETTE["accent"], "s"),
        ("每晚 8 小時（對照）", pvt_8h, sss_8h, PALETTE["teal"], "^"),
    ]

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)
        ax.set_xticks([0, 2, 4, 6, 8, 10, 12, 14])
        ax.set_xlabel("睡眠限制天數", fontsize=9.5, color=PALETTE["muted"])
        ax.set_xlim(-0.3, 14.5)

    for label, pvt_y, sss_y, color, marker in series:
        ax1.plot(days, pvt_y, color=color, lw=2.2, marker=marker, markersize=3.8,
                 label=label, zorder=3)
        ax2.plot(days, sss_y, color=color, lw=2.2, marker=marker, markersize=3.8,
                 label=label, zorder=3)

    ax1.set_title("客觀指標：PVT 注意力失誤（＞500 ms）", loc="left", fontsize=10,
                  color=PALETTE["ink"], pad=8)
    ax1.set_ylabel("失誤次數（趨勢示意刻度）", fontsize=9.2, color=PALETTE["muted"])
    ax1.set_ylim(0, 19)
    ax1.annotate(
        "未見平台\n持續惡化",
        xy=(13, pvt_4h[13]),
        xytext=(8.6, 16.2),
        fontsize=8.5,
        color=PALETTE["red"],
        fontweight=600,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
    )

    ax2.set_title("主觀指標：自覺睏意評分（SSS）", loc="left", fontsize=10,
                  color=PALETTE["ink"], pad=8)
    ax2.set_ylabel("自覺睏意（1–7 趨勢示意刻度）", fontsize=9.2, color=PALETTE["muted"])
    ax2.set_ylim(1.0, 6.2)
    ax2.axvspan(4, 14.5, color=PALETTE["wash"], zorder=0, alpha=0.85)
    ax2.text(9.3, 5.15, "主觀睏意趨緩\n產生「我已經適應」錯覺", ha="center", va="center",
             fontsize=8.6, color=PALETTE["muted"], fontweight=600)

    ax1.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"],
               edgecolor=PALETTE["grid"], fontsize=8.3)

    out = save_figure(fig, OUT_DIR / "fig08-van-dongen-2003.png", tight_rect=(0, 0, 1, 0.87))
    return out


def build_fig12_caffeine_decay():
    """Exponential decay after 15:00 caffeine intake: fast (3h), avg (5.5h), slow (7.5h)."""
    hours = np.linspace(0, 15, 300)  # 15:00 (0h) to 06:00 next day (15h)

    pct_fast = 100.0 * (0.5 ** (hours / 3.0))
    pct_avg = 100.0 * (0.5 ** (hours / 5.5))
    pct_slow = 100.0 * (0.5 ** (hours / 7.5))

    fig, ax = new_figure(
        "下午 15:00 攝取咖啡因後的體內殘餘比例",
        "一級指數衰減模型：快代謝（半衰期 3 h）、平均（半衰期 5.5 h）、慢代謝（半衰期 7.5 h）",
        figsize=(8.8, 4.6),
    )

    ax.axvspan(8, 15, color=PALETTE["wash"], zorder=0)
    ax.axvline(8, color=PALETTE["muted"], lw=1.1, ls="--", zorder=2)
    ax.axvline(11, color=PALETTE["muted"], lw=1.0, ls=":", zorder=2)

    ax.plot(hours, pct_slow, color=PALETTE["red"], lw=2.4, label="慢代謝者（半衰期 7.5 h）", zorder=4)
    ax.plot(hours, pct_avg, color=PALETTE["accent"], lw=2.4, label="平均代謝者（半衰期 5.5 h）", zorder=4)
    ax.plot(hours, pct_fast, color=PALETTE["teal"], lw=2.4, label="快代謝者（半衰期 3.0 h）", zorder=4)

    # Mark values at 23:00 (8h) and 02:00 (11h)
    pts = [
        (8, 7.5, PALETTE["red"], (8.2, 53), "left"),
        (8, 5.5, PALETTE["accent"], (8.2, 41), "left"),
        (8, 3.0, PALETTE["teal"], (8.2, 21), "left"),
        (11, 7.5, PALETTE["red"], (11.2, 42), "left"),
        (11, 5.5, PALETTE["accent"], (11.2, 30), "left"),
        (11, 3.0, PALETTE["teal"], (11.2, 13), "left"),
    ]
    for h_idx, thalf, color, (tx, ty), ha in pts:
        val = 100.0 * (0.5 ** (h_idx / thalf))
        ax.scatter([h_idx], [val], color=color, s=36, zorder=5, edgecolors=PALETTE["bg"], linewidths=0.8)
        ax.text(
            tx, ty, f"{val:.0f}%",
            fontsize=8.6, fontweight=600, color=color, ha=ha, va="center",
            bbox=dict(boxstyle="round,pad=0.14", facecolor=PALETTE["wash"], edgecolor="none", alpha=0.85),
            zorder=6,
        )

    ax.text(
        8.0, 102.5, "23:00 就寢", ha="center", va="bottom",
        fontsize=8.8, color=PALETTE["ink"], fontweight=600,
        bbox=dict(boxstyle="round,pad=0.16", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.88),
        zorder=6,
    )
    ax.text(
        11.0, 102.5, "02:00 凌晨", ha="center", va="bottom",
        fontsize=8.8, color=PALETTE["muted"], fontweight=600,
        bbox=dict(boxstyle="round,pad=0.16", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.88),
        zorder=6,
    )
    ax.text(13.5, 102.5, "夜間睡眠窗", ha="center", va="bottom", fontsize=8.4, color=PALETTE["muted"])

    tick_pos = [0, 2, 4, 6, 8, 10, 11, 13, 15]
    tick_lbl = ["15:00\n(攝取)", "17:00", "19:00", "21:00", "23:00\n(就寢)", "01:00", "02:00", "04:00", "06:00"]
    ax.set_xticks(tick_pos)
    ax.set_xticklabels(tick_lbl, fontsize=8.5, color=PALETTE["muted"])
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=9, color=PALETTE["muted"])
    ax.set_ylabel("體內殘餘咖啡因比例", fontsize=9.5, color=PALETTE["muted"])
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 111)

    ax.legend(
        loc="upper right",
        bbox_to_anchor=(0.99, 0.87),
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=8.5,
    )

    out = save_figure(fig, OUT_DIR / "fig12-caffeine-decay.png", tight_rect=(0, 0, 1, 0.90))
    return out


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    for fn in (
        build_fig02_hypnogram,
        build_fig03_two_process,
        build_fig08_van_dongen_2003,
        build_fig12_caffeine_decay,
    ):
        path = fn()
        print(f"Generated: {path}")


if __name__ == "__main__":
    main()
