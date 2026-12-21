"""Generate 6 publication-grade editorial figures for mech《機制之下》.

Run from repository root or book directory:
    python3 books/backend-mechanisms/build_figures.py
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
OUT_DIR = BOOK_DIR / "book-src" / "figures"
sys.path.insert(0, str(BOOK_DIR.parents[1] / "tools" / "md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402


def fig_retry_backoff():
    """1. Synchronized exponential backoff spikes vs Full Jitter smoothed load."""
    rng = np.random.default_rng(42)
    n_clients = 1000
    base = 1.0
    cap = 16.0
    t_max = 10.5
    bin_width = 0.25
    edges = np.arange(0, t_max + bin_width, bin_width)
    centers = edges[:-1] + bin_width / 2

    # Simulate 4 failed rounds (attempt = 0, 1, 2, 3) after an outage at t=0
    sync_times = []
    jitter_times = []
    for attempt in range(4):
        d = min(cap, base * (2 ** attempt))
        # Synchronized backoff: all clients retry at cumulative exact instants
        t_sync = sum(min(cap, base * (2 ** k)) for k in range(attempt + 1))
        if t_sync <= t_max:
            sync_times.append(np.full(n_clients, t_sync))
        # Full jitter: each client samples sleep ~ U(0, d) independently per round
        if attempt == 0:
            j_cum = rng.uniform(0, d, size=n_clients)
        else:
            j_cum = prev_j + rng.uniform(0, d, size=n_clients)
        prev_j = j_cum
        jitter_times.append(j_cum[j_cum <= t_max])

    sync_all = np.concatenate(sync_times)
    jitter_all = np.concatenate(jitter_times)

    sync_hist, _ = np.histogram(sync_all, bins=edges)
    jitter_hist, _ = np.histogram(jitter_all, bins=edges)

    fig, ax = new_figure(
        "同步指數退避 vs Full Jitter：1,000 個 client 故障後的重試到達分布",
        "固定隨機種子模擬（base = 1s，cap = 16s，前 4 輪重試，每 0.25s 統計一次）",
        figsize=(8.8, 4.6),
    )

    ax.bar(
        centers,
        sync_hist,
        width=bin_width * 0.72,
        color=PALETTE["red"],
        alpha=0.82,
        label="無 jitter 的同步指數退避（驚群尖峰）",
        zorder=3,
    )
    ax.fill_between(centers, jitter_hist, color=PALETTE["teal"], alpha=0.22, zorder=4)
    ax.plot(
        centers,
        jitter_hist,
        color=PALETTE["teal"],
        lw=2.2,
        label="Full Jitter：sleep ~ U(0, min(cap, base × 2$^{attempt}$))",
        zorder=5,
    )

    for tx, lbl in [(1.0, "第 1 輪\n1s"), (3.0, "第 2 輪\n+2s"), (7.0, "第 3 輪\n+4s")]:
        ax.annotate(
            lbl,
            xy=(tx + 0.125, 1000),
            xytext=(tx + 0.55, 920),
            fontsize=8.5,
            color=PALETTE["red"],
            va="top",
            ha="left",
            arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
        )

    ax.set_xlim(0, t_max)
    ax.set_ylim(0, 1280)
    ax.set_xlabel("故障發生後時間（秒）", fontsize=9.5, labelpad=6)
    ax.set_ylabel("每 0.25 秒重試請求數", fontsize=9.5, labelpad=6)
    ax.legend(
        frameon=False,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.99),
        ncol=2,
        fontsize=8.4,
    )

    save_figure(fig, OUT_DIR / "fig-retry-backoff.png", strict_glyphs=True)


def fig_lsm_vs_btree():
    """2. Write vs Read vs Space amplification across B-Tree, Size-Tiered LSM, Leveled LSM."""
    engines = ["B-Tree\n（16 KiB 頁）", "Size-Tiered\nLSM", "Leveled LSM\n（RocksDB）"]
    x = np.arange(len(engines))

    # Grounded in lsm-vs-btree.md:
    # - 100 B update on 16 KiB InnoDB page -> WA ~164x
    # - Leveled LSM (1+2+10+10+10) -> WA ~33x
    # - Size-Tiered LSM -> much lower WA (~10x representative), higher RA & SA (~2.0x)
    metrics = [
        (
            "寫放大（WA，100 B 小筆更新）",
            [164, 10, 33],
            ["~164×\n隨機 I/O", "~10×\n順序 I/O", "~33×\n順序 I/O"],
            PALETTE["accent"],
            205,
        ),
        (
            "讀放大（RA，典型點查／層數示意）",
            [1.0, 8.0, 3.0],
            ["~1×\n單一路徑", "高\n（跨多桶）", "中低\n（每層不重疊）"],
            PALETTE["blue"],
            10.5,
        ),
        (
            "空間放大（SA，磁碟空間倍率）",
            [1.4, 2.0, 1.1],
            ["~1.3–1.5×\n頁碎片", "~2.0×\n合併雙倍峰值", "~1.1×\n舊版迅速回收"],
            PALETTE["teal"],
            2.55,
        ),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(9.6, 4.3), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "儲存引擎三放大比較：B-Tree vs Size-Tiered LSM vs Leveled LSM",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.88,
        "以 100 B 小筆更新與 RocksDB 預設層級比例（10×）為基準；讀／空間放大為典型量級示意",
        fontsize=9.2,
        color=PALETTE["muted"],
    )

    for ax, (title, vals, labels, color, ymax) in zip(axes, metrics):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)

        bars = ax.bar(x, vals, width=0.58, color=color, alpha=0.86, zorder=3)
        for bar, lbl in zip(bars, labels):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + ymax * 0.03,
                lbl,
                ha="center",
                va="bottom",
                fontsize=7.9,
                color=PALETTE["ink"],
                linespacing=1.25,
            )

        ax.set_title(title, fontsize=9.2, color=PALETTE["ink"], pad=10, fontweight=600)
        ax.set_xticks(x)
        ax.set_xticklabels(engines, fontsize=8.1, color=PALETTE["muted"])
        ax.set_ylim(0, ymax)
        ax.tick_params(axis="y", labelsize=8)

    save_figure(fig, OUT_DIR / "fig-lsm-vs-btree.png", strict_glyphs=True, tight_rect=(0, 0, 1, 0.85))


def fig_queueing_kingman():
    """3. Kingman's equation normalized wait time vs utilization across variability."""
    rho = np.linspace(0.0, 0.95, 400)
    u_term = rho / (1.0 - rho)

    fig, ax = new_figure(
        "Kingman 公式：利用率逼近 1 時，排隊等待時間的雙曲線爆炸",
        "正規化等待時間 Wq / (1/μ) ≈ V × ρ/(1−ρ)，其中 V = (Ca$^2$ + Cs$^2$) / 2 為變異性因子",
        figsize=(8.8, 4.6),
    )

    # Target utilization band (70-80%)
    ax.axvspan(0.70, 0.80, color=PALETTE["wash"], alpha=0.95, zorder=1)
    ax.axvline(0.70, color=PALETTE["grid"], lw=1.0, ls="--", zorder=2)
    ax.axvline(0.80, color=PALETTE["grid"], lw=1.0, ls="--", zorder=2)
    ax.text(
        0.75,
        74,
        "建議緩衝帶\n70%–80%",
        ha="center",
        va="top",
        fontsize=8.3,
        color=PALETTE["muted"],
        bbox=dict(boxstyle="round,pad=0.25", fc=PALETTE["bg"], ec=PALETTE["grid"], lw=0.8),
    )

    curves = [
        (0.5, PALETTE["teal"], "低變異：V = 0.5（較規律／定速流量）"),
        (1.0, PALETTE["blue"], "基準 M/M/1：V = 1（指數到達與服務）"),
        (4.0, PALETTE["red"], "高變異：V = 4（突發流量＋長尾查詢）"),
    ]

    for v, color, label in curves:
        y = v * u_term
        ax.plot(rho, y, color=color, lw=2.3, label=label, zorder=4)
        # Annotate at rho=0.90 without crossing curves
        y90 = v * (0.90 / 0.10)
        ax.scatter([0.90], [y90], color=color, s=30, zorder=5)
        if v == 4.0:
            xytext, ha = (0.86, 42.0), "right"
        elif v == 1.0:
            xytext, ha = (0.912, 13.0), "left"
        else:
            xytext, ha = (0.912, 2.2), "left"
        ax.annotate(
            f"ρ=0.90 → {y90:.1f}×",
            xy=(0.90, y90),
            xytext=xytext,
            fontsize=7.9,
            color=color,
            ha=ha,
            va="center",
            bbox=dict(boxstyle="round,pad=0.16", fc=PALETTE["bg"], ec="none", alpha=0.88),
            arrowprops=dict(arrowstyle="-", color=color, lw=0.7, alpha=0.7),
        )

    ax.set_xlim(0.0, 1.01)
    ax.set_ylim(0, 78)
    ax.set_xticks(np.arange(0.0, 1.0, 0.1))
    ax.set_xticklabels([f"{int(round(t*100))}%" for t in np.arange(0.0, 1.0, 0.1)])
    ax.set_xlabel("系統利用率 ρ = λ / μ", fontsize=9.5, labelpad=6)
    ax.set_ylabel("正規化平均排隊等待 Wq / (1/μ)", fontsize=9.5, labelpad=6)
    ax.legend(frameon=False, loc="upper left", fontsize=8.8)

    save_figure(fig, OUT_DIR / "fig-queueing-kingman.png", strict_glyphs=True)


