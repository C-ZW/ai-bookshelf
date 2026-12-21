"""Generate publication-grade editorial figures for eagent (企業級 Agent 工程).

All numbers are taken verbatim from books/enterprise-agents/book-src/{ch07,ch08,ch12}.md.
"""

from pathlib import Path
import sys

import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BOOK_DIR.parents[1] / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

FIG_DIR = BOOK_DIR / "book-src/figures"


def build_fig07_pass_k_decay():
    """ch07: Multi-step agent reliability p^k decay curve across k = 1..20."""
    ks = np.arange(1, 21)
    series = [
        (0.99, PALETTE["teal"], r"$p = 0.99$"),
        (0.95, PALETTE["blue"], r"$p = 0.95$"),
        (0.90, PALETTE["accent"], r"$p = 0.90$"),
        (0.85, PALETTE["red"], r"$p = 0.85$"),
    ]

    fig, ax = new_figure(
        r"多步 Agent 可靠度衰減：$p^k$ 隨步數急劇下降",
        "獨立步驟假設下，單步成功率 p 經 k 步連續執行後的整體通過率",
        figsize=(8.6, 4.7),
    )

    for p, color, label in series:
        ys = (p ** ks) * 100.0
        ax.plot(ks, ys, color=color, lw=2.3, marker="o", ms=3.8, label=label, zorder=3)
        # Direct end-of-line label
        ax.text(
            20.25,
            ys[-1],
            f"{label}  ({ys[-1]:.1f}%)",
            va="center",
            ha="left",
            fontsize=8.5,
            fontweight=600,
            color=color,
        )

    # Highlight verified ch07 callouts
    highlights = [
        (5, 0.90, "k=5 → 59.1%", (5.9, 66.0), PALETTE["accent"]),
        (10, 0.90, "k=10 → 34.9%", (10.9, 43.0), PALETTE["accent"]),
        (6, 0.95, "k=6 → 73.5%", (6.6, 84.5), PALETTE["blue"]),
    ]
    for k, p, text, xytext, color in highlights:
        y = (p ** k) * 100.0
        ax.scatter([k], [y], color=color, s=36, zorder=4, edgecolor=PALETTE["bg"], lw=0.8)
        ax.annotate(
            text,
            xy=(k, y),
            xytext=xytext,
            fontsize=8.3,
            fontweight=600,
            color=color,
            ha="center",
            arrowprops={"arrowstyle": "-", "color": color, "lw": 0.9, "alpha": 0.75},
        )

    ax.set_xlim(0.8, 24.8)
    ax.set_ylim(0, 106)
    ax.set_xticks([1, 5, 10, 15, 20])
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
    ax.set_xlabel("連續步驟數 k（每步條件獨立假設）", fontsize=9.5, labelpad=8)
    ax.set_ylabel("整體成功率（%）", fontsize=9.5, labelpad=6)
    ax.tick_params(labelsize=9)

    return save_figure(fig, FIG_DIR / "fig07-pass-k-decay.png", strict_glyphs=True)


