"""Generate publication-grade editorial PNG figures for《注意力機制的原理》.

Uses shared editorial styling from tools/md-reader/plot_style.py with
strict_glyphs=True to guarantee zero missing CJK or symbol glyphs.
"""

import sys
from pathlib import Path

import matplotlib.colors as mcolors
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
OUT_DIR = BOOK_DIR / "book-src" / "figures"
sys.path.insert(0, str(BOOK_DIR.parents[1] / "tools/md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure  # noqa: E402


def softmax(x, axis=-1):
    z = x - np.max(x, axis=axis, keepdims=True)
    e = np.exp(z)
    return e / np.sum(e, axis=axis, keepdims=True)


def fig05_softmax_temp():
    scores = np.array([4.0, 2.0, 0.0])  # canonical raw scores [animal, street, it]
    temps = np.geomspace(0.2, 8.0, 300)
    probs = np.array([softmax(scores / t) for t in temps])

    fig, ax = new_figure(
        "Softmax 溫度縮放：同一組分數如何從「尖」變「平」",
        "脊椎原始分數 [animal=4, street=2, it=0]；T 越小越接近 argmax，T 越大越接近均勻分布 (1/3)",
        figsize=(8.8, 4.7),
    )

    labels = ["animal (score=4)", "street (score=2)", "it (score=0)"]
    colors = [PALETTE["accent"], PALETTE["blue"], PALETTE["teal"]]
    for i in range(3):
        ax.plot(temps, probs[:, i], color=colors[i], lw=2.4, label=labels[i], zorder=3)

    ax.axhline(1 / 3, color=PALETTE["muted"], ls=":", lw=1.1, zorder=1)
    ax.text(7.6, 1 / 3 + 0.025, "均勻分布 1/3", ha="right", va="bottom", fontsize=8.5, color=PALETTE["muted"])

    # Highlight chapter benchmark temperatures
    marks = [
        (0.5, "T=0.5\n[0.982, 0.018, 0.0003]", (0.46, 0.72), "right"),
        (1.0, "T=1（未縮放）\n[0.867, 0.117, 0.016]", (1.0, 0.56), "center"),
        (2.0, "T=2（除 √4 正典）\n[0.665, 0.245, 0.090]", (2.15, 0.80), "left"),
    ]
    for t_val, note, (tx, ty), ha in marks:
        p = softmax(scores / t_val)
        ax.axvline(t_val, color=PALETTE["grid"], ls="--", lw=1.2, zorder=1)
        ax.scatter([t_val], [p[0]], color=PALETTE["accent"], s=36, zorder=4, edgecolor="white", lw=0.8)
        ax.scatter([t_val], [p[1]], color=PALETTE["blue"], s=28, zorder=4, edgecolor="white", lw=0.8)
        ax.scatter([t_val], [p[2]], color=PALETTE["teal"], s=28, zorder=4, edgecolor="white", lw=0.8)
        ax.annotate(
            note,
            xy=(t_val, p[0]),
            xytext=(tx, ty),
            ha=ha,
            va="center",
            fontsize=8.2,
            color=PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.28", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.8),
            arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=0.9, shrinkA=2, shrinkB=4),
        )

    ax.set_xscale("log")
    ax.set_xticks([0.25, 0.5, 1.0, 2.0, 4.0, 8.0])
    ax.get_xaxis().set_major_formatter(plt.ScalarFormatter())
    ax.xaxis.set_minor_formatter(plt.NullFormatter())
    ax.set_xticklabels(["0.25", "0.5", "1", "2", "4", "8"])
    ax.set_xlim(0.2, 8.0)
    ax.set_ylim(-0.02, 1.07)
    ax.set_xlabel("溫度 T（對數刻度）", fontsize=10, labelpad=6)
    ax.set_ylabel("注意力權重 α", fontsize=10, labelpad=6)
    ax.legend(frameon=False, loc="center left", bbox_to_anchor=(0.01, 0.42), fontsize=9)

    return save_figure(fig, OUT_DIR / "fig05-softmax-temp.png")


def fig07_attention_heatmap():
    # Exact numbers from ch11 Worked example
    tokens = ["animal", "street", "it"]
    scores = np.array([
        [3.0, 1.0, 0.0],
        [1.0, 3.0, 0.0],
        [2.0, 1.0, 0.0],  # canonical spine row
    ])
    bidir = softmax(scores, axis=-1)

    causal_mask = np.triu(np.full((3, 3), -np.inf), k=1)
    causal = softmax(scores + causal_mask, axis=-1)

    cmap = mcolors.LinearSegmentedColormap.from_list(
        "editorial_amber", ["#fbf9f4", "#f0d7b8", "#d78b4b", PALETTE["accent"]]
    )

    fig, axes = plt.subplots(1, 2, figsize=(8.9, 4.35), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "3×3 注意力權重熱圖：雙向 vs 因果遮罩",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.885,
        "縮放後分數列為 [3,1,0]、[1,3,0]、[2,1,0]（it 列為全書正典）；上三角填入 −∞ 後 softmax 自動歸零",
        fontsize=9.5,
        color=PALETTE["muted"],
    )

    panels = [
        (axes[0], bidir, "雙向（無遮罩，如 BERT）", False),
        (axes[1], causal, "因果遮罩（只看左邊，如 GPT）", True),
    ]

    for ax, mat, title, is_causal in panels:
        ax.imshow(mat, cmap=cmap, vmin=0.0, vmax=1.0, aspect="equal")
        ax.set_title(title, fontsize=10.5, fontweight=600, color=PALETTE["ink"], pad=10)
        ax.set_xticks(range(3))
        ax.set_yticks(range(3))
        ax.set_xticklabels([f"key: {t}" for t in tokens], fontsize=9, color=PALETTE["ink"])
        ax.set_yticklabels([f"q: {t}" for t in tokens], fontsize=9, color=PALETTE["ink"])
        ax.tick_params(length=0)
        for spine in ax.spines.values():
            spine.set_color(PALETTE["grid"])
            spine.set_linewidth(1.0)

        for r in range(3):
            for c in range(3):
                val = mat[r, c]
                if is_causal and c > r:
                    rect = patches.Rectangle(
                        (c - 0.5, r - 0.5), 1, 1,
                        facecolor="#ede9e1", edgecolor=PALETTE["grid"],
                        hatch="///", lw=0.6,
                    )
                    ax.add_patch(rect)
                    ax.text(c, r, "0.000\n(−∞ 遮罩)", ha="center", va="center", fontsize=8.0, color=PALETTE["muted"])
                else:
                    txt_color = "#ffffff" if val >= 0.55 else PALETTE["ink"]
                    weight = 600 if (r == 2 and c == 0) else "normal"
                    ax.text(c, r, f"{val:.3f}", ha="center", va="center", fontsize=10.2, color=txt_color, fontweight=weight)

        # Highlight canonical spine row (it)
        hl = patches.Rectangle((-0.49, 1.51), 2.98, 0.98, fill=False, edgecolor=PALETTE["blue"], lw=1.8, linestyle="--")
        ax.add_patch(hl)

    fig.text(
        0.5, 0.035,
        "虛線框為脊椎 it 列（[0.665, 0.245, 0.090]）：在最右側因此雙向與因果完全一致；上排 animal/street 的未來權重被因果遮罩歸零",
        ha="center", fontsize=8.5, color=PALETTE["muted"],
    )
    return save_figure(fig, OUT_DIR / "fig07-attention-heatmap.png", tight_rect=(0.01, 0.07, 0.99, 0.87))


def fig09_positional_encoding():
    max_pos = 50
    d_model = 64
    pos = np.arange(max_pos)[:, None]
    i = np.arange(0, d_model, 2)[None, :]
    div_term = np.power(10000.0, i / d_model)
    pe = np.zeros((max_pos, d_model))
    pe[:, 0::2] = np.sin(pos / div_term)
    pe[:, 1::2] = np.cos(pos / div_term)

    cmap = mcolors.LinearSegmentedColormap.from_list(
        "editorial_div", [PALETTE["blue"], "#f7f5f0", PALETTE["accent"]]
    )

    fig, ax = new_figure(
        "正弦位置編碼矩陣：不同頻率的波構成唯一指紋",
        "d_model = 64、位置 pos = 0–49；左側維度高頻振盪（精細定位），右側維度緩慢變化（粗略段落）",
        figsize=(8.9, 4.7),
        y_grid=False,
    )
    im = ax.imshow(pe, cmap=cmap, vmin=-1.0, vmax=1.0, aspect="auto", interpolation="nearest")
    ax.set_xlabel("向量維度 j（偶數維 sin、奇數維 cos）", fontsize=10, labelpad=6)
    ax.set_ylabel("位置索引 pos", fontsize=10, labelpad=6)
    ax.set_xticks([0, 8, 16, 24, 32, 40, 48, 56, 63])
    ax.set_yticks([0, 10, 20, 30, 40, 49])
    ax.spines["left"].set_color(PALETTE["muted"])
    ax.spines["bottom"].set_color(PALETTE["muted"])

    cbar = fig.colorbar(im, ax=ax, pad=0.025, fraction=0.032)
    cbar.outline.set_edgecolor(PALETTE["grid"])
    cbar.set_ticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    cbar.set_label("編碼值 PE(pos, j)", fontsize=9, color=PALETTE["muted"])
    cbar.ax.tick_params(colors=PALETTE["muted"], labelsize=8.5)

    # Increase subtitle padding so frequency markers sit cleanly above the heatmap
    ax.set_title(
        "d_model = 64、位置 pos = 0–49；左側維度高頻振盪（精細定位），右側維度緩慢變化（粗略段落）",
        loc="left",
        fontsize=9.8,
        color=PALETTE["muted"],
        pad=24,
    )
    ax.text(8, -1.6, "高頻（波長 ≈ 2π）", ha="center", va="bottom", fontsize=8.3, color=PALETTE["ink"])
    ax.text(53, -1.6, "低頻（波長 ≈ 10000·2π）", ha="center", va="bottom", fontsize=8.3, color=PALETTE["ink"])

    return save_figure(fig, OUT_DIR / "fig09-positional-encoding.png", tight_rect=(0.0, 0.0, 1.0, 0.90))


def fig10_rope_decay():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.35), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "RoPE 的頻率振盪與長程相對衰減（Long-Term Decay）",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    fig.text(
        0.04,
        0.885,
        "單一頻率只會週期性回繞；將 d/2 個幾何級數頻率的 cos 疊加後，內積隨相對距離 |m−n| 平滑衰減",
        fontsize=9.5,
        color=PALETTE["muted"],
    )

    # Left: single frequency θ = 60° (ch10 worked example)
    d_cont = np.linspace(0, 12, 300)
    theta = np.pi / 3.0
    y_single = np.cos(d_cont * theta)
    ax1.axhline(0, color=PALETTE["grid"], lw=1.0)
    ax1.plot(d_cont, y_single, color=PALETTE["blue"], lw=2.2, label="單一頻率 θ = 60°")
    pts_x = np.array([0, 1, 2, 3, 4, 6])
    pts_y = np.cos(pts_x * theta)
    ax1.scatter(pts_x, pts_y, color=PALETTE["accent"], s=34, zorder=4, edgecolor="white", lw=0.7)
    ax1.annotate("繞一圈回滿分 (+1)", xy=(6, 1.0), xytext=(7.2, 0.78), fontsize=8.0, color=PALETTE["accent"],
                 arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=0.9))
    ax1.set_title("單一 2D 平面（ch10 手算範例）", fontsize=10.2, fontweight=600, color=PALETTE["ink"], pad=8)
    ax1.set_xlabel("相對距離 |m−n|", fontsize=9.5)
    ax1.set_ylabel("旋轉後內積 cos((m−n)θ)", fontsize=9.5)
    ax1.set_ylim(-1.18, 1.25)
    ax1.set_xlim(-0.3, 12.3)
    ax1.set_xticks([0, 2, 4, 6, 8, 10, 12])
    ax1.grid(axis="y", color=PALETTE["grid"], lw=0.8)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.spines["left"].set_color(PALETTE["grid"])
    ax1.spines["bottom"].set_color(PALETTE["muted"])

    # Right: multi-frequency decay for d_k=64 (32 planes) vs d_k=4 (2 planes)
    dist = np.arange(0, 257)
    def avg_rope_cos(dk, base=10000.0):
        idx = np.arange(0, dk // 2)
        thetas = np.power(base, -2.0 * idx / dk)
        return np.mean(np.cos(dist[:, None] * thetas[None, :]), axis=1)

    decay_64 = avg_rope_cos(64)
    decay_4 = avg_rope_cos(4)
    ax2.axhline(0, color=PALETTE["grid"], lw=1.0)
    ax2.plot(dist, decay_4, color=PALETTE["muted"], lw=1.2, alpha=0.65, label="d=4（僅 2 個平面）")
    ax2.plot(dist, decay_64, color=PALETTE["accent"], lw=2.3, label="$d_k$=64（32 個平面）")
    ax2.set_title("多頻率疊加（base = 10000）", fontsize=10.2, fontweight=600, color=PALETTE["ink"], pad=8)
    ax2.set_xlabel("相對距離 |m−n|", fontsize=9.5)
    ax2.set_ylabel("平均相對內積", fontsize=9.5)
    ax2.set_ylim(-0.25, 1.08)
    ax2.set_xlim(0, 256)
    ax2.grid(axis="y", color=PALETTE["grid"], lw=0.8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.spines["left"].set_color(PALETTE["grid"])
    ax2.spines["bottom"].set_color(PALETTE["muted"])
    ax2.legend(frameon=False, loc="upper right", fontsize=8.8)

    return save_figure(fig, OUT_DIR / "fig10-rope-decay.png", tight_rect=(0.01, 0.0, 0.99, 0.87))


def fig14_flops_crossover():
    d = 4096.0
    n = np.geomspace(128, 1_048_576, 300)

    # Leading FLOPs per layer (single head equivalence / total d):
    # Standard: QK^T (2 n^2 d) + AV (2 n^2 d) = 4 n^2 d
    # Linear:   phi(K)^T V (2 n d^2) + phi(Q)(...) (2 n d^2) = 4 n d^2
    # Sparse:   O(n sqrt(n) d) reference -> 4 n sqrt(n) d
    # Exact crossover between standard and linear is at n = d = 4096.
    flops_std = 4.0 * (n ** 2) * d
    flops_sparse = 4.0 * n * np.sqrt(n) * d
    flops_lin = 4.0 * n * (d ** 2)

    fig, ax = new_figure(
        "注意力計算量交叉點：平方 O($n^2 d$) vs 線性 O($n d^2$)",
        "固定維度 d = 4096（單層 $QK^T$ + AV 主導項 $4n^2 d$ 與結合律重排 $4n d^2$）；log–log 座標下斜率即複雜度次方",
        figsize=(8.8, 4.75),
    )

    ax.plot(n, flops_std, color=PALETTE["red"], lw=2.5, label="標準注意力  4$n^2 d$  （斜率 = 2）")
    ax.plot(n, flops_sparse, color=PALETTE["blue"], lw=2.0, ls="--", label="稀疏參考  4$n\\sqrt{n}\\,d$  （斜率 = 1.5）")
    ax.plot(n, flops_lin, color=PALETTE["teal"], lw=2.5, label="線性注意力  4$n d^2$  （斜率 = 1）")

    # Mark exact crossover n = d = 4096
    cross_y = 4.0 * (d ** 3)
    ax.axvline(d, color=PALETTE["muted"], ls=":", lw=1.1, zorder=1)
    ax.scatter([d], [cross_y], color=PALETTE["ink"], s=52, zorder=5, edgecolor="white", lw=1.0)
    ax.annotate(
        "交叉點 n = d = 4,096\n右側線性開始省算力",
        xy=(d, cross_y),
        xytext=(d * 0.22, cross_y * 12),
        ha="center",
        fontsize=8.6,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], lw=0.8),
        arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.0),
    )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ticks = [512, 4096, 32768, 131072, 1048576]
    tick_labels = ["512", "4K", "32K", "128K", "1M"]
    ax.set_xticks(ticks)
    ax.set_xticklabels(tick_labels)
    ax.set_xlim(128, 1_048_576)
    ax.set_xlabel("序列長度 n（對數刻度）", fontsize=10, labelpad=6)
    ax.set_ylabel("主導運算量（FLOPs，對數刻度）", fontsize=10, labelpad=6)
    ax.legend(frameon=False, loc="upper left", fontsize=9.0)

    return save_figure(fig, OUT_DIR / "fig14-flops-crossover.png")