def fig_tail_latency_fanout():
    """4. Probability of hitting at least one slow downstream call vs fan-out N."""
    n = np.arange(1, 101)
    curves = [
        (0.95, PALETTE["red"], "單節點 p95（每次 5% 機率慢）"),
        (0.99, PALETTE["accent"], "單節點 p99（每次 1% 機率慢）"),
        (0.999, PALETTE["blue"], "單節點 p99.9（每次 0.1% 機率慢）"),
    ]

    fig, ax = new_figure(
        "扇出放大效應：等齊 N 個下游呼叫時，至少撞到一次慢尾巴的機率",
        "假設各下游獨立，P(至少一慢) = 1 − p$^N$",
        figsize=(8.8, 4.6),
    )

    for p, color, label in curves:
        prob = (1.0 - p ** n) * 100.0
        ax.plot(n, prob, color=color, lw=2.3, label=label, zorder=4)

    # Highlight chapter worked examples on p99 curve: N=50 -> 39.5%, N=100 -> 63.4%
    for nx, text_xy, txt in [
        (50, (53, 25), "N = 50\n39.5% 請求踩到慢尾"),
        (100, (73, 35), "N = 100\n63.4% 請求踩到慢尾"),
    ]:
        py = (1.0 - 0.99 ** nx) * 100.0
        ax.scatter([nx], [py], color=PALETTE["accent"], s=40, zorder=5)
        ax.annotate(
            txt,
            xy=(nx, py),
            xytext=text_xy,
            fontsize=8.3,
            color=PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.25", fc=PALETTE["bg"], ec=PALETTE["accent"], lw=0.8),
            arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.1),
        )

    ax.set_xlim(1, 102)
    ax.set_ylim(0, 105)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
    ax.set_xlabel("並行扇出節點數 N（需等齊全部回應）", fontsize=9.5, labelpad=6)
    ax.set_ylabel("整體請求撞到慢尾巴的機率", fontsize=9.5, labelpad=6)
    ax.legend(frameon=False, loc="center right", bbox_to_anchor=(0.98, 0.78), fontsize=8.8)

    save_figure(fig, OUT_DIR / "fig-tail-latency-fanout.png", strict_glyphs=True)


