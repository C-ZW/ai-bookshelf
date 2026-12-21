"""Generate editorial PNG figures for 《藍圖之外》 (books/model-labs).

Every numeric value is extracted directly from verified figures already cited
in the corresponding book chapters (截至 2026-12).
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

FIG_DIR = ROOT / "book-src/figures"


def build_fig04_benchmark_saturation():
    """ch04: Benchmark saturation & generational handoff (exact book ranges)."""
    labels = [
        "SWE-bench Verified\n（已退役，2026-02）",
        "MMLU-Pro\n（已飽和，閉源前沿）",
        "GPQA Diamond\n（已飽和，閉源前沿）",
        "ARC-AGI-2\n（2026-12 破獎線）",
        "ARC-AGI-2\n（2025 前沿基準）",
        "HLE-Rolling\n（現役，含工具）",
        "ARC-AGI-3\n（現役，大獎未破）",
        "Terminal-Bench v4.1\n（現役，agentic）",
    ]
    lows = [95.0, 95.0, 95.0, 91.25, 24.0, 70.0, 72.6, 65.0]
    highs = [97.0, 96.0, 96.0, 91.25, 24.0, 74.0, 72.6, 71.0]
    colors = [
        PALETTE["red"],
        PALETTE["red"],
        PALETTE["red"],
        PALETTE["accent"],
        PALETTE["muted"],
        PALETTE["teal"],
        PALETTE["blue"],
        PALETTE["teal"],
    ]
    val_texts = [
        "95–97%",
        "95–96%",
        "95–96%",
        "91.25%（第一名）",
        "~24%（一年前）",
        "70–74%",
        "~72.6%",
        "65–71%",
    ]

    # Reverse so retired/saturated appear at top, active frontier at bottom
    labels = labels[::-1]
    lows = lows[::-1]
    highs = highs[::-1]
    colors = colors[::-1]
    val_texts = val_texts[::-1]

    y = np.arange(len(labels))
    fig, ax = new_figure(
        "評測基準的飽和與接棒：舊尺撞頂，新尺接手（截至 2026-12）",
        "紅＝已飽和／退役　橘＝剛跨過大獎線　青／藍＝現役仍具鑑別度　灰＝一年前基準",
        figsize=(9.2, 5.2),
        y_grid=False,
    )
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    # Background band for saturation zone (>= 90%)
    ax.axvspan(90, 102, color="#f9ebe7", zorder=0)
    ax.text(96, len(labels) - 0.35, "飽和／雜訊區", ha="center", va="bottom", fontsize=8.5, color=PALETTE["red"])

    # ARC-AGI-2 85% prize threshold line
    ax.axvline(85, color=PALETTE["accent"], ls="--", lw=1.2, alpha=0.85, zorder=2)
    ax.text(84.2, 3.0, "ARC 大獎線\n85%", ha="right", va="center", fontsize=8.4, fontweight=600, color=PALETTE["accent"],
            bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["bg"], edgecolor=PALETTE["accent"], lw=0.7, alpha=0.92))

    # Draw bars (base up to low, plus subtle band for range)
    for i, (lo, hi, col, txt) in enumerate(zip(lows, highs, colors, val_texts)):
        ax.barh(i, lo, height=0.58, color=col, alpha=0.9, zorder=3)
        if hi > lo:
            ax.barh(i, hi - lo, left=lo, height=0.58, color=col, alpha=0.45, edgecolor=col, lw=0.9, zorder=4)
        x_text = hi + 1.2
        ha = "left"
        if hi >= 91:
            x_text = lo - 1.2
            ha = "right"
            txt_color = "#ffffff"
        else:
            txt_color = PALETTE["ink"]
        ax.text(x_text, i, txt, va="center", ha=ha, fontsize=8.8, fontweight=600, color=txt_color, zorder=5)

    # Divider between active and saturated/historical groups
    ax.axhline(2.5, color=PALETTE["grid"], lw=1.1, ls=":", zorder=1)
    ax.axhline(4.5, color=PALETTE["grid"], lw=1.1, ls=":", zorder=1)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9, color=PALETTE["ink"])
    ax.set_xlim(0, 102)
    ax.set_xlabel("分數／通過率（%，依正文 ch04 記載範圍）", fontsize=9.5, labelpad=8)
    ax.spines["left"].set_color(PALETTE["muted"])

    fig.text(
        0.04,
        0.015,
        "註：橫條深色至淺色右緣表示正文記載的頂尖模型範圍；MMLU-Pro／GPQA 開放權重亦已達 91–93%。來源：《藍圖之外》ch04（截至 2026-12）。",
        fontsize=7.8,
        color=PALETTE["muted"],
    )
    save_figure(fig, FIG_DIR / "fig04-benchmark-saturation.png", tight_rect=(0, 0.04, 1, 0.90))


def build_fig05_chatgpt_wau():
    """ch05: ChatGPT weekly active users (WAU) growth curve."""
    months = [0, 8, 12, 19]  # months since 2025-02
    x_labels = ["2025-02", "2025-10", "2026-02", "2026-09\n（DevDay 揭露）"]
    wau = [4.0, 8.0, 9.0, 12.0]  # 億人

    fig, ax = new_figure(
        "ChatGPT 週活躍使用者（WAU）成長曲線",
        "2025-02 → 2026-09，一年半內從約 4 億成長至 12 億（單位：億人）",
        figsize=(8.6, 4.6),
    )

    ax.fill_between(months, 0, wau, color=PALETTE["blue"], alpha=0.10, zorder=2)
    ax.plot(months, wau, color=PALETTE["blue"], lw=2.6, marker="o", markersize=8, markerfacecolor="#ffffff", markeredgewidth=2.4, zorder=4)

    offsets = [(0, 14), (0, 14), (0, 14), (-8, 14)]
    notes = ["約 4 億", "約 8 億", "約 9 億", "12 億（3×）"]
    for xm, yv, (dx, dy), note in zip(months, wau, offsets, notes):
        ax.annotate(
            note,
            (xm, yv),
            xytext=(dx, dy),
            textcoords="offset points",
            ha="center",
            fontsize=9.5,
            fontweight=600,
            color=PALETTE["ink"] if xm < 19 else PALETTE["blue"],
            zorder=5,
        )

    # Annotate 2026-11–12 reaffirmation & MAU / paid note
    ax.annotate(
        "2026-11–12 重申 12 億 WAU\n（獨立 App MAU 約 13.8 億；付費訂閱破 1 億）",
        xy=(19, 12.0),
        xytext=(11.5, 13.3),
        ha="center",
        va="center",
        fontsize=8.2,
        color=PALETTE["muted"],
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
        zorder=5,
    )

    ax.set_xticks(months)
    ax.set_xticklabels(x_labels, fontsize=9.2, color=PALETTE["ink"])
    ax.set_xlim(-1.5, 21.5)
    ax.set_ylim(0, 15.2)
    ax.set_ylabel("週活躍使用者（億人）", fontsize=9.5, labelpad=8)

    fig.text(
        0.04,
        0.015,
        "註：僅繪製正文 ch05 明確記載之日期與 WAU 節點（含 2026-09-29 DevDay 首次官方揭露）；MAU 與付費訂閱屬不同口徑。來源：《藍圖之外》ch05。",
        fontsize=7.8,
        color=PALETTE["muted"],
    )
    save_figure(fig, FIG_DIR / "fig05-chatgpt-wau.png", tight_rect=(0, 0.04, 1, 0.90))


def build_fig09_moe_active_params():
    """ch09: Grouped horizontal bar chart of Total vs Active parameters for MoE models."""
    models = [
        ("Qwen4-Max", 2400, 71, "71B"),
        ("DeepSeek-V4-Pro", 1600, 49, "49B"),
        ("Mistral Large 4", 1050, 52, "52B"),
        ("Muse Spark Open", 816, 42, "42B"),
        ("Mistral Large 3", 675, 41, "41B"),
        ("DeepSeek-V3", 671, 37, "37B"),
        ("DeepSeek-V4-Flash", 284, 13, "13B"),
        ("Mistral Small 4", 119, 7.25, "6.5–8B"),
        ("Qwen4-35B-A3B", 35, 3.8, "3.8B"),
    ]
    models = models[::-1]
    names = [m[0] for m in models]
    totals = [m[1] for m in models]
    actives = [m[2] for m in models]
    active_labels = [m[3] for m in models]

    y = np.arange(len(names))
    h = 0.36

    fig, ax = new_figure(
        "稀疏 MoE 的「大容量、小帳單」：總參數 vs 單次啟用參數",
        "每個 token 只喚醒總參數的一小部分，讓計算 FLOPs 與總知識容量脫鉤（單位：B，十億參數）",
        figsize=(9.2, 5.6),
        y_grid=False,
    )
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.9, zorder=0)

    bars_t = ax.barh(y + h / 2, totals, height=h, color=PALETTE["blue"], alpha=0.88, label="總參數（Total）", zorder=3)
    bars_a = ax.barh(y - h / 2, actives, height=h, color=PALETTE["accent"], alpha=0.95, label="單次啟用參數（Active / token）", zorder=4)

    for yi, t, a, albl in zip(y, totals, actives, active_labels):
        t_lbl = f"{t/1000:.2f}T" if t >= 1000 and t % 1000 != 0 else (f"{t/1000:.1f}T" if t >= 1000 else f"{t}B")
        ratio = a / t * 100
        ax.text(t + 30, yi + h / 2, f"{t_lbl}", va="center", ha="left", fontsize=8.5, color=PALETTE["blue"], fontweight=600)
        ax.text(a + 30, yi - h / 2, f"{albl}（{ratio:.1f}%）", va="center", ha="left", fontsize=8.2, color=PALETTE["accent"], fontweight=600)

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=9.2, color=PALETTE["ink"])
    ax.set_xlim(0, 2750)
    ax.set_xlabel("參數量（B＝十億；1,000B＝1T 兆）", fontsize=9.5, labelpad=8)
    ax.spines["left"].set_color(PALETTE["muted"])
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9)

    fig.text(
        0.04,
        0.015,
        "註：Mistral Small 4 啟用參數正文記載為 6.5B–8B（圖示長條取中值 7.25B）。完整權重仍需載入記憶體，省的是 FLOPs 而非 VRAM。來源：《藍圖之外》ch08、ch09、ch11、附錄 A。",
        fontsize=7.6,
        color=PALETTE["muted"],
    )
    save_figure(fig, FIG_DIR / "fig09-moe-active-params.png", tight_rect=(0, 0.04, 1, 0.90))


def build_fig11_deepseek_v3_cost():
    """ch11: Log-scale comparison of DeepSeek-V3 narrow GPU cost vs full-stack estimate."""
    labels = [
        "R1 窄口徑流傳值\n（512 張 H800，僅訓練段）",
        "V3 最後一次預訓練 GPU 帳單\n（278.8 萬 H800 小時 × 假設租金）",
        "V3 全包成本估算（下限）\n（含研發／硬體攤提／人事／前代）",
        "V3 全包成本估算（上限）\n（含研發／硬體攤提／人事／前代）",
    ]
    # Values in million USD (log scale)
    vals_m = [0.294, 5.6, 1300.0, 1600.0]
    colors = [PALETTE["muted"], PALETTE["accent"], PALETTE["blue"], PALETTE["blue"]]
    val_texts = [
        "約 $0.294M（29.4 萬美金，流傳值）",
        "約 $5.6M（560 萬美金，窄口徑）",
        "約 $1.3B（13 億美金，估算）",
        "約 $1.6B（16 億美金，估算）",
    ]

    y = np.arange(len(labels))
    fig, ax = new_figure(
        "「560 萬美金」到底算了什麼？不同口徑差了兩三百倍",
        "對數座標（百萬美元，log scale）— 窄口徑預訓練帳單 ≠ 打造前沿模型的全包總成本",
        figsize=(9.2, 4.7),
        y_grid=False,
    )
    ax.grid(axis="x", which="major", color=PALETTE["grid"], lw=0.9, zorder=0)

    ax.barh(y, vals_m, height=0.52, color=colors, alpha=0.92, zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(0.08, 18000)

    # Bracket annotation showing ~230x–286x gap
    ax.annotate(
        "",
        xy=(1300, 1.50),
        xytext=(5.6, 1.50),
        arrowprops=dict(arrowstyle="<->", color=PALETTE["red"], lw=1.4),
        zorder=4,
    )
    ax.text(
        np.sqrt(5.6 * 1300),
        1.50,
        " 口徑差距：約 230–286 倍 ",
        ha="center",
        va="center",
        fontsize=8.6,
        fontweight=600,
        color=PALETTE["red"],
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["bg"], edgecolor="none", alpha=0.96),
        zorder=5,
    )

    for yi, v, col, txt in zip(y, vals_m, colors, val_texts):
        ax.text(v * 1.18, yi, txt, va="center", ha="left", fontsize=8.8, fontweight=600, color=PALETTE["ink"])

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.8, color=PALETTE["ink"])
    ax.set_xticks([0.1, 1, 10, 100, 1000, 10000])
    ax.set_xticklabels(["$0.1M", "$1M", "$10M", "$100M", "$1B", "$10B"], fontsize=9, color=PALETTE["muted"])
    ax.set_xlabel("估算金額（美元，對數座標）", fontsize=9.5, labelpad=8)
    ax.spines["left"].set_color(PALETTE["muted"])

    fig.text(
        0.04,
        0.015,
        "註：560 萬為社群依 V3 技術報告 GPU 時數回推之估算，非官方公布總成本；R1 29.4 萬與 V3 全包 13–16 億均為外部流傳／估算且具爭議。來源：《藍圖之外》ch11。",
        fontsize=7.6,
        color=PALETTE["muted"],
    )
    save_figure(fig, FIG_DIR / "fig11-deepseek-v3-cost.png", tight_rect=(0, 0.04, 1, 0.90))


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    build_fig04_benchmark_saturation()
    print("Saved fig04-benchmark-saturation.png")
    build_fig05_chatgpt_wau()
    print("Saved fig05-chatgpt-wau.png")
    build_fig09_moe_active_params()
    print("Saved fig09-moe-active-params.png")
    build_fig11_deepseek_v3_cost()
    print("Saved fig11-deepseek-v3-cost.png")


if __name__ == "__main__":
    main()
