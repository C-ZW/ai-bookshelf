"""Generate publication-grade matplotlib figures for 《從後端到 AI Infra》."""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
REPO_ROOT = BOOK_DIR.parent
sys.path.insert(0, str(REPO_ROOT / "tools" / "md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

FIGURES_DIR = BOOK_DIR / "figures"


def build_fig03_roofline_h100():
    """H100 SXM FP8/BF16 Roofline showing Decode vs Prefill regimes."""
    fig, ax = new_figure(
        "H100 SXM Roofline：同一張卡，兩種物理瓶頸",
        "HBM3 頻寬 3.35 TB/s｜BF16 dense 989 TFLOPS（ridge 295）｜FP8 dense 1,979 TFLOPS（ridge 591）",
        figsize=(8.8, 4.9),
    )

    ai = np.logspace(-0.3, 4.0, 600)
    bw = 3.35  # TB/s (= TFLOPS per FLOP/byte)
    bf16_peak = 989.0
    fp8_peak = 1979.0

    roof_bf16 = np.minimum(ai * bw, bf16_peak)
    roof_fp8 = np.minimum(ai * bw, fp8_peak)

    # Shaded regimes
    ax.axvspan(0.5, 295, color=PALETTE["wash"], alpha=0.85, zorder=0)
    ax.axvspan(591, 10000, color="#eef4f9", alpha=0.85, zorder=0)

    ax.loglog(ai, roof_fp8, color=PALETTE["accent"], lw=2.5, label="FP8 屋頂（1,979 TFLOPS）", zorder=3)
    ax.loglog(ai, roof_bf16, color=PALETTE["blue"], lw=2.5, label="BF16 屋頂（989 TFLOPS）", zorder=4)

    # Ridge points
    ax.axvline(295, color=PALETTE["blue"], ls="--", lw=1.0, alpha=0.7, zorder=2)
    ax.axvline(591, color=PALETTE["accent"], ls="--", lw=1.0, alpha=0.7, zorder=2)
    ax.scatter([295, 591], [bf16_peak, fp8_peak], color=[PALETTE["blue"], PALETTE["accent"]], s=48, zorder=5)
    ax.annotate(
        "BF16 ridge\n295 FLOP/B",
        xy=(295, bf16_peak),
        xytext=(115, 1320),
        fontsize=8.3,
        color=PALETTE["blue"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=0.9),
    )
    ax.annotate(
        "FP8 ridge\n591 FLOP/B",
        xy=(591, fp8_peak),
        xytext=(1050, 2650),
        fontsize=8.3,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=0.9),
    )

    # Key workload markers (on BF16 roofline)
    points = [
        (1.0, 1.0 * bw, "Decode\n(batch=1)\n≈ 1 FLOP/B", (1.25, 12.0), PALETTE["red"]),
        (13.2, 13.2 * bw, "Decode 32k\n(B → ∞ 漸近)\n≈ 13 FLOP/B", (10.0, 130.0), PALETTE["purple"]),
        (2048.0, bf16_peak, "Prefill (n=2,048)\n≈ 2,048 FLOP/B", (1650, 310), PALETTE["teal"]),
    ]
    for x, y, label, (tx, ty), color in points:
        ax.scatter([x], [y], color=color, s=64, zorder=6, edgecolor="white", linewidth=1.2)
        ax.annotate(
            label,
            xy=(x, y),
            xytext=(tx, ty),
            fontsize=8.3,
            color=color,
            fontweight=600,
            ha="center",
            arrowprops=dict(arrowstyle="->", color=color, lw=1.0),
        )

    # Regime banners
    ax.text(
        10,
        4.2,
        "Memory-bound 區\n（Decode 主場：靠頻寬、量化、Batching）",
        fontsize=8.8,
        color=PALETTE["muted"],
        ha="center",
        va="bottom",
    )
    ax.text(
        2400,
        4.2,
        "Compute-bound 區\n（Prefill 主場：靠算力、Prefix Cache）",
        fontsize=8.8,
        color=PALETTE["blue"],
        ha="center",
        va="bottom",
    )

    ax.set_xlim(0.5, 10000)
    ax.set_ylim(2, 6200)
    ax.set_xlabel("算術強度 Arithmetic Intensity（FLOPs / Byte）", fontsize=10, labelpad=8)
    ax.set_ylabel("可達算力（TFLOPS）", fontsize=10, labelpad=8)
    ax.grid(True, which="major", color=PALETTE["grid"], lw=0.8, zorder=0)
    ax.legend(loc="upper left", frameon=False, fontsize=9)

    return save_figure(fig, FIGURES_DIR / "fig03-roofline-h100.png")


def build_fig03_prefill_quadratic():
    """Llama-3.3-70B linear vs causal attention FLOPs from 4k to 128k."""
    fig, ax = new_figure(
        "Llama-3.3-70B Prefill 計算量：線性項 vs Causal Attention 二次項",
        "d = 8,192｜L = 80｜P = 70.6B｜Attention 含 causal mask 折半（×0.5）",
        figsize=(8.8, 4.7),
    )

    n_k = np.linspace(4, 128, 300)
    n = n_k * 1024.0
    p = 70.6e9
    d = 8192.0
    layers = 80.0

    linear_pf = (2.0 * p * n) / 1e15
    attn_pf = (4.0 * n * n * d * layers * 0.5) / 1e15
    total_pf = linear_pf + attn_pf

    ax.plot(n_k, total_pf, color=PALETTE["ink"], lw=2.6, label="合計（線性 + Attention）", zorder=4)
    ax.plot(n_k, linear_pf, color=PALETTE["blue"], lw=2.2, ls="--", label="線性項 2Pn（∝ n）", zorder=3)
    ax.plot(n_k, attn_pf, color=PALETTE["accent"], lw=2.2, label="Attention 項 2n²·d·L（∝ n²，含 causal 折半）", zorder=3)

    # Crossover point: 2Pn = 2n^2 d L => n = P / (d * L)
    cross_n = p / (d * layers)
    cross_k = cross_n / 1024.0
    cross_val = (2.0 * p * cross_n) / 1e15
    ax.scatter([cross_k], [cross_val], color=PALETTE["red"], s=65, zorder=5, edgecolor="white", linewidth=1.2)
    ax.annotate(
        f"交叉點 ≈ {cross_k:.0f}k\n（Attention 反超線性項）",
        xy=(cross_k, cross_val),
        xytext=(cross_k - 28, cross_val + 9.5),
        fontsize=8.5,
        color=PALETTE["red"],
        fontweight=600,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
    )

    # Reference dots at 32k and 128k matching ch03 table
    for ctx_k, y_lin, y_att, y_tot, pct in [
        (32, 4.6, 1.4, 6.0, "23%"),
        (128, 18.5, 22.5, 41.0, "55%"),
    ]:
        ax.scatter([ctx_k], [y_tot], color=PALETTE["ink"], s=40, zorder=5)
        offset_x = 0 if ctx_k == 32 else -14
        offset_y = 4.2 if ctx_k == 32 else 2.2
        ax.annotate(
            f"{ctx_k}k：{y_tot:.1f} PF\n（attn 占 {pct}）",
            xy=(ctx_k, y_tot),
            xytext=(ctx_k + offset_x, y_tot + offset_y),
            fontsize=8.2,
            color=PALETTE["ink"],
            ha="center",
            arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=0.8),
        )

    ax.set_xlim(0, 134)
    ax.set_ylim(0, 48)
    ax.set_xticks([4, 16, 32, 64, 96, 128])
    ax.set_xticklabels(["4k", "16k", "32k", "64k", "96k", "128k"])
    ax.set_xlabel("Prompt 長度（tokens）", fontsize=10, labelpad=8)
    ax.set_ylabel("Prefill 計算量（PFLOPs）", fontsize=10, labelpad=8)
    ax.legend(loc="upper left", frameon=False, fontsize=8.8)

    return save_figure(fig, FIGURES_DIR / "fig03-prefill-quadratic.png")


