"""Generate publication-grade figures for 《馴服隨機》 using tools/md-reader/plot_style.py.

Outputs PNG files to books/probability/book-src/figures/.
"""

import math
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
FIG_DIR = ROOT / "book-src" / "figures"
sys.path.insert(0, str(ROOT.parents[1] / "tools" / "md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402


def birthday_prob(n, days=365):
    if n <= 1:
        return 0.0
    if n > days:
        return 1.0
    p_no_collision = 1.0
    for k in range(n):
        p_no_collision *= (days - k) / days
    return 1.0 - p_no_collision


def build_birthday_curve():
    ns = np.arange(1, 61)
    probs = np.array([birthday_prob(int(n)) * 100.0 for n in ns])

    fig, ax = new_figure(
        "生日問題：人數越少，撞期來得越快",
        "房間內 n 人中「至少兩人同生日」的精確機率（假設一年 365 天且均勻分布）",
    )
    ax.plot(ns, probs, color=PALETTE["blue"], lw=2.5, zorder=3, label="P(至少兩人同生日)")
    ax.fill_between(ns, probs, 0, color=PALETTE["blue"], alpha=0.08, zorder=2)

    ax.axhline(50, color=PALETTE["muted"], ls="--", lw=1.0, zorder=1)
    ax.text(59.2, 51.8, "50% 門檻", ha="right", va="bottom", fontsize=9, color=PALETTE["muted"])

    p23 = birthday_prob(23) * 100.0
    p50 = birthday_prob(50) * 100.0

    ax.scatter([23, 50], [p23, p50], color=[PALETTE["accent"], PALETTE["teal"]], s=58, zorder=5, edgecolor="white", linewidth=1.2)

    ax.plot([23, 23], [0, p23], color=PALETTE["accent"], ls=":", lw=1.2, zorder=2)
    ax.annotate(
        f"n = 23\n{p23:.2f}%（過半）",
        xy=(23, p23),
        xytext=(27.5, 34),
        fontsize=9.5,
        fontweight=600,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.2, shrinkA=2, shrinkB=5),
    )

    ax.plot([50, 50], [0, p50], color=PALETTE["teal"], ls=":", lw=1.2, zorder=2)
    ax.annotate(
        f"n = 50\n{p50:.1f}%",
        xy=(50, p50),
        xytext=(43, 80),
        fontsize=9.5,
        fontweight=600,
        color=PALETTE["teal"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.2, shrinkA=2, shrinkB=5),
    )

    ax.set_xlim(1, 60)
    ax.set_ylim(0, 106)
    ax.set_xlabel("房間人數 n", fontsize=10.5, labelpad=6)
    ax.set_ylabel("至少兩人同生日機率 (%)", fontsize=10.5, labelpad=6)
    ax.set_xticks([1, 10, 20, 23, 30, 40, 50, 60])
    ax.set_yticks([0, 25, 50, 75, 100])
    return save_figure(fig, FIG_DIR / "fig-birthday-curve.png")


def build_bayes_base_rate():
    # Base rate from 0.01% to 50% (log scale)
    base_rates = np.logspace(-4, math.log10(0.5), 400)
    sens = 0.99
    fpr = 0.05
    ppv = (sens * base_rates) / (sens * base_rates + fpr * (1.0 - base_rates))

    fig, ax = new_figure(
        "貝氏醫檢：即使準確率 99%，基率仍主導陽性結果",
        "敏感度 99%、偽陽性率 5% 時，不同盛行率（對數軸）對應的陽性預測值 P(病|陽)",
    )
    ax.plot(base_rates * 100.0, ppv * 100.0, color=PALETTE["blue"], lw=2.5, zorder=3)
    ax.fill_between(base_rates * 100.0, ppv * 100.0, 0, color=PALETTE["blue"], alpha=0.07, zorder=2)

    br0 = 0.001
    ppv0 = (sens * br0) / (sens * br0 + fpr * (1.0 - br0))
    ax.scatter([br0 * 100.0], [ppv0 * 100.0], color=PALETTE["accent"], s=72, zorder=5, edgecolor="white", linewidth=1.3)
    ax.plot([br0 * 100.0, br0 * 100.0], [0, ppv0 * 100.0], color=PALETTE["accent"], ls=":", lw=1.2, zorder=2)
    ax.annotate(
        f"本書基準點\n盛行率 0.1% → P(病|陽) = {ppv0 * 100.0:.2f}%",
        xy=(br0 * 100.0, ppv0 * 100.0),
        xytext=(0.035, 29),
        fontsize=9.5,
        fontweight=600,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.2, shrinkA=2, shrinkB=6),
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.8),
    )

    # Also mark 1% and 10% for reader orientation without clutter
    for br_mark, offset in [(0.01, (0.38, 42)), (0.10, (2.2, 82))]:
        y_mark = (sens * br_mark) / (sens * br_mark + fpr * (1.0 - br_mark)) * 100.0
        ax.scatter([br_mark * 100.0], [y_mark], color=PALETTE["teal"], s=42, zorder=4, edgecolor="white", linewidth=1.0)
        ax.annotate(
            f"{br_mark*100:.0f}% → {y_mark:.1f}%",
            xy=(br_mark * 100.0, y_mark),
            xytext=offset,
            fontsize=8.8,
            color=PALETTE["teal"],
            arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.0, shrinkA=2, shrinkB=4),
        )

    ax.set_xscale("log")
    ax.set_xlim(0.01, 50)
    ax.set_ylim(0, 105)
    ax.set_xticks([0.01, 0.1, 1, 5, 10, 50])
    ax.set_xticklabels(["0.01%", "0.1%", "1%", "5%", "10%", "50%"])
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("疾病基率（盛行率，對數刻度）", fontsize=10.5, labelpad=6)
    ax.set_ylabel("陽性預測值 P(病|陽) (%)", fontsize=10.5, labelpad=6)
    return save_figure(fig, FIG_DIR / "fig-bayes-base-rate.png")


