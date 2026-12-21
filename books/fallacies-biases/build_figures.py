#!/usr/bin/env python3
"""Generate editorial Matplotlib figures for 《思考的陷阱》 (books/fallacies-biases).

All plotted values are grounded directly in the corresponding chapters:
- fig10-bayes-base-rate.png: ch10 (Eddy 1978/1982 mammography; on-call alert example)
- fig14-prospect-theory.png: ch14 (Kahneman & Tversky 1979 / CPT 1992 schematic)
- fig17-replication-status.png: ch17 (OSC 2015; Hagger 2016; Strack 1988 vs Wagenmakers 2016)
- fig19-dunning-kruger-sim.png: ch19 (Monte Carlo simulation of Y = X + ε bounded to [0, 100])
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
REPO_ROOT = BOOK_DIR.parents[1]
sys.path.insert(0, str(REPO_ROOT / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402

OUT_DIR = BOOK_DIR / "book-src/figures"


def style_axes(ax, y_grid=True, x_grid=False):
    ax.set_facecolor(PALETTE["bg"])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(PALETTE["grid"])
    ax.spines["bottom"].set_color(PALETTE["muted"])
    if y_grid:
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)
    if x_grid:
        ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)


def build_fig10():
    """Posterior P(H | positive) vs prior base rate P(H)."""
    prior = np.logspace(-4, np.log10(0.5), 400)

    def ppv(p, sens, fpr):
        return (sens * p) / (sens * p + fpr * (1 - p))

    ppv_alert = ppv(prior, 0.99, 0.01) * 100
    ppv_mammo = ppv(prior, 0.80, 0.096) * 100

    fig, ax = new_figure(
        "基率決定後驗：準確度再高，罕見事件的陽性仍多半是誤報",
        "後驗 P(真有事 | 驗出陽性) 隨事前盛行率（對數座標）的變化",
        figsize=(8.8, 4.7),
    )

    ax.plot(prior * 100, ppv_alert, color=PALETTE["blue"], lw=2.4,
            label="監控告警（靈敏度 99%、誤報率 1%）", zorder=3)
    ax.plot(prior * 100, ppv_mammo, color=PALETTE["accent"], lw=2.4,
            label="乳房攝影（靈敏度 80%、偽陽率 9.6%）", zorder=3)

    ax.axhline(50, color=PALETTE["muted"], lw=1.0, ls="--", zorder=1)
    ax.text(0.012, 52.5, "50%（陽性才比誤報更可能）", fontsize=8.8, color=PALETTE["muted"])

    # Exact chapter points
    p_alert_pt = 0.01  # 0.01% = 1/10000
    y_alert_pt = ppv(0.0001, 0.99, 0.01) * 100  # ≈ 0.98%
    ax.scatter([p_alert_pt], [y_alert_pt], color=PALETTE["blue"], s=58, zorder=5,
               edgecolor="white", linewidth=1.2)
    ax.annotate(
        f"告警例：基率 0.01%\n→ 真故障僅 {y_alert_pt:.1f}%",
        xy=(p_alert_pt, y_alert_pt),
        xytext=(0.032, 16),
        fontsize=9.0,
        color=PALETTE["blue"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.1, connectionstyle="arc3,rad=0.15"),
    )

    p_mammo_pt = 1.0  # 1%
    y_mammo_pt = ppv(0.01, 0.80, 0.096) * 100  # ≈ 7.76%
    ax.scatter([p_mammo_pt], [y_mammo_pt], color=PALETTE["accent"], s=58, zorder=5,
               edgecolor="white", linewidth=1.2)
    ax.annotate(
        f"埃迪乳房攝影題：基率 1%\n→ 真乳癌僅 {y_mammo_pt:.1f}%（非 80%）",
        xy=(p_mammo_pt, y_mammo_pt),
        xytext=(2.6, 5),
        fontsize=8.8,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.1, connectionstyle="arc3,rad=-0.10"),
    )

    ax.set_xscale("log")
    ax.set_xlim(0.008, 55)
    ax.set_ylim(-2, 104)
    xticks = [0.01, 0.1, 1, 5, 10, 50]
    ax.set_xticks(xticks)
    ax.set_xticklabels(["0.01%", "0.1%", "1%", "5%", "10%", "50%"])
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
    ax.set_xlabel("事前基率 / 盛行率 P(真有事)（對數座標）", fontsize=9.8, labelpad=6)
    ax.set_ylabel("陽性預測值 P(真有事 | 陽性)", fontsize=9.8, labelpad=6)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"],
              edgecolor=PALETTE["grid"], fontsize=9.2)

    save_figure(fig, OUT_DIR / "fig10-bayes-base-rate.png", tight_rect=(0.01, 0.01, 0.99, 0.90))


def build_fig14():
    """Two-panel Prospect Theory value function v(x) and weighting function w(p)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.4), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "展望理論的兩把歪尺：價值函數不對稱與機率權重扭曲",
        x=0.04, y=0.96, ha="left", fontsize=13.2, fontweight=600, color=PALETTE["ink"],
    )

    # Panel 1: Value function v(x)
    alpha = 0.88
    lam = 2.25
    x = np.linspace(-100, 100, 401)
    v = np.where(x >= 0, np.abs(x) ** alpha, -lam * (np.abs(x) ** alpha))
    # Normalize linear reference to match v(100) scale for clear comparison
    ax1.axhline(0, color=PALETTE["grid"], lw=1.0, zorder=1)
    ax1.axvline(0, color=PALETTE["grid"], lw=1.0, zorder=1)
    ax1.plot(x, x * (100 ** alpha / 100), color=PALETTE["muted"], lw=1.0, ls="--",
             label="對稱線性參考", zorder=2)
    ax1.plot(x[x >= 0], v[x >= 0], color=PALETTE["teal"], lw=2.5,
             label="收益區（凹函數，風險趨避）", zorder=3)
    ax1.plot(x[x <= 0], v[x <= 0], color=PALETTE["red"], lw=2.5,
             label="損失區（凸函數且更陡，風險偏好）", zorder=3)

    # Compare +50 vs -50
    v_gain = 50 ** alpha
    v_loss = -lam * (50 ** alpha)
    ax1.scatter([50, -50], [v_gain, v_loss], color=[PALETTE["teal"], PALETTE["red"]],
                s=46, zorder=5, edgecolor="white", linewidth=1.0)
    ax1.annotate("得到 50\nv(+50) ≈ +31", xy=(50, v_gain), xytext=(22, 62),
                 fontsize=8.3, color=PALETTE["teal"],
                 arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=0.9))
    ax1.annotate("失去 50（更痛）\nv(−50) ≈ −70", xy=(-50, v_loss), xytext=(-38, -128),
                 fontsize=8.3, color=PALETTE["red"],
                 arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=0.9, connectionstyle="arc3,rad=-0.15"))

    style_axes(ax1, y_grid=True)
    ax1.set_title("價值函數 v(x)（示意：α = β = 0.88，λ = 2.25）", loc="left",
                  fontsize=9.6, color=PALETTE["muted"], pad=8)
    ax1.set_xlabel("相對於參考點的結果變化 x", fontsize=9.2, labelpad=5)
    ax1.set_ylabel("主觀價值 v(x)", fontsize=9.2, labelpad=4)
    ax1.set_xlim(-106, 106)
    ax1.set_ylim(-145, 92)
    ax1.legend(loc="upper left", fontsize=7.6, frameon=True,
               facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"])

    # Panel 2: Probability weighting w(p)
    gamma = 0.65
    p = np.linspace(0.001, 0.999, 400)
    w_p = (p ** gamma) / ((p ** gamma + (1 - p) ** gamma) ** (1 / gamma))

    ax2.plot([0, 1], [0, 1], color=PALETTE["muted"], lw=1.0, ls="--",
             label="客觀機率 w(p) = p", zorder=2)
    ax2.plot(p, w_p, color=PALETTE["blue"], lw=2.5,
             label="主觀權重 w(p)（γ = 0.65）", zorder=3)

    ax2.annotate("高估小機率\n（買彩券／怕罕見災難）", xy=(0.08, w_p[np.argmin(np.abs(p - 0.08))]),
                 xytext=(0.04, 0.48), fontsize=8.3, color=PALETTE["blue"],
                 arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=0.9))
    ax2.annotate("低估中高機率\n（95% 感覺像沒那麼穩）", xy=(0.80, w_p[np.argmin(np.abs(p - 0.80))]),
                 xytext=(0.48, 0.30), fontsize=8.3, color=PALETTE["blue"],
                 arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=0.9, connectionstyle="arc3,rad=0.12"))

    style_axes(ax2, y_grid=True)
    ax2.set_title("機率權重函數 w(p)（1992 累積版參數示意）", loc="left",
                  fontsize=9.6, color=PALETTE["muted"], pad=8)
    ax2.set_xlabel("客觀機率 p", fontsize=9.2, labelpad=5)
    ax2.set_ylabel("主觀決策權重 w(p)", fontsize=9.2, labelpad=4)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1.02)
    ax2.legend(loc="lower right", fontsize=7.8, frameon=True,
               facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"])

    save_figure(fig, OUT_DIR / "fig14-prospect-theory.png", tight_rect=(0.01, 0.01, 0.99, 0.90))


def build_fig17():
    """Three-panel summary strictly using exact numbers reported in ch17."""
    fig, (ax1, ax2, ax3) = plt.subplots(
        1, 3, figsize=(9.8, 4.15), dpi=220,
        gridspec_kw={"width_ratios": [1.25, 1.0, 1.05]},
    )
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "再現性危機的具體數據：只看 ch17 報告過的關鍵數字（2026-06）",
        x=0.035, y=0.96, ha="left", fontsize=13.0, fontweight=600, color=PALETTE["ink"],
    )

    # Panel 1: OSC 2015 (100 studies)
    labels1 = ["原始研究\n統計顯著", "原始效果量落入\n複製 95% CI", "複製研究\n同方向顯著"]
    vals1 = [97, 47, 36]
    colors1 = [PALETTE["muted"], PALETTE["blue"], PALETTE["accent"]]
    y1 = np.arange(len(labels1))[::-1]
    bars = ax1.barh(y1, vals1, height=0.52, color=colors1, zorder=3)
    for bar, v in zip(bars, vals1):
        ax1.text(v + 2.2, bar.get_y() + bar.get_height() / 2, f"{v}%",
                 va="center", fontsize=9.2, fontweight=600, color=PALETTE["ink"])
    ax1.set_yticks(y1)
    ax1.set_yticklabels(labels1, fontsize=8.5, color=PALETTE["ink"])
    ax1.set_xlim(0, 118)
    ax1.set_xticks([0, 25, 50, 75, 100])
    ax1.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax1.set_title("再現性計畫（OSC 2015，100 篇）", loc="left", fontsize=9.5, color=PALETTE["muted"], pad=8)
    style_axes(ax1, y_grid=False, x_grid=True)

    # Panel 2: Ego depletion (Hagger 2016 RRR, Cohen's d)
    ax2.axvline(0, color=PALETTE["red"], lw=1.2, ls="--", zorder=2)
    ax2.errorbar([0.04], [0], xerr=[[0.04 - (-0.07)], [0.15 - 0.04]],
                 fmt="o", color=PALETTE["blue"], ecolor=PALETTE["blue"],
                 elinewidth=2.6, capsize=6, capthick=2.0, markersize=8.5, zorder=4)
    ax2.text(0.04, 0.24, "d = 0.04\n95% CI [−0.07, 0.15]", ha="center", va="bottom",
             fontsize=8.6, fontweight=600, color=PALETTE["blue"],
             bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.95))
    ax2.text(0, -0.34, "d = 0\n（無效果線）", ha="center", va="top",
             fontsize=8.0, color=PALETTE["red"],
             bbox=dict(boxstyle="round,pad=0.2", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.95))
    ax2.set_xlim(-0.18, 0.26)
    ax2.set_ylim(-0.65, 0.65)
    ax2.set_yticks([0])
    ax2.set_yticklabels(["Hagger 2016\n23 實驗室\nN = 2141"], fontsize=8.2, color=PALETTE["ink"])
    ax2.set_xticks([-0.1, 0.0, 0.1, 0.2])
    ax2.set_xlabel("標準化效果量 Cohen's d", fontsize=8.8, labelpad=5)
    ax2.set_title("自我耗損 RRR（CI 含 0）", loc="left", fontsize=9.5, color=PALETTE["muted"], pad=8)
    style_axes(ax2, y_grid=False, x_grid=True)

    # Panel 3: Facial feedback (pen-in-mouth, 10-point scale Δ)
    labels3 = ["Strack 1988\n原始研究", "Wagenmakers\n2016 RRR\n（17 實驗室）"]
    vals3 = [0.82, 0.03]
    colors3 = [PALETTE["muted"], PALETTE["accent"]]
    y3 = np.arange(len(labels3))[::-1]
    bars3 = ax3.barh(y3, vals3, height=0.44, color=colors3, zorder=3)
    for bar, v in zip(bars3, vals3):
        ax3.text(v + 0.025, bar.get_y() + bar.get_height() / 2, f"≈ {v:.2f}",
                 va="center", fontsize=9.0, fontweight=600, color=PALETTE["ink"])
    ax3.set_yticks(y3)
    ax3.set_yticklabels(labels3, fontsize=8.3, color=PALETTE["ink"])
    ax3.set_xlim(0, 1.08)
    ax3.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax3.set_xlabel("10 點量表分數差 Δ", fontsize=8.8, labelpad=5)
    ax3.set_title("面部回饋咬筆版（量表差）", loc="left", fontsize=9.5, color=PALETTE["muted"], pad=8)
    style_axes(ax3, y_grid=False, x_grid=True)

    save_figure(fig, OUT_DIR / "fig17-replication-status.png", tight_rect=(0.01, 0.02, 0.99, 0.89))