def build_fig08_cost_waterfall():
    """ch08: OrderOps Stage 0 -> Stage 5 monthly cost waterfall chart."""
    labels = [
        "Stage 0\n基準線\n(全 Sonnet)",
        "Stage 1\n模型分層\n路由",
        "Stage 2\nPrompt\nCaching",
        "Stage 3\n工具精簡\n與裁剪",
        "Stage 4\nBatch 30%\n(50% 折扣)",
        "Stage 5\n結構化輸出\n精簡（目標）",
    ]
    totals = [152250.00, 73080.00, 37345.50, 27159.30, 23085.41, 14789.55]

    fig, ax = new_figure(
        "OrderOps 五階段降本瀑布帳本（1,500,000 筆／月）",
        "由未優化基準 USD 152,250/月 逐步壓低至 USD 14,789.55/月（累積降幅 90.3%）",
        figsize=(9.0, 4.9),
    )

    x = np.arange(len(labels))
    bar_w = 0.62

    # Target line at $18,000/month
    ax.axhline(
        18000,
        color=PALETTE["red"],
        ls="--",
        lw=1.3,
        zorder=2,
    )
    ax.annotate(
        "月預算目標 ≤ USD 18,000",
        xy=(5.38, 18000),
        xytext=(5.42, 46000),
        color=PALETTE["red"],
        fontsize=8.3,
        fontweight=600,
        ha="right",
        va="bottom",
        arrowprops={"arrowstyle": "-", "color": PALETTE["red"], "lw": 0.9, "alpha": 0.8},
    )

    for i, val in enumerate(totals):
        if i == 0:
            ax.bar(x[i], val, width=bar_w, color=PALETTE["muted"], zorder=3)
            ax.text(
                x[i],
                val + 2600,
                f"${val:,.0f}",
                ha="center",
                va="bottom",
                fontsize=8.5,
                fontweight=600,
                color=PALETTE["ink"],
            )
        elif i == len(totals) - 1:
            ax.bar(x[i], val, width=bar_w, color=PALETTE["teal"], zorder=3)
            prev = totals[i - 1]
            diff = prev - val
            ax.plot([x[i - 1] + bar_w / 2, x[i] - bar_w / 2], [val, val], color=PALETTE["muted"], lw=0.8, ls=":")
            ax.text(
                x[i],
                20500,
                f"${val:,.2f}",
                ha="center",
                va="bottom",
                fontsize=8.5,
                fontweight=600,
                color=PALETTE["teal"],
                bbox={"facecolor": PALETTE["bg"], "edgecolor": "none", "pad": 1.2, "alpha": 0.9},
            )
            ax.text(
                x[i],
                val / 2,
                f"-${diff:,.0f}",
                ha="center",
                va="center",
                fontsize=7.6,
                color=PALETTE["bg"],
                fontweight=600,
            )
        else:
            prev = totals[i - 1]
            diff = prev - val
            # Connector from previous remaining top
            ax.plot([x[i - 1] + bar_w / 2, x[i] - bar_w / 2], [prev, prev], color=PALETTE["muted"], lw=0.8, ls=":")
            # Delta reduction bar
            ax.bar(x[i], diff, bottom=val, width=bar_w, color=PALETTE["accent"], alpha=0.88, zorder=3)
            # Subtle wash for remaining level
            ax.bar(x[i], val, width=bar_w, color=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.8, zorder=2)
            ax.text(
                x[i],
                prev + 2400,
                f"-${diff:,.0f}",
                ha="center",
                va="bottom",
                fontsize=8.0,
                fontweight=600,
                color=PALETTE["accent"],
            )
            if val >= 23000:
                ax.text(
                    x[i],
                    val / 2,
                    f"${val:,.0f}",
                    ha="center",
                    va="center",
                    fontsize=7.8,
                    color=PALETTE["ink"],
                )

    ax.set_xlim(-0.55, 5.55)
    ax.set_ylim(0, 173000)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.3, color=PALETTE["ink"])
    ax.set_yticks([0, 30000, 60000, 90000, 120000, 150000])
    ax.set_yticklabels(["$0", "$30K", "$60K", "$90K", "$120K", "$150K"])
    ax.set_ylabel("月度模型 Token 成本（USD）", fontsize=9.5, labelpad=6)
    ax.tick_params(axis="y", labelsize=9)

    return save_figure(fig, FIG_DIR / "fig08-cost-waterfall.png", strict_glyphs=True)