def build_poisson_bortkiewicz():
    k = np.arange(5)
    observed = np.array([109, 65, 22, 3, 1])
    predicted = np.array([108.7, 66.3, 20.2, 4.1, 0.6])

    fig, ax = new_figure(
        "普魯士騎兵馬踢致死：實測 vs 卜瓦松預測",
        "Bortkiewicz (1898) 200 個軍團—年觀測，與 λ = 0.61 的卜瓦松模型預期次數對照",
    )
    w = 0.36
    bars_obs = ax.bar(k - w / 2, observed, width=w, color=PALETTE["blue"], label="實測次數（共 200）", zorder=3)
    bars_pred = ax.bar(k + w / 2, predicted, width=w, color=PALETTE["accent"], label="卜瓦松預測（λ = 0.61）", zorder=3)

    for bar, val in zip(bars_obs, observed):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 1.8, f"{int(val)}", ha="center", va="bottom", fontsize=9, color=PALETTE["blue"], fontweight=600)
    for bar, val in zip(bars_pred, predicted):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 1.8, f"{val:.1f}", ha="center", va="bottom", fontsize=9, color=PALETTE["accent"], fontweight=600)

    ax.set_xticks(k)
    ax.set_xticklabels([f"{i} 人" for i in k])
    ax.set_ylim(0, 126)
    ax.set_xlabel("單一軍團該年度被馬踢死人數 k", fontsize=10.5, labelpad=6)
    ax.set_ylabel("出現次數（軍團—年）", fontsize=10.5, labelpad=6)
    ax.legend(frameon=False, loc="upper right", fontsize=9.8)
    return save_figure(fig, FIG_DIR / "fig-poisson-bortkiewicz.png")