def fig_consistent_hashing():
    """5. Key remapping fraction when adding 1 node to N nodes."""
    n = np.arange(1, 51)
    mod_remap = (n / (n + 1)) * 100.0
    ch_remap = (1.0 / (n + 1)) * 100.0

    fig, ax = new_figure(
        "從 N 擴充到 N + 1 個節點時，需要重新映射的 key 比例",
        "取模雜湊 hash(key) % N vs 一致性雜湊／Jump Consistent Hash",
        figsize=(8.8, 4.6),
    )

    ax.plot(
        n,
        mod_remap,
        color=PALETTE["red"],
        lw=2.3,
        label="取模雜湊：N / (N + 1)（隨節點增加逼近 100%）",
        zorder=4,
    )
    ax.plot(
        n,
        ch_remap,
        color=PALETTE["teal"],
        lw=2.3,
        label="一致性雜湊／Jump Hash：1 / (N + 1)（節點越多擾動越小）",
        zorder=4,
    )

    # Highlight N = 4 -> 5 worked example
    ax.axvline(4, color=PALETTE["grid"], lw=1.1, ls="--", zorder=2)
    ax.scatter([4], [80.0], color=PALETTE["red"], s=42, zorder=5)
    ax.scatter([4], [20.0], color=PALETTE["teal"], s=42, zorder=5)
    ax.annotate(
        "N = 4 → 5：80%\n（約 800 萬／1,000 萬 key 搬家）",
        xy=(4, 80.0),
        xytext=(9, 68),
        fontsize=8.3,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.25", fc=PALETTE["bg"], ec=PALETTE["red"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1),
    )
    ax.annotate(
        "N = 4 → 5：20%\n（約 200 萬 key 搬家）",
        xy=(4, 20.0),
        xytext=(9, 28),
        fontsize=8.3,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.25", fc=PALETTE["bg"], ec=PALETTE["teal"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.1),
    )

    ax.set_xlim(1, 50)
    ax.set_ylim(0, 105)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
    ax.set_xlabel("擴充前節點數 N", fontsize=9.5, labelpad=6)
    ax.set_ylabel("歸屬改變（需搬動）的 key 比例", fontsize=9.5, labelpad=6)
    ax.legend(frameon=False, loc="center right", bbox_to_anchor=(0.98, 0.50), fontsize=8.8)

    save_figure(fig, OUT_DIR / "fig-consistent-hashing.png", strict_glyphs=True)