def build_fig05_kv_cache_growth():
    """70B KV cache growth across context length and concurrency vs 69 GB pool."""
    apply_editorial_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.7), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)

    fig.suptitle(
        "70B 模型 KV Cache 成長：架構與量化如何撐開 69 GB 池上限",
        x=0.03,
        y=0.96,
        ha="left",
        fontsize=13.0,
        fontweight=600,
        color=PALETTE["ink"],
    )

    # Panel 1: Single conversation KV vs context length
    ctx_k = np.array([4, 8, 16, 32, 64, 128])
    bytes_gqa_bf16 = 2 * 80 * 8 * 128 * 2  # 327,680 B/token
    bytes_gqa_fp8 = bytes_gqa_bf16 / 2     # 163,840 B/token
    bytes_mha_bf16 = bytes_gqa_bf16 * 8    # 2,621,440 B/token

    kv_mha = (ctx_k * 1024 * bytes_mha_bf16) / 1e9
    kv_gqa_bf16 = (ctx_k * 1024 * bytes_gqa_bf16) / 1e9
    kv_gqa_fp8 = (ctx_k * 1024 * bytes_gqa_fp8) / 1e9

    ax1.plot(ctx_k, kv_mha, color=PALETTE["red"], lw=2.3, marker="o", ms=4.5, label="MHA-64（BF16 KV）")
    ax1.plot(ctx_k, kv_gqa_bf16, color=PALETTE["blue"], lw=2.3, marker="o", ms=4.5, label="GQA-8（BF16 KV）")
    ax1.plot(ctx_k, kv_gqa_fp8, color=PALETTE["teal"], lw=2.3, marker="o", ms=4.5, label="GQA-8（FP8 KV）")
    ax1.axhline(69, color=PALETTE["accent"], ls="--", lw=1.4, zorder=2)
    ax1.text(126, 54, "2×H100 可用 KV 池上限：69 GB", fontsize=8.0, color=PALETTE["accent"], fontweight=600, ha="right", va="top")

    ax1.set_title("（a）單條對話 KV 大小（對數尺度）", loc="left", fontsize=9.8, color=PALETTE["muted"], pad=8)
    ax1.set_yscale("log")
    ax1.set_ylim(0.4, 650)
    ax1.set_xticks([4, 32, 64, 128])
    ax1.set_xticklabels(["4k", "32k", "64k", "128k"])
    ax1.set_xlabel("Context 長度（tokens）", fontsize=9.5, labelpad=6)
    ax1.set_ylabel("KV Cache（GB / 條對話）", fontsize=9.5, labelpad=6)
    ax1.legend(loc="lower right", frameon=False, fontsize=8.0)

    # Panel 2: Max concurrent conversations inside 69 GB pool (2xH100)
    conc_labels = ["4k", "16k", "32k", "64k", "128k"]
    conc_k = np.array([4, 16, 32, 64, 128])
    pool = 69.0
    max_gqa_bf16 = pool / ((conc_k * 1024 * bytes_gqa_bf16) / 1e9)
    max_gqa_fp8 = pool / ((conc_k * 1024 * bytes_gqa_fp8) / 1e9)
    max_mha_bf16 = pool / ((conc_k * 1024 * bytes_mha_bf16) / 1e9)

    x = np.arange(len(conc_labels))
    w = 0.26
    b1 = ax2.bar(x - w, max_mha_bf16, width=w, color=PALETTE["red"], label="MHA-64（BF16）", zorder=3)
    b2 = ax2.bar(x, max_gqa_bf16, width=w, color=PALETTE["blue"], label="GQA-8（BF16）", zorder=3)
    b3 = ax2.bar(x + w, max_gqa_fp8, width=w, color=PALETTE["teal"], label="GQA-8（FP8 KV）", zorder=3)

    for bars, color in [(b2, PALETTE["blue"]), (b3, PALETTE["teal"])]:
        for bar in bars:
            h = bar.get_height()
            ax2.text(
                bar.get_x() + bar.get_width() / 2,
                h + 1.8,
                f"{int(h)}",
                ha="center",
                va="bottom",
                fontsize=7.3,
                color=color,
                fontweight=600,
            )

    ax2.set_title("（b）69 GB KV 池可容納並發數（2×H100）", loc="left", fontsize=9.8, color=PALETTE["muted"], pad=8)
    ax2.set_xticks(x)
    ax2.set_xticklabels(conc_labels)
    ax2.set_ylim(0, 120)
    ax2.set_xlabel("每條對話 Context 長度", fontsize=9.5, labelpad=6)
    ax2.set_ylabel("理論最大並發對話數", fontsize=9.5, labelpad=6)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.0)

    return save_figure(fig, FIGURES_DIR / "fig05-kv-cache-growth.png", tight_rect=(0, 0, 1, 0.90))