def build_fig19():
    """Monte Carlo simulation showing autocorrelation + regression-to-the-mean illusion.

    Latent ability T ~ N(50, 18); observed quiz score X = clip(T + ε₁, 0, 100);
    unbiased noisy self-estimate Y = clip(T + ε₂, 0, 100) with independent ε₁, ε₂ ~ N(0, 18).
    Binning by observed score X creates a large apparent Dunning-Kruger gap with zero bias.
    """
    rng = np.random.default_rng(42)
    n = 4000
    t_latent = rng.normal(50, 18, n)
    x_obs = np.clip(t_latent + rng.normal(0, 18, n), 0, 100)
    y_self = np.clip(t_latent + rng.normal(0, 18, n), 0, 100)
    diff = y_self - x_obs

    # Quartile bins of observed score X
    edges = np.quantile(x_obs, [0, 0.25, 0.5, 0.75, 1.0])
    q_labels = ["Q1\n（最低 25%）", "Q2\n（25–50%）", "Q3\n（50–75%）", "Q4\n（最高 25%）"]
    x_means, y_means, d_means = [], [], []
    for i in range(4):
        if i < 3:
            mask = (x_obs >= edges[i]) & (x_obs < edges[i + 1])
        else:
            mask = (x_obs >= edges[i]) & (x_obs <= edges[i + 1])
        x_means.append(float(np.mean(x_obs[mask])))
        y_means.append(float(np.mean(y_self[mask])))
        d_means.append(float(np.mean(diff[mask])))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.45), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "無心理偏誤也能畫出鄧寧–克魯格剪刀圖（蒙地卡羅模擬，N = 4000）",
        x=0.04, y=0.96, ha="left", fontsize=12.8, fontweight=600, color=PALETTE["ink"],
    )

    qs = np.arange(4)
    # Left panel: observed score vs noisy self-estimate
    ax1.plot(qs, x_means, color=PALETTE["muted"], lw=2.2, ls="--", marker="s",
             markersize=6.5, label="單次測驗分數 X = clip(T + ε₁)", zorder=3)
    ax1.plot(qs, y_means, color=PALETTE["blue"], lw=2.5, marker="o",
             markersize=7.2, label="無偏自評分數 Y = clip(T + ε₂)", zorder=4)

    ax1.annotate(
        f"看似高估\n{y_means[0] - x_means[0]:+.1f}",
        xy=(0, y_means[0]),
        xytext=(0.35, y_means[0] + 15),
        fontsize=8.3, fontweight=600, color=PALETTE["accent"],
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=0.9),
    )
    ax1.annotate(
        f"看似低估\n{y_means[3] - x_means[3]:+.1f}",
        xy=(3, y_means[3]),
        xytext=(2.62, y_means[3] - 18),
        fontsize=8.3, fontweight=600, color=PALETTE["teal"],
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=0.9),
    )

    ax1.set_xticks(qs)
    ax1.set_xticklabels(q_labels, fontsize=8.4)
    ax1.set_ylim(10, 94)
    ax1.set_ylabel("分數（0–100）", fontsize=9.2, labelpad=4)
    ax1.set_title("依測驗分數四分位分箱：兩條線自然張開成剪刀形", loc="left",
                  fontsize=9.1, color=PALETTE["muted"], pad=8)
    ax1.legend(loc="upper left", fontsize=7.9, frameon=True,
               facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"])
    style_axes(ax1, y_grid=True)

    # Right panel: self - observed difference (autocorrelation + regression to the mean)
    bar_colors = [PALETTE["accent"] if d >= 0 else PALETTE["teal"] for d in d_means]
    ax2.axhline(0, color=PALETTE["muted"], lw=1.1, ls="--", zorder=2)
    bars = ax2.bar(qs, d_means, width=0.52, color=bar_colors, zorder=3)
    for bar, d in zip(bars, d_means):
        offset = 0.8 if d >= 0 else -1.0
        va = "bottom" if d >= 0 else "top"
        ax2.text(bar.get_x() + bar.get_width() / 2, d + offset, f"{d:+.1f}",
                 ha="center", va=va, fontsize=9.0, fontweight=600, color=PALETTE["ink"])

    ax2.set_xticks(qs)
    ax2.set_xticklabels(q_labels, fontsize=8.4)
    max_abs = max(abs(d) for d in d_means)
    lim = max(16.0, np.ceil((max_abs + 4.5) / 5) * 5)
    ax2.set_ylim(-lim, lim)
    ax2.set_ylabel("平均誤差 Y − X", fontsize=9.2, labelpad=4)
    ax2.set_title("零心理偏誤：自相關＋回歸均值造出戲劇化負斜率", loc="left",
                  fontsize=9.1, color=PALETTE["muted"], pad=8)
    style_axes(ax2, y_grid=True)

    save_figure(fig, OUT_DIR / "fig19-dunning-kruger-sim.png", tight_rect=(0.01, 0.01, 0.99, 0.90))


def main():
    font = apply_editorial_style()
    print(f"Using CJK font: {font}")
    build_fig10()
    build_fig14()
    build_fig17()
    build_fig19()
    print(f"Generated 4 figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