def build_fig08_cache_hit_cost():
    """ch08: Prompt input cost reduction vs prefix-cache hit rate (0%-95%)."""
    # Sonnet/Opus 5.5 5m TTL rates from ch08: read = 0.05x, write = 1.25x
    read_mult = 0.05
    write_mult = 1.25
    hit_rates = np.linspace(0.0, 0.95, 191)

    shares = [
        (0.90, PALETTE["teal"], "前綴占比 90%"),
        (0.75, PALETTE["blue"], "前綴占比 75%"),
        (0.50, PALETTE["accent"], "前綴占比 50%"),
    ]

    fig, ax = new_figure(
        "Prompt Caching 命中率與輸入 Token 成本降幅",
        "Sonnet / Opus 5.5（5m TTL：讀取 0.05×、寫入 1.25×）相對於無快取輸入成本之降幅",
        figsize=(8.6, 4.7),
    )

    ax.axhline(0, color=PALETTE["muted"], lw=1.0, zorder=1)
    ax.axvline(90, color=PALETTE["muted"], lw=1.1, ls="--", zorder=1)
    ax.text(
        89.0,
        -22.5,
        "ch08 帳本假設\n90% 讀取占比\n(實效 0.170×)",
        ha="right",
        va="bottom",
        fontsize=8.0,
        color=PALETTE["muted"],
    )

    for share, color, label in shares:
        eff_cache = hit_rates * read_mult + (1.0 - hit_rates) * write_mult
        total_mult = (1.0 - share) + share * eff_cache
        reduction_pct = (1.0 - total_mult) * 100.0
        ax.plot(hit_rates * 100.0, reduction_pct, color=color, lw=2.3, label=label, zorder=3)

        # Mark value at h = 90%
        eff_90 = 0.90 * read_mult + 0.10 * write_mult
        red_90 = (1.0 - ((1.0 - share) + share * eff_90)) * 100.0
        ax.scatter([90], [red_90], color=color, s=34, zorder=4, edgecolor=PALETTE["bg"], lw=0.8)
        ax.text(
            96.5,
            reduction_pct[-1],
            f"{label}\n(90% 時省 {red_90:.1f}%)",
            ha="left",
            va="center",
            fontsize=8.0,
            fontweight=600,
            color=color,
        )

    ax.set_xlim(0, 118)
    ax.set_ylim(-26, 90)
    ax.set_xticks([0, 20, 40, 60, 80, 95])
    ax.set_xticklabels(["0%", "20%", "40%", "60%", "80%", "95%"])
    ax.set_yticks([-20, 0, 20, 40, 60, 80])
    ax.set_yticklabels(["-20%", "0%", "+20%", "+40%", "+60%", "+80%"])
    ax.set_xlabel("可快取前綴命中率（%）", fontsize=9.5, labelpad=8)
    ax.set_ylabel("輸入成本降幅（負值代表高於無快取）", fontsize=9.5, labelpad=6)
    ax.tick_params(labelsize=9)

    return save_figure(fig, FIG_DIR / "fig08-cache-hit-cost.png", strict_glyphs=True)


def build_fig12_90day_net_benefit():
    """ch12: 90-day 4-phase rollout monthly run-rate net benefit."""
    phases = [
        "階段一\nDay 1–14\nShadow (0%)",
        "階段二\nDay 15–35\nCanary L2 (5%)",
        "階段三\nDay 36–60\n擴大 L2 (30%)",
        "階段四\nDay 61–90\n70% L2 + 30% L3*",
    ]
    # Exact ch12 monthly run-rate numbers (USD/month)
    net_benefits = [-16500, 89175, 535050, 1961850]
    api_costs = [16500, 825, 4950, 18150]
    colors = [PALETTE["red"], PALETTE["blue"], PALETTE["blue"], PALETTE["teal"]]

    fig, ax = new_figure(
        "OrderOps 90 天四階段導入月化淨效益估算",
        "各階段滿月換算淨效益（人力節省 − API 成本；*階段四含 us 1.1× 資料駐留倍率）",
        figsize=(8.6, 4.7),
    )

    x = np.arange(len(phases))
    bars = ax.bar(x, net_benefits, width=0.55, color=colors, zorder=3)
    ax.axhline(0, color=PALETTE["muted"], lw=1.0, zorder=2)

    for i, (bar, net, api) in enumerate(zip(bars, net_benefits, api_costs)):
        if net < 0:
            ax.text(
                x[i],
                35000,
                f"-${abs(net):,}/月\n(純投資期；14 天實際 $7,700)",
                ha="center",
                va="bottom",
                fontsize=7.9,
                fontweight=600,
                color=PALETTE["red"],
            )
        else:
            ax.text(
                x[i],
                net + 45000,
                f"+${net:,}/月\n(API ${api:,}/月)",
                ha="center",
                va="bottom",
                fontsize=8.5,
                fontweight=600,
                color=colors[i],
                linespacing=1.35,
            )

    ax.set_xlim(-0.55, 3.55)
    ax.set_ylim(-140000, 2420000)
    ax.set_xticks(x)
    ax.set_xticklabels(phases, fontsize=8.6, color=PALETTE["ink"])
    ax.set_yticks([0, 500000, 1000000, 1500000, 2000000])
    ax.set_yticklabels(["$0", "$0.5M", "$1.0M", "$1.5M", "$2.0M"])
    ax.set_ylabel("月化估算淨效益（USD / 月）", fontsize=9.5, labelpad=6)
    ax.tick_params(axis="y", labelsize=9)

    return save_figure(fig, FIG_DIR / "fig12-90day-net-benefit.png", strict_glyphs=True)


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    outputs = [
        build_fig07_pass_k_decay(),
        build_fig08_cost_waterfall(),
        build_fig08_cache_hit_cost(),
        build_fig12_90day_net_benefit(),
    ]
    for path in outputs:
        print(f"Generated: {path}")


if __name__ == "__main__":
    main()