def build_fig09_ttft_tpot_tradeoff():
    """Continuous batching throughput vs TPOT Pareto tradeoff curve."""
    fig, ax = new_figure(
        "Continuous Batching 的帕累托取捨：吞吐量 vs TPOT 尾延遲",
        "Llama-3.1-8B（BF16 16 GB，4k context ≈ 0.54 GB/條）｜單卡 H100 一階模型（ch03 表）",
        figsize=(8.8, 4.8),
    )

    batches = np.array([1, 4, 8, 16, 32, 48, 64, 80, 100, 128])
    w_gb = 16.0
    kv_per_seq = 0.54
    bw_gbs = 3350.0

    traffic_gb = w_gb + batches * kv_per_seq
    tpot_ms = (traffic_gb / bw_gbs) * 1000.0
    throughput = batches / (tpot_ms / 1000.0)

    feasible = batches <= 100
    infeasible = batches >= 100

    # Shaded sweet-spot band (illustrative SLO target: TPOT <= 15 ms)
    ax.axvspan(0, 15.5, color="#eef7f5", alpha=0.75, zorder=0)
    ax.axvline(15.0, color=PALETTE["teal"], ls=":", lw=1.2, zorder=2)
    ax.text(14.7, 5750, "典型互動式 TPOT 上限\n（≈15 ms/tok）", fontsize=8.0, color=PALETTE["teal"], ha="right", va="top")

    ax.plot(tpot_ms[feasible], throughput[feasible], color=PALETTE["blue"], lw=2.6, label="可行區間（KV 池內）", zorder=3)
    ax.plot(tpot_ms[infeasible], throughput[infeasible], color=PALETTE["red"], lw=2.2, ls="--", label="理論延伸（超過 54 GB KV 池）", zorder=3)

    ax.scatter(tpot_ms[feasible], throughput[feasible], color=PALETTE["blue"], s=44, edgecolor="white", linewidth=1.0, zorder=4)
    ax.scatter(tpot_ms[batches == 128], throughput[batches == 128], color=PALETTE["red"], s=48, marker="x", lw=2.0, zorder=5)

    # Annotate key batch sizes
    annots = [
        (1, (2.6, 80), "B=1（202 tok/s）"),
        (8, (2.5, -260), "B=8（1,320 tok/s）"),
        (32, (-2.6, 620), "B=32\n3,230 tok/s"),
        (64, (1.4, -920), "B=64（甜蜜點）\n4,260 tok/s"),
        (100, (0.2, -980), "B≈100 KV 池撞牆\n~4,800 tok/s"),
        (128, (-2.0, 560), "B=128\n（裝不下）"),
    ]
    for b_val, (dx, dy), txt in annots:
        idx = int(np.where(batches == b_val)[0][0])
        x_pt, y_pt = tpot_ms[idx], throughput[idx]
        c = PALETTE["red"] if b_val >= 100 else PALETTE["ink"]
        ax.annotate(
            txt,
            xy=(x_pt, y_pt),
            xytext=(x_pt + dx, y_pt + dy),
            fontsize=8.0,
            color=c,
            ha="center",
            fontweight=600 if b_val in (64, 100) else 400,
            arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=0.8),
        )

    ax.axhline(6200, color=PALETTE["muted"], ls="--", lw=1.0, alpha=0.7, zorder=1)
    ax.text(5.2, 6030, "頻寬漸近天花板：3,350 ÷ 0.54 ≈ 6,200 tok/s", fontsize=7.9, color=PALETTE["muted"], va="top")

    ax.set_xlim(3.5, 28.0)
    ax.set_ylim(0, 6500)
    ax.set_xlabel("每 Token 生成延遲 TPOT / ITL（ms，越低越快）", fontsize=10, labelpad=8)
    ax.set_ylabel("系統總吞吐 Throughput（tok/s，越高越省）", fontsize=10, labelpad=8)
    ax.legend(loc="lower right", frameon=False, fontsize=8.6)

    return save_figure(fig, FIGURES_DIR / "fig09-ttft-tpot-tradeoff.png")


def main():
    apply_editorial_style()
    outputs = [
        build_fig03_roofline_h100(),
        build_fig03_prefill_quadratic(),
        build_fig05_kv_cache_growth(),
        build_fig09_ttft_tpot_tradeoff(),
    ]
    for path in outputs:
        print(f"generated: {path}")


if __name__ == "__main__":
    main()