def build_clt_convergence():
    rng = np.random.default_rng(42)
    ns = [1, 2, 10, 30]
    n_trials = 60000
    lam = 1.0  # Exponential(1): mean = 1, std = 1, strongly right-skewed

    fig, axes = plt.subplots(2, 2, figsize=(8.8, 5.4), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "中央極限定理：偏態分布的樣本平均如何收斂成鐘形",
        x=0.04,
        y=0.965,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.895,
        "母體為右偏的指數分布（μ = 1, σ = 1）；每個面板繪出 60,000 次模擬的樣本平均分布與理論常態曲線",
        ha="left",
        fontsize=9.6,
        color=PALETTE["muted"],
    )

    for ax, n in zip(axes.flat, ns):
        samples = rng.exponential(scale=1.0 / lam, size=(n_trials, n)).mean(axis=1)
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.8, zorder=0)

        if n == 1:
            xmax = 5.0
            bins = np.linspace(0, xmax, 42)
        elif n == 2:
            xmax = 4.0
            bins = np.linspace(0, xmax, 42)
        elif n == 10:
            xmax = 2.4
            bins = np.linspace(0, xmax, 42)
        else:
            xmax = 1.85
            bins = np.linspace(0.25, xmax, 42)

        ax.hist(samples, bins=bins, density=True, color=PALETTE["blue"], alpha=0.58, edgecolor="white", linewidth=0.3, zorder=2, label="模擬樣本平均")

        sigma = 1.0 / math.sqrt(n)
        xs = np.linspace(bins[0], bins[-1], 300)
        normal_pdf = (1.0 / (sigma * math.sqrt(2 * math.pi))) * np.exp(-0.5 * ((xs - 1.0) / sigma) ** 2)
        ax.plot(xs, normal_pdf, color=PALETTE["accent"], lw=2.0, zorder=3, label="常態近似 N(1, 1/n)")

        ax.set_title(f"樣本數 n = {n}（標準誤 = {sigma:.2f}）", loc="left", fontsize=10.2, fontweight=600, color=PALETTE["ink"], pad=6)
        ax.set_xlim(bins[0], bins[-1])
        if n == 1:
            ax.legend(frameon=False, loc="upper right", fontsize=8.3)

    axes[1, 0].set_xlabel("樣本平均", fontsize=9.8, labelpad=4)
    axes[1, 1].set_xlabel("樣本平均", fontsize=9.8, labelpad=4)
    axes[0, 0].set_ylabel("機率密度", fontsize=9.8, labelpad=4)
    axes[1, 0].set_ylabel("機率密度", fontsize=9.8, labelpad=4)
    return save_figure(fig, FIG_DIR / "fig-clt-convergence.png", tight_rect=(0, 0, 1, 0.865))


def build_gamblers_ruin():
    N = 200
    i = np.arange(0, N + 1)
    frac = i / N  # 0 to 1

    # Fair game: p = 0.5
    ruin_fair = 1.0 - frac

    # Slightly unfavorable: p = 0.495, q = 0.505
    p = 0.495
    q = 0.505
    r = q / p
    # Use log-exp safe form: (1 - r^(i - N)) / (1 - r^(-N))
    ruin_house = (1.0 - np.exp((i - N) * math.log(r))) / (1.0 - np.exp(-N * math.log(r)))

    fig, ax = new_figure(
        "賭徒破產：只差 1% 莊家優勢，直線就塌成懸崖",
        "目標金額 N = 200 時，起始資金比例 i/N 對破產機率 P(破產) 的影響（每局 ±1）",
    )
    ax.plot(frac * 100.0, ruin_fair * 100.0, color=PALETTE["blue"], lw=2.3, ls="--", label="公正賭局（p = 0.500）", zorder=3)
    ax.plot(frac * 100.0, ruin_house * 100.0, color=PALETTE["red"], lw=2.6, label="莊家優勢 1%（p = 0.495）", zorder=4)
    ax.fill_between(frac * 100.0, ruin_fair * 100.0, ruin_house * 100.0, color=PALETTE["red"], alpha=0.08, zorder=2)

    mid_fair = 50.0
    mid_house = ruin_house[100] * 100.0
    ax.scatter([50, 50], [mid_fair, mid_house], color=[PALETTE["blue"], PALETTE["red"]], s=56, zorder=5, edgecolor="white", linewidth=1.2)
    ax.plot([50, 50], [mid_fair, mid_house], color=PALETTE["muted"], ls=":", lw=1.2, zorder=2)

    ax.annotate(
        "本金 100（50%）\n公正：50.0%",
        xy=(50, mid_fair),
        xytext=(24, 34),
        fontsize=9.0,
        color=PALETTE["blue"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.1, shrinkA=2, shrinkB=5),
    )
    ax.annotate(
        f"只差 1% 優勢\n跳到 {mid_house:.1f}%",
        xy=(50, mid_house),
        xytext=(58, 93),
        fontsize=9.2,
        color=PALETTE["red"],
        fontweight=600,
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1, shrinkA=2, shrinkB=5),
    )

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 106)
    ax.set_xticks([0, 20, 40, 50, 60, 80, 100])
    ax.set_xticklabels(["0%", "20%", "40%", "50%", "60%", "80%", "100%"])
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("起始資金占目標比例 i / N", fontsize=10.5, labelpad=6)
    ax.set_ylabel("破產機率 P(破產) (%)", fontsize=10.5, labelpad=6)
    ax.legend(frameon=False, loc="lower left", fontsize=9.8)
    return save_figure(fig, FIG_DIR / "fig-gamblers-ruin.png")


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    for fn in (
        build_birthday_curve,
        build_bayes_base_rate,
        build_poisson_bortkiewicz,
        build_clt_convergence,
        build_gamblers_ruin,
    ):
        out = fn()
        print(f"Generated: {out}")


if __name__ == "__main__":
    main()