def fig_sli_slo_burn():
    """6. 30-day 99.9% SLO error budget remaining under 1x, 6x, 14.4x burn rates."""
    days = np.linspace(0, 30, 500)
    b1 = np.clip(100.0 * (1.0 - (1.0 / 30.0) * days), 0, 100)
    b6 = np.clip(100.0 * (1.0 - (6.0 / 30.0) * days), 0, 100)
    b14 = np.clip(100.0 * (1.0 - (14.4 / 30.0) * days), 0, 100)

    fig, ax = new_figure(
        "30 天 99.9% SLO 錯誤預算消耗曲線（1× / 6× / 14.4× 燃燒速率）",
        "總預算 = 0.1%（43.2 分鐘／月）；虛線標示多視窗告警門檻對應的預算消耗比例",
        figsize=(8.8, 4.6),
    )

    ax.plot(days, b1, color=PALETTE["teal"], lw=2.3, label="1× 基準：30 天耗盡（工單級，3 天燒 10%）", zorder=4)
    ax.plot(days, b6, color=PALETTE["accent"], lw=2.3, label="6× 燃燒：5 天耗盡（Page：6 小時燒 5%）", zorder=4)
    ax.plot(days, b14, color=PALETTE["red"], lw=2.3, label="14.4× 燃燒：50 小時（~2.1 天）耗盡（緊急 Page：1 小時燒 2%）", zorder=4)

    # Mark multi-window alert thresholds: 2% consumed (98% left) and 5% consumed (95% left)
    ax.axhline(98.0, color=PALETTE["red"], lw=0.9, ls="--", alpha=0.55, zorder=2)
    ax.axhline(95.0, color=PALETTE["accent"], lw=0.9, ls="--", alpha=0.55, zorder=2)

    ax.scatter([1.0 / 24.0], [98.0], color=PALETTE["red"], s=36, zorder=5)
    ax.scatter([6.0 / 24.0], [95.0], color=PALETTE["accent"], s=36, zorder=5)

    ax.annotate(
        "14.4×：1 小時消耗 2% 預算\n（剩 98%，觸發緊急 Page）",
        xy=(1.0 / 24.0, 98.0),
        xytext=(3.8, 92.0),
        fontsize=7.9,
        color=PALETTE["red"],
        bbox=dict(boxstyle="round,pad=0.22", fc=PALETTE["bg"], ec=PALETTE["red"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
    )
    ax.annotate(
        "6×：6 小時消耗 5% 預算\n（剩 95%，觸發 Page）",
        xy=(6.0 / 24.0, 95.0),
        xytext=(5.2, 54.0),
        fontsize=7.9,
        color=PALETTE["accent"],
        bbox=dict(boxstyle="round,pad=0.22", fc=PALETTE["bg"], ec=PALETTE["accent"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
    )

    # Exhaustion points
    ax.scatter([50.0 / 24.0, 5.0, 30.0], [0, 0, 0], color=[PALETTE["red"], PALETTE["accent"], PALETTE["teal"]], s=32, zorder=5)
    ax.text(2.35, 5.2, "2.1 天", fontsize=7.8, color=PALETTE["red"], ha="left")
    ax.text(5.35, 5.2, "5 天", fontsize=7.8, color=PALETTE["accent"], ha="left")
    ax.text(29.6, 8.2, "30 天", fontsize=7.8, color=PALETTE["teal"], ha="right")

    ax.set_xlim(0, 30.5)
    ax.set_ylim(-2, 106)
    ax.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax.set_xlabel("經過時間（天）", fontsize=9.5, labelpad=6)
    ax.set_ylabel("剩餘錯誤預算比例", fontsize=9.5, labelpad=6)
    ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(0.99, 0.85), fontsize=8.2)

    save_figure(fig, OUT_DIR / "fig-sli-slo-burn.png", strict_glyphs=True)


def main():
    font = apply_editorial_style()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Using CJK font: {font}")
    for fn in [
        fig_retry_backoff,
        fig_lsm_vs_btree,
        fig_queueing_kingman,
        fig_tail_latency_fanout,
        fig_consistent_hashing,
        fig_sli_slo_burn,
    ]:
        fn()
        print(f"Generated {fn.__name__}")


if __name__ == "__main__":
    main()