def fig16_kv_cache():
    # Anchored directly to ch16 cited figures:
    # Llama-3.1-405B (GQA, h_q=128, h_kv=8, d_head=128, L=126, FP16): ~516 KB/token
    # DeepSeek-V2/V3 MLA cited in ch16: ~70 KB/token
    # Same 405B backbone if MHA (h_kv=128, 16x GQA) and MQA (h_kv=1, 1/8 GQA)
    seq_len = np.geomspace(1024, 131072, 200)  # 1K to 128K tokens
    kb_per_tok = {
        "MHA（h_kv = 128，不共享）": 516.096 * 16,   # 8,257.5 KB/tok
        "GQA（h_kv = 8，Llama-3.1-405B）": 516.096, # 516.1 KB/tok
        "MLA（DeepSeek 低秩潛在向量）": 70.0,       # ~70 KB/tok cited in ch16
        "MQA（h_kv = 1，全共享）": 516.096 / 8,    # 64.5 KB/tok
    }
    colors = {
        "MHA（h_kv = 128，不共享）": PALETTE["red"],
        "GQA（h_kv = 8，Llama-3.1-405B）": PALETTE["accent"],
        "MLA（DeepSeek 低秩潛在向量）": PALETTE["teal"],
        "MQA（h_kv = 1，全共享）": PALETTE["blue"],
    }
    styles = {
        "MHA（h_kv = 128，不共享）": "-",
        "GQA（h_kv = 8，Llama-3.1-405B）": "-",
        "MLA（DeepSeek 低秩潛在向量）": "-",
        "MQA（h_kv = 1，全共享）": "--",
    }

    fig, ax = new_figure(
        "KV Cache 記憶體成長：MHA / GQA / MQA / MLA 對照",
        "單一請求（batch=1, FP16）；基準為 Llama-3.1-405B (~516 KB/tok) 與 DeepSeek MLA (~70 KB/tok)",
        figsize=(9.0, 4.75),
    )

    for label, kb in kb_per_tok.items():
        gb = (seq_len * kb) / (1024.0 * 1024.0)  # KiB -> GiB
        ax.plot(seq_len, gb, color=colors[label], lw=2.3, ls=styles[label], label=f"{label}  ({kb:,.0f} KB/tok)")

    # Reference line: 80 GB HBM GPU
    ax.axhline(80, color=PALETTE["muted"], ls=":", lw=1.2, zorder=1)
    ax.text(105000, 72, "單張 80 GB GPU 記憶體參考線（未計權重）", ha="right", va="top", fontsize=8.2, color=PALETTE["muted"])

    # Direct endpoint annotations at 128K
    endpoints = [
        ("MHA（h_kv = 128，不共享）", "1,008 GB", (1.02, 0.0)),
        ("GQA（h_kv = 8，Llama-3.1-405B）", "63 GB", (1.02, 0.0)),
        ("MLA（DeepSeek 低秩潛在向量）", "8.5 GB", (1.02, 0.14)),
        ("MQA（h_kv = 1，全共享）", "7.9 GB", (1.02, -0.18)),
    ]
    for label, txt, (_, y_log_off) in endpoints:
        gb_end = (131072.0 * kb_per_tok[label]) / (1024.0 * 1024.0)
        ax.scatter([131072], [gb_end], color=colors[label], s=28, zorder=4)
        ax.text(
            131072 * 1.12,
            gb_end * (10 ** y_log_off),
            txt,
            va="center",
            ha="left",
            fontsize=8.6,
            fontweight=600,
            color=colors[label],
        )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks([1024, 4096, 16384, 32768, 65536, 131072])
    ax.set_xticklabels(["1K", "4K", "16K", "32K", "64K", "128K"])
    ax.set_xlim(1024, 240000)
    ax.set_ylim(0.04, 2500)
    ax.set_yticks([0.1, 1, 10, 100, 1000])
    ax.set_yticklabels(["0.1 GB", "1 GB", "10 GB", "100 GB", "1,000 GB"])
    ax.set_xlabel("序列長度 n（對數刻度）", fontsize=10, labelpad=6)
    ax.set_ylabel("KV Cache 總用量（GB，對數刻度）", fontsize=10, labelpad=6)
    ax.legend(frameon=False, loc="upper left", fontsize=8.4)

    return save_figure(fig, OUT_DIR / "fig16-kv-cache.png")


def main():
    font = apply_editorial_style()
    print(f"Using font: {font}")
    builders = [
        fig05_softmax_temp,
        fig07_attention_heatmap,
        fig09_positional_encoding,
        fig10_rope_decay,
        fig14_flops_crossover,
        fig16_kv_cache,
    ]
    for fn in builders:
        out = fn()
        print(f"Generated: {out.name}")


if __name__ == "__main__":
    main()
