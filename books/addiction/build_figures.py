"""Generate editorial Matplotlib figures for 《大腦被劫持》 (books/addiction).

Run from repo root or books/addiction/:
    python3 books/addiction/build_figures.py
"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools/md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = Path(__file__).resolve().parent / "book-src" / "figures"


def _style_axis(ax, y_grid=True):
    ax.set_facecolor(PALETTE["bg"])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(PALETTE["grid"])
    ax.spines["bottom"].set_color(PALETTE["muted"])
    if y_grid:
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)


def build_fig03_rpe():
    """Schultz 1997 three-panel dopamine RPE firing-rate schematic."""
    import matplotlib.pyplot as plt

    t = np.linspace(0, 10, 500)
    baseline = np.ones_like(t) * 1.0

    def bump(center, width, amp):
        return amp * np.exp(-0.5 * ((t - center) / width) ** 2)

    # Panel 1: Unexpected reward
    y1 = baseline + bump(6.5, 0.35, 2.0)
    # Panel 2: Learned cue predicts reward
    y2 = baseline + bump(2.5, 0.35, 1.85)
    # Panel 3: Cue without expected reward
    y3 = baseline + bump(2.5, 0.35, 1.85) + bump(6.5, 0.42, -0.82)

    fig, axes = plt.subplots(3, 1, figsize=(8.6, 6.2), dpi=220, sharex=True)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "多巴胺神經元編碼的是「獎賞預測誤差（RPE）」",
        x=0.04,
        y=0.968,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.912,
        "Schultz, Dayan & Montague (1997) 三階段放電率示意（概念曲線，非原始單細胞記錄）",
        fontsize=9.5,
        color=PALETTE["muted"],
    )

    panels = [
        (
            y1,
            "1. 非預期獎賞（尚未學會線索）",
            PALETTE["blue"],
            [(6.5, "獎賞出現\nRPE > 0（尖峰）", PALETTE["accent"], 2.35, 0.65)],
            False,
        ),
        (
            y2,
            "2. 已學會線索預測獎賞",
            PALETTE["teal"],
            [
                (2.5, "線索出現\nRPE > 0（前移）", PALETTE["accent"], 2.2, 0.65),
                (6.5, "獎賞如期抵達\nRPE = 0（無額外變化）", PALETTE["muted"], 1.35, 0.65),
            ],
            True,
        ),
        (
            y3,
            "3. 線索出現，但預期獎賞落空",
            PALETTE["red"],
            [
                (2.5, "線索出現\nRPE > 0", PALETTE["teal"], 2.2, 0.65),
                (6.5, "獎賞缺席\nRPE < 0（低谷）", PALETTE["red"], 0.28, -0.35),
            ],
            True,
        ),
    ]

    for ax, (y, label, color, notes, show_cue) in zip(axes, panels):
        _style_axis(ax)
        ax.axhline(1.0, color=PALETTE["muted"], lw=1.0, ls="--", zorder=1)
        ax.plot(t, y, color=color, lw=2.4, zorder=3)
        ax.fill_between(
            t, 1.0, y, where=(y >= 1.0), color=color, alpha=0.14, interpolate=True, zorder=2
        )
        ax.fill_between(
            t, 1.0, y, where=(y < 1.0), color=PALETTE["red"], alpha=0.18, interpolate=True, zorder=2
        )

        # Event markers
        if show_cue:
            ax.axvline(2.5, color=PALETTE["muted"], lw=0.9, ls=":", zorder=1)
        ax.axvline(6.5, color=PALETTE["muted"], lw=0.9, ls=":", zorder=1)

        ax.set_ylim(-0.2, 3.95)
        ax.set_xlim(0, 10)
        ax.set_yticks([1.0])
        ax.set_yticklabels(["基線"], fontsize=8.5)
        ax.set_ylabel("放電率", fontsize=9)
        ax.text(0.15, 3.72, label, fontsize=10, fontweight=600, color=PALETTE["ink"], va="top")

        for x_ev, txt, c_txt, y_peak, dy in notes:
            if dy > 0:
                ax.annotate(
                    txt,
                    xy=(x_ev, min(y_peak, 3.0)),
                    xytext=(x_ev + 0.48, max(y_peak - 0.15, 1.8) if x_ev < 5 else min(y_peak + 0.1, 2.75)),
                    fontsize=8.3,
                    color=c_txt,
                    fontweight=500,
                    va="center",
                    arrowprops=dict(arrowstyle="->", color=c_txt, lw=1.0, shrinkA=2, shrinkB=4),
                )
            else:
                ax.annotate(
                    txt,
                    xy=(x_ev + 0.08, 0.22),
                    xytext=(x_ev + 0.92, 0.32),
                    fontsize=8.3,
                    color=c_txt,
                    fontweight=500,
                    va="center",
                    arrowprops=dict(arrowstyle="->", color=c_txt, lw=1.0, shrinkA=2, shrinkB=4),
                )

    axes[-1].set_xticks([2.5, 6.5])
    axes[-1].set_xticklabels(["預測線索 (CS)", "預期獎賞時間點 (US)"], fontsize=9.5, color=PALETTE["ink"])
    axes[-1].set_xlabel("單次試次時間軸 →", fontsize=9.5)

    return save_figure(fig, OUT_DIR / "fig03-rpe-schultz.png", tight_rect=(0.01, 0.01, 0.99, 0.89))


def build_fig04_wanting_vs_liking():
    """Incentive sensitization divergence curve: wanting vs liking."""
    x = np.linspace(0, 10, 300)
    wanting = 2.0 + 6.4 * (1 - np.exp(-0.34 * x)) + 0.14 * x
    liking = 5.4 - 0.24 * x - 0.35 * (1 - np.exp(-0.7 * x))

    fig, ax = new_figure(
        "誘因敏化：想要（Wanting）與喜歡（Liking）的分岔",
        "Robinson & Berridge 誘因敏化框架示意：反覆暴露與線索條件化下的雙軌分離（概念曲線）",
        figsize=(8.6, 4.7),
    )

    ax.fill_between(x, liking, wanting, where=(wanting >= liking), color=PALETTE["wash"], alpha=0.95, zorder=1)
    ax.plot(x, wanting, color=PALETTE["accent"], lw=2.8, label="想要（Wanting／線索誘因顯著性）", zorder=3)
    ax.plot(x, liking, color=PALETTE["blue"], lw=2.8, label="喜歡（Liking／實際享樂衝擊）", zorder=3)

    # Highlight divergence gap near the right
    xg = 7.4
    yw = np.interp(xg, x, wanting)
    yl = np.interp(xg, x, liking)
    ax.annotate(
        "",
        xy=(xg, yw - 0.12),
        xytext=(xg, yl + 0.12),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["ink"], lw=1.4),
        zorder=4,
    )
    ax.text(
        xg + 0.22,
        (yw + yl) / 2,
        "剪刀差擴大\n（渴求高、快感降）",
        fontsize=8.8,
        color=PALETTE["ink"],
        va="center",
        fontweight=500,
    )

    # Mark initial crossover / baseline
    ax.axvline(1.9, color=PALETTE["muted"], lw=1.0, ls=":", zorder=1)
    ax.text(2.05, 0.65, "← 早期反覆使用\n（分岔起點）", ha="left", va="bottom", fontsize=8.2, color=PALETTE["muted"])

    # Direct endpoint labels
    ax.text(x[-1] + 0.15, wanting[-1], "敏化上升\n(DA 系統)", fontsize=8.6, color=PALETTE["accent"], va="center", fontweight=600)
    ax.text(x[-1] + 0.15, liking[-1], "持平或緩降\n(類鴉片熱點)", fontsize=8.6, color=PALETTE["blue"], va="center", fontweight=600)

    ax.set_xlim(0, 11.7)
    ax.set_ylim(0, 10.4)
    ax.set_xticks([0, 2, 5, 8, 10])
    ax.set_xticklabels(["首次", "早期", "中期", "長期", "停用後再遇線索"], fontsize=9)
    ax.set_yticks([])
    ax.set_xlabel("反覆暴露歷程 →", fontsize=9.5)
    ax.set_ylabel("相對反應強度", fontsize=9.5)
    ax.legend(loc="upper left", frameon=False, fontsize=9)

    return save_figure(fig, OUT_DIR / "fig04-wanting-vs-liking.png")


def build_fig06_allostasis_drift():
    """Koob opponent-process / hedonic allostasis curve."""
    t = np.linspace(0, 12, 900)

    # Downward drifting hedonic set point (allostasis)
    set_point = -0.30 * np.maximum(0, t - 0.8) ** 1.04
    set_point = np.clip(set_point, -2.8, 0.0)

    # Episodes of use: shrinking a-process peaks, deepening b-process troughs
    centers = [1.4, 3.6, 5.8, 8.0, 10.2]
    a_amps = [3.7, 2.95, 2.35, 1.85, 1.5]
    b_amps = [1.0, 1.6, 2.15, 2.6, 2.9]

    mood = set_point.copy()
    for c, a, b in zip(centers, a_amps, b_amps):
        # Fast positive a-process
        mood += a * np.exp(-0.5 * ((t - c) / 0.28) ** 2)
        # Slower negative b-process rebound
        mask = t > (c + 0.1)
        dt = t[mask] - (c + 0.1)
        mood[mask] -= b * (dt / 0.55) * np.exp(1 - dt / 0.55)

    fig, ax = new_figure(
        "享樂異穩態（Allostasis）與基線下移",
        "Koob 對立歷程模型示意：每次用藥的愉悅峰（a 歷程）縮小、戒斷低谷（b 歷程）加深、設定點向下漂移",
        figsize=(8.6, 4.8),
    )

    ax.axhline(0.0, color=PALETTE["muted"], lw=1.1, ls="--", zorder=1, label="原始恆穩態基線（S₀）")
    ax.plot(t, set_point, color=PALETTE["purple"], lw=1.9, ls="-.", zorder=2, label="漂移後設定點（S₁ < S₀）")
    ax.plot(t, mood, color=PALETTE["teal"], lw=2.3, zorder=3, label="情緒／享樂狀態")

    ax.fill_between(
        t, mood, 0.0, where=(mood >= 0.0), color=PALETTE["teal"], alpha=0.14, interpolate=True, zorder=1
    )
    ax.fill_between(
        t, mood, 0.0, where=(mood < 0.0), color=PALETTE["red"], alpha=0.12, interpolate=True, zorder=1
    )

    # Annotations
    ax.annotate(
        "a 歷程\n（初期高愉悅峰）",
        xy=(1.4, 3.55),
        xytext=(2.35, 3.85),
        fontsize=8.4,
        color=PALETTE["teal"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.0),
    )
    ax.annotate(
        "b 歷程反彈加深\n（戒斷痛苦／負增強）",
        xy=(6.45, -3.65),
        xytext=(2.5, -5.25),
        fontsize=8.4,
        color=PALETTE["red"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
    )
    ax.annotate(
        "晚期用藥：\n僅勉強拉回 S₀ 附近",
        xy=(10.2, -1.25),
        xytext=(8.45, 1.75),
        fontsize=8.4,
        color=PALETTE["ink"],
        fontweight=500,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["ink"], lw=1.0),
    )

    ax.set_xlim(0, 12.1)
    ax.set_ylim(-6.6, 4.7)
    ax.set_xticks(centers)
    ax.set_xticklabels([f"第 {i+1} 次" for i in range(len(centers))], fontsize=9)
    ax.set_yticks([0.0])
    ax.set_yticklabels(["S₀（正常）"], fontsize=8.8)
    ax.set_xlabel("反覆用藥歷程 →", fontsize=9.5)
    ax.set_ylabel("相對享樂狀態", fontsize=9.5)
    ax.legend(loc="upper right", frameon=False, fontsize=8.6)

    return save_figure(fig, OUT_DIR / "fig06-allostasis-drift.png")


def build_fig09_fr_vs_vr():
    """FR-5 (scalloped pause-and-run) vs VR-5 (high steady rate + slower extinction)."""
    # Active phase: 0 to 10; Extinction phase (no reward): 10 to 18
    t_fr = [0.0]
    y_fr = [0.0]
    t_vr = [0.0]
    y_vr = [0.0]

    # FR-5: post-reinforcement pause, then steep run to reward (every 2 time units)
    rewards_fr_x, rewards_fr_y = [], []
    cur_t, cur_y = 0.0, 0.0
    for _ in range(5):
        # Pause (flat)
        cur_t += 0.9
        t_fr.append(cur_t)
        y_fr.append(cur_y)
        # Rapid run to reach 5 responses
        for step in np.linspace(0, 1.1, 12)[1:]:
            t_fr.append(cur_t + step)
            y_fr.append(cur_y + 5.0 * (step / 1.1) ** 1.35)
        cur_t += 1.1
        cur_y += 5.0
        rewards_fr_x.append(cur_t)
        rewards_fr_y.append(cur_y)

    # FR-5 extinction: quick drop-off after expected reward stops
    for dt in np.linspace(0.2, 8.0, 20):
        cur_y_ext = cur_y + 4.5 * (1 - np.exp(-0.95 * dt))
        t_fr.append(10.0 + dt)
        y_fr.append(cur_y_ext)

    # VR-5: high steady linear rate (average 5 responses per reward, irregular intervals)
    rng = np.random.default_rng(7)
    vr_intervals = [0.8, 1.7, 0.5, 2.2, 1.1, 1.4, 0.7, 1.6]
    rewards_vr_x, rewards_vr_y = [], []
    slope_vr = 4.6
    acc_t = 0.0
    for iv in vr_intervals:
        acc_t += iv
        if acc_t <= 10.0:
            rewards_vr_x.append(acc_t)
            rewards_vr_y.append(slope_vr * acc_t)
    for tt in np.linspace(0.1, 10.0, 80):
        jitter = 0.25 * np.sin(tt * 3.1) + float(rng.normal(0, 0.12))
        t_vr.append(tt)
        y_vr.append(max(y_vr[-1], slope_vr * tt + jitter))
    y_vr_end = y_vr[-1]

    # VR-5 extinction: continues responding much longer
    for dt in np.linspace(0.2, 8.0, 28):
        cur_y_ext = y_vr_end + 26.0 * (1 - np.exp(-0.22 * dt))
        t_vr.append(10.0 + dt)
        y_vr.append(cur_y_ext)

    fig, ax = new_figure(
        "固定比率（FR-5）與變動比率（VR-5）的累積反應曲線",
        "Skinner 強化排程示意：VR-5 反應率高且平穩，停止給獎後消弱速度遠慢於 FR-5（概念曲線）",
        figsize=(8.6, 4.7),
    )

    # Shade extinction phase
    ax.axvspan(10.0, 18.0, color=PALETTE["wash"], alpha=0.95, zorder=0)
    ax.axvline(10.0, color=PALETTE["muted"], lw=1.2, ls="--", zorder=1)
    ax.text(10.25, 76, "停止給獎（消弱期開始）→", fontsize=8.8, color=PALETTE["muted"], va="top", fontweight=500)

    ax.plot(t_vr, y_vr, color=PALETTE["accent"], lw=2.6, label="變動比率 VR-5（平均 5 次，隨機）", zorder=3)
    ax.plot(t_fr, y_fr, color=PALETTE["blue"], lw=2.5, label="固定比率 FR-5（每 5 次必中）", zorder=3)

    # Reward tick markers during active phase
    ax.scatter(rewards_vr_x, rewards_vr_y, s=26, color=PALETTE["accent"], edgecolor=PALETTE["bg"], lw=0.7, zorder=4)
    ax.scatter(rewards_fr_x, rewards_fr_y, s=26, color=PALETTE["blue"], edgecolor=PALETTE["bg"], lw=0.7, zorder=4)

    # Annotations
    ax.annotate(
        "獎賞後停頓\n（扇貝階梯狀）",
        xy=(4.45, 10.0),
        xytext=(5.35, 3.8),
        fontsize=8.3,
        color=PALETTE["blue"],
        fontweight=500,
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.0),
    )
    ax.annotate(
        "高且穩定斜率\n（預期無法歸零）",
        xy=(5.2, 24.5),
        xytext=(2.2, 41.0),
        fontsize=8.3,
        color=PALETTE["accent"],
        fontweight=500,
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
    )
    ax.annotate(
        "FR-5 迅速趨平",
        xy=(14.0, y_fr[-1] - 0.5),
        xytext=(13.6, 17.0),
        fontsize=8.3,
        color=PALETTE["blue"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.0),
    )
    ax.annotate(
        "VR-5 持續抗消弱",
        xy=(15.4, float(np.interp(15.4, t_vr, y_vr)) - 0.8),
        xytext=(12.2, 48.0),
        fontsize=8.3,
        color=PALETTE["accent"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
    )

    ax.set_xlim(0, 18.0)
    ax.set_ylim(0, 80)
    ax.set_xticks([0, 5, 10, 14, 18])
    ax.set_xticklabels(["0", "5", "10（停止給獎）", "14", "18"], fontsize=9)
    ax.set_xlabel("時間（圓點表示獲得獎賞）→", fontsize=9.5)
    ax.set_ylabel("累積反應次數", fontsize=9.5)
    ax.legend(loc="upper left", frameon=False, fontsize=8.8)

    return save_figure(fig, OUT_DIR / "fig09-fr-vs-vr-schedule.png")


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    for fn in (
        build_fig03_rpe,
        build_fig04_wanting_vs_liking,
        build_fig06_allostasis_drift,
        build_fig09_fr_vs_vr,
    ):
        path = fn()
        print(f"Generated: {path}")


if __name__ == "__main__":
    main()
