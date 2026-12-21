"""Build editorial Matplotlib figures for 《保證與取捨》 (books/resume-systems)."""

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402

OUT_DIR = ROOT / "book-src/figures"


def fig01_queueing_et_ewq():
    """M/M/1 normalized E[T]*mu vs E[W_q]*mu against utilization rho."""
    rho = np.linspace(0.0, 0.98, 400)
    et = 1.0 / (1.0 - rho)
    ewq = rho / (1.0 - rho)

    fig, ax = new_figure(
        "M/M/1 排隊延遲：總延遲 E[T] 與排隊等待 E[W_q] 的爆炸曲線",
        "以平均服務時間 1/μ 正規化；ρ → 1 時兩者皆由分母 (1 − ρ) 主導，但成長倍數不同",
        figsize=(8.8, 4.9),
    )

    ax.plot(rho, et, color=PALETTE["red"], lw=2.4, label="平均總延遲  $E[T] \\cdot \\mu = 1 / (1 - \\rho)$")
    ax.plot(rho, ewq, color=PALETTE["blue"], lw=2.2, ls="--", label="平均排隊等待  $E[W_q] \\cdot \\mu = \\rho / (1 - \\rho)$")

    # Shade target utilization band 0.7 - 0.8
    ax.axvspan(0.7, 0.8, color=PALETTE["wash"], zorder=0)
    ax.text(0.75, 45.5, "建議目標\n70–80%", ha="center", va="top", fontsize=8.5, color=PALETTE["muted"])

    # Mark key points rho = 0.5, 0.9
    pts = [0.5, 0.9]
    for p in pts:
        ax.scatter([p], [1.0 / (1.0 - p)], color=PALETTE["red"], s=42, zorder=5)
        ax.scatter([p], [p / (1.0 - p)], color=PALETTE["blue"], s=42, zorder=5)
        ax.axvline(p, color=PALETTE["grid"], lw=1.0, ls=":", zorder=1)

    ax.annotate(
        "ρ = 0.5\nE[T] = 2/μ\nE[W_q] = 1/μ",
        xy=(0.5, 2.0),
        xytext=(0.30, 12.5),
        fontsize=8.6,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["bg"], ec=PALETTE["grid"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )
    ax.annotate(
        "ρ = 0.9\nE[T] = 10/μ（5×）\nE[W_q] = 9/μ（9×）",
        xy=(0.9, 10.0),
        xytext=(0.55, 24.5),
        fontsize=8.6,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["bg"], ec=PALETTE["grid"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )
    ax.text(
        0.03,
        0.64,
        "再推進至 ρ = 0.99（超出圖表右緣）：\nE[T] = 100/μ（再 ×10）\nE[W_q] = 99/μ（再 ×11）",
        transform=ax.transAxes,
        fontsize=8.6,
        va="top",
        color=PALETTE["accent"],
        bbox=dict(boxstyle="round,pad=0.4", fc=PALETTE["wash"], ec=PALETTE["accent"], lw=0.8),
    )

    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 50)
    ax.set_xlabel("系統利用率 ρ = λ / μ", fontsize=10, labelpad=6)
    ax.set_ylabel("正規化時間（平均服務時間 1/μ 的倍數）", fontsize=10, labelpad=6)
    ax.legend(loc="upper left", frameon=False, fontsize=9.2)
    return save_figure(fig, OUT_DIR / "fig01-queueing-et-ewq.png", strict_glyphs=True)


def fig02_retry_storm():
    """Effective request multiplier under bounded retries vs downstream failure rate p."""
    p = np.linspace(0.0, 1.0, 400)
    configs = [
        (0, PALETTE["muted"], ":", "0 次重試（無放大）"),
        (1, PALETTE["teal"], "-", "1 次重試（上限 2×）"),
        (3, PALETTE["accent"], "-", "3 次重試（上限 4×）"),
        (5, PALETTE["red"], "-", "5 次重試（上限 6×）"),
    ]

    fig, ax = new_figure(
        "重試放大效應：單層有效請求倍數與下游失敗率的關係",
        "每次失敗獨立以機率 p 重試，期望請求量為 $1 + p + p^2 + \\dots + p^k$；故障越嚴重放大越接近 (1 + k)×",
        figsize=(8.6, 4.7),
    )

    for k, color, ls, label in configs:
        mult = np.zeros_like(p)
        for i in range(k + 1):
            mult += p**i
        ax.plot(p * 100, mult, color=color, lw=2.3, ls=ls, label=label)
        if k > 0:
            ax.scatter([100], [k + 1], color=color, s=36, zorder=5)
            ax.text(101.2, k + 1, f"{k + 1}×", va="center", ha="left", fontsize=8.8, color=color, fontweight=600)

    # Highlight p = 50%
    ax.axvline(50, color=PALETTE["grid"], lw=1.0, ls="--", zorder=1)
    y_k3_50 = 1 + 0.5 + 0.25 + 0.125
    ax.scatter([50], [y_k3_50], color=PALETTE["accent"], s=36, zorder=5)
    ax.annotate(
        "p = 50% 時，3 次重試\n已把流量放大為 1.88×",
        xy=(50, y_k3_50),
        xytext=(34, 3.05),
        fontsize=8.6,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["bg"], ec=PALETTE["grid"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )

    ax.text(
        0.03,
        0.64,
        "註：若 A → B → C 三層各設 3 次重試，\n最壞倍數會相乘為 $4^3 = 64\\times$。",
        transform=ax.transAxes,
        fontsize=8.6,
        va="top",
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.38", fc=PALETTE["wash"], ec=PALETTE["grid"], lw=0.8),
    )

    ax.set_xlim(0, 108)
    ax.set_ylim(0.7, 6.6)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
    ax.set_xlabel("下游單次請求失敗率 p", fontsize=10, labelpad=6)
    ax.set_ylabel("有效請求倍數（相對無重試）", fontsize=10, labelpad=6)
    ax.legend(loc="upper left", bbox_to_anchor=(0.01, 0.99), frameon=False, fontsize=9.0)
    return save_figure(fig, OUT_DIR / "fig02-retry-storm.png", strict_glyphs=True)


def fig03_fanout_tail():
    """Probability of hitting at least one slow leaf: 1 - p^N vs fan-out N."""
    n = np.arange(1, 101)
    curves = [
        (0.95, PALETTE["red"], "單節點 p95（5% 機率慢）"),
        (0.99, PALETTE["accent"], "單節點 p99（1% 機率慢）"),
        (0.999, PALETTE["blue"], "單節點 p99.9（0.1% 機率慢）"),
    ]

    fig, ax = new_figure(
        "Fan-out 尾巴放大：並行呼叫 N 個後端時至少碰到一次慢請求的機率",
        "公式：$P(\\mathrm{at\\ least\\ one\\ slow}) = 1 - p^N$（假設各後端延遲相互獨立且等齊所有回應）",
        figsize=(8.6, 4.7),
    )

    for p, color, label in curves:
        prob = (1.0 - p**n) * 100.0
        ax.plot(n, prob, color=color, lw=2.4, label=label)

    # Annotate worked example points for p99: N=50 and N=100
    p50 = (1.0 - 0.99**50) * 100.0
    p100 = (1.0 - 0.99**100) * 100.0
    ax.scatter([50, 100], [p50, p100], color=PALETTE["accent"], s=44, zorder=5)
    ax.axvline(50, color=PALETTE["grid"], lw=1.0, ls=":", zorder=1)
    ax.annotate(
        f"N = 50：約 {p50:.1f}%\n（約四成請求落入 p99）",
        xy=(50, p50),
        xytext=(19, 44),
        fontsize=8.6,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["bg"], ec=PALETTE["grid"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )
    ax.annotate(
        f"N = 100：約 {p100:.1f}%",
        xy=(100, p100),
        xytext=(77, 74),
        fontsize=8.6,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["bg"], ec=PALETTE["grid"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )

    ax.set_xlim(1, 102)
    ax.set_ylim(0, 105)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
    ax.set_xlabel("並行 fan-out 後端數量 N", fontsize=10, labelpad=6)
    ax.set_ylabel("至少一個後端落在長尾的機率", fontsize=10, labelpad=6)
    ax.legend(
        loc="lower right",
        bbox_to_anchor=(0.985, 0.14),
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=9.0,
    )
    return save_figure(fig, OUT_DIR / "fig03-fanout-tail.png", strict_glyphs=True)


def fig04_consistent_hashing():
    """Key remapping fraction when adding 1 node to an N-node cluster."""
    n = np.arange(1, 21)
    modulo = (n / (n + 1.0)) * 100.0
    consistent = (1.0 / (n + 1.0)) * 100.0

    fig, ax = new_figure(
        "擴充 1 個節點時的 Key 重新映射比例：取模雜湊 vs 一致性雜湊",
        "叢集從 N 台擴為 N + 1 台；取模雜湊搬動 $N / (N + 1)$，一致性雜湊理論僅搬動 $1 / (N + 1)$",
        figsize=(8.6, 4.7),
    )

    ax.plot(n, modulo, color=PALETTE["red"], lw=2.4, marker="o", markersize=4.5, label="取模雜湊  hash(key) % N  →  $N / (N + 1)$")
    ax.plot(n, consistent, color=PALETTE["teal"], lw=2.4, marker="s", markersize=4.5, label="一致性雜湊（consistent hashing） →  $1 / (N + 1)$")

    # Highlight N = 4 -> 5 worked example
    ax.axvline(4, color=PALETTE["grid"], lw=1.1, ls="--", zorder=1)
    ax.scatter([4], [80.0], color=PALETTE["red"], s=65, zorder=6)
    ax.scatter([4], [20.0], color=PALETTE["teal"], s=65, zorder=6)
    ax.annotate(
        "N = 4 → 5：重映射 80%",
        xy=(4, 80.0),
        xytext=(5.8, 66),
        fontsize=8.7,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["bg"], ec=PALETTE["grid"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
    )
    ax.annotate(
        "N = 4 → 5：僅重映射 20%",
        xy=(4, 20.0),
        xytext=(5.8, 30),
        fontsize=8.7,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["bg"], ec=PALETTE["grid"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.0),
    )

    ax.set_xlim(0.7, 20.5)
    ax.set_ylim(0, 105)
    ax.set_xticks([1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20])
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
    ax.set_xlabel("擴容前叢集節點數 N（擴容為 N + 1）", fontsize=10, labelpad=6)
    ax.set_ylabel("需要重新映射的 Key 比例", fontsize=10, labelpad=6)
    ax.legend(loc="center right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.9)
    return save_figure(fig, OUT_DIR / "fig04-consistent-hashing.png", strict_glyphs=True)


def main():
    font = apply_editorial_style()
    print(f"font={font}")
    for builder in (
        fig01_queueing_et_ewq,
        fig02_retry_storm,
        fig03_fanout_tail,
        fig04_consistent_hashing,
    ):
        out = builder()
        print(f"saved={out}")


if __name__ == "__main__":
    main()
