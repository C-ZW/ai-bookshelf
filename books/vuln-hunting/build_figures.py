"""Generate publication-grade editorial figures for《邊界失守》."""

from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools" / "md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = Path(__file__).resolve().parent / "book-src" / "figures"


def build_fig15_aes_gcm_nonce():
    """Ch15: AES-GCM 96-bit random nonce birthday collision probability."""
    log2_q = np.linspace(16, 52, 500)
    q = np.power(2.0, log2_q)
    # Use log-space exponent for numerical stability: q*(q-1)/(2*2^96)
    # For q >= 2^16, q-1 ≈ q; compute exact float using log2 -> exp
    lam = np.power(2.0, 2.0 * log2_q - 97.0)
    prob = -np.expm1(-lam)  # 1 - exp(-lam), accurate for tiny lam

    fig, ax = new_figure(
        "AES-GCM 96-bit 隨機 Nonce 生日碰撞機率",
        "單一金鑰下加密次數 q 與碰撞機率 P = 1 − exp(−q(q−1)/(2·$2^{96}$))（對數座標）",
        figsize=(8.8, 4.7),
    )

    ax.loglog(q, prob, color=PALETTE["blue"], lw=2.5, label="96-bit 隨機 Nonce 碰撞機率", zorder=3)

    # NIST safety bound horizontal line
    nist_bound = 2.0 ** -32
    ax.axhline(nist_bound, color=PALETTE["accent"], ls="--", lw=1.2, alpha=0.9, zorder=2)
    ax.text(
        2.0 ** 16.6,
        nist_bound * 0.28,
        "NIST SP 800-38D 安全上界：$2^{-32}$",
        fontsize=8.5,
        color=PALETTE["accent"],
        va="top",
    )

    # Highlight q = 2^32 ceiling
    q_nist = 2.0 ** 32
    p_nist = -np.expm1(-(2.0 ** (2 * 32 - 97)))  # ≈ 2^-33
    ax.axvline(q_nist, color=PALETTE["teal"], ls=":", lw=1.2, alpha=0.9, zorder=2)
    ax.scatter([q_nist], [p_nist], color=PALETTE["teal"], s=56, zorder=5, edgecolor="white", lw=1.0)
    ax.annotate(
        "NIST 上限\n$q = 2^{32}$\n$P \\approx 2^{-33}$",
        xy=(q_nist, p_nist),
        xytext=(2.0 ** 22.0, 2.0 ** -21),
        fontsize=8.5,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["wash"], ec=PALETTE["teal"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.1, connectionstyle="arc3,rad=0.15"),
    )

    # Highlight q = 2^48 cliff (P = 1 - e^-0.5 ≈ 39.3%, near 50% collision cliff)
    q_cliff = 2.0 ** 48
    p_cliff = -np.expm1(-0.5)
    ax.scatter([q_cliff], [p_cliff], color=PALETTE["red"], s=60, zorder=5, edgecolor="white", lw=1.0)
    ax.annotate(
        "碰撞懸崖\n$q = 2^{48}$ → $39.3\\%$\n($q \\approx 1.18\\cdot 2^{48}$ 達 $50\\%$)",
        xy=(q_cliff, p_cliff),
        xytext=(2.0 ** 34.0, 2.0 ** -18),
        fontsize=8.5,
        color=PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=PALETTE["wash"], ec=PALETTE["red"], lw=0.9),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1, connectionstyle="arc3,rad=-0.16"),
    )

    # Safe zone shading
    ax.axvspan(2.0 ** 16, q_nist, color=PALETTE["teal"], alpha=0.06, zorder=0)
    ax.text(
        2.0 ** 17.0,
        2.0 ** -61,
        "建議使用區間（單金鑰）",
        fontsize=8.2,
        color=PALETTE["teal"],
        alpha=0.9,
    )

    ax.set_xlim(2.0 ** 16, 2.0 ** 52)
    ax.set_ylim(2.0 ** -66, 2.5)
    ax.set_xticks([2.0 ** e for e in (16, 24, 32, 40, 48)])
    ax.set_xticklabels([f"$2^{{{e}}}$" for e in (16, 24, 32, 40, 48)], fontsize=9.2)
    ax.set_yticks([2.0 ** e for e in (-64, -48, -32, -16, 0)])
    ax.set_yticklabels(["$2^{-64}$", "$2^{-48}$", "$2^{-32}$", "$2^{-16}$", "$1$"], fontsize=9.2)
    ax.set_xlabel("單一金鑰下加密次數 q（2 的次方）", fontsize=10, labelpad=8)
    ax.set_ylabel("至少一次 Nonce 碰撞機率 P", fontsize=10, labelpad=8)
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.6, alpha=0.6, zorder=0)
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.8)

    return save_figure(fig, OUT_DIR / "fig15-aes-gcm-nonce.png")


def build_fig29_afl_bitmap_collision():
    """Ch29: AFL++ edge-coverage bitmap expected hash collision loss rate."""
    edges = np.geomspace(100, 32000, 400)

    def loss_pct(e, m):
        # Expected lost edges / E = 1 - (M/E) * (1 - (1 - 1/M)^E)
        # Use expm1 for accuracy when E/M is small
        occ = -m * np.expm1(e * np.log1p(-1.0 / m))
        return 100.0 * (e - occ) / e

    fig, ax = new_figure(
        "AFL++ 邊緣覆蓋率位圖雜湊碰撞損失率",
        "獨立均勻雜湊假設下，期望因共槽遺失之邊緣比例（1 − E[occupied]/E）",
        figsize=(8.8, 4.7),
    )

    configs = [
        (65536, "64 KiB（65,536 槽位，預設）", PALETTE["red"], "-", 2.5),
        (262144, "256 KiB（262,144 槽位）", PALETTE["accent"], "--", 2.1),
        (1048576, "1 MiB（1,048,576 槽位）", PALETTE["teal"], "-.", 2.1),
    ]

    for m, label, color, ls, lw in configs:
        y = loss_pct(edges, m)
        ax.plot(edges, y, color=color, ls=ls, lw=lw, label=label, zorder=3)

    # Annotate exact ch29 table points on the 64 KiB curve
    key_points = [
        (4000, "E = 4,000\n2.99%（~120 條）", (1450, 6.2), "arc3,rad=0.12"),
        (16000, "E = 16,000\n11.27%（~1,803 條）", (5800, 14.5), "arc3,rad=0.12"),
        (32000, "E = 32,000\n20.88%（~6,682 條）", (8500, 21.0), "arc3,rad=-0.08"),
    ]
    for e_val, txt, xy_txt, rad in key_points:
        y_val = float(loss_pct(np.array([e_val]), 65536.0)[0])
        ax.scatter([e_val], [y_val], color=PALETTE["red"], s=48, zorder=5, edgecolor="white", lw=0.9)
        ax.annotate(
            txt,
            xy=(e_val, y_val),
            xytext=xy_txt,
            fontsize=8.2,
            color=PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.3", fc=PALETTE["wash"], ec=PALETTE["grid"], lw=0.9),
            arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0, connectionstyle=rad),
        )

    ax.axhline(3.0, color=PALETTE["muted"], ls=":", lw=1.0, zorder=1)
    ax.text(112, 3.35, "實務警戒線 ~3%（建議切換 afl-clang-lto 或擴大 AFL_MAP_SIZE）", fontsize=8.0, color=PALETTE["muted"])

    ax.set_xscale("log")
    ax.set_xlim(100, 36000)
    ax.set_ylim(0, 25.5)
    ax.set_xticks([100, 500, 1000, 2000, 4000, 8000, 16000, 32000])
    ax.get_xaxis().set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{int(v):,}"))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax.set_xlabel("目標程式觸發之控制流邊緣數 E（對數尺度）", fontsize=10, labelpad=8)
    ax.set_ylabel("期望碰撞損失率（%）", fontsize=10, labelpad=8)
    ax.grid(axis="x", color=PALETTE["grid"], lw=0.6, alpha=0.6, zorder=0)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.7)

    return save_figure(fig, OUT_DIR / "fig29-afl-bitmap-collision.png")


def build_fig30_fuzzing_vs_hybrid():
    """Ch30: Log-scale expected attempts for magic-value / checksum branches."""
    widths = ["1 位元組\n(8-bit)", "2 位元組\n(16-bit)", "4 位元組\n(32-bit)", "8 位元組\n(64-bit)"]
    x = np.arange(len(widths))
    w = 0.25

    # Exact state space / expected blind search order (2^(8b))
    pure_random = np.array([2.0 ** 8, 2.0 ** 16, 2.0 ** 32, 2.0 ** 64])
    # Representative order of magnitude for CMPLOG/Redqueen (direct comparison only)
    cmplog = np.array([40.0, 120.0, 300.0, 800.0])
    # Representative order of magnitude for hybrid concolic (AFL++ + SymCC/Z3)
    hybrid = np.array([20.0, 30.0, 50.0, 80.0])

    fig, ax = new_figure(
        "不同寬度條件分支之預期嘗試次數比較（對數尺度）",
        "純隨機變異（$2^{8b}$）對照 CMPLOG 與混合式符號執行（示意量級；非線性校驗和會使 CMPLOG 失效）",
        figsize=(8.8, 4.9),
    )

    b1 = ax.bar(x - w, pure_random, width=w, color=PALETTE["red"], label="純隨機變異（$2^{8b}$ 搜尋空間）", zorder=3)
    b2 = ax.bar(x, cmplog, width=w, color=PALETTE["accent"], label="CMPLOG / Redqueen（僅限直接比對，~$10^1$–$10^3$）", zorder=3)
    b3 = ax.bar(x + w, hybrid, width=w, color=PALETTE["teal"], label="混合式 Concolic（SymCC + Z3，~$10^1$–$10^2$）", zorder=3)

    # Bar value labels
    pure_labels = ["$2^{8}$ (256)", "$2^{16}$\n($6.6\\times10^4$)", "$2^{32}$\n($4.3\\times10^9$)", "$2^{64}$\n($1.8\\times10^{19}$)"]
    for i, (rect, lbl) in enumerate(zip(b1, pure_labels)):
        mult = 1.5 if i == 0 else 2.2
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() * mult,
            lbl,
            ha="center",
            va="bottom",
            fontsize=7.5,
            color=PALETTE["red"],
            fontweight=600,
        )
    for rect in b2:
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() * 1.4,
            f"~{int(rect.get_height())}",
            ha="center",
            va="bottom",
            fontsize=7.2,
            color=PALETTE["accent"],
        )
    for rect in b3:
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() * 1.4,
            f"~{int(rect.get_height())}",
            ha="center",
            va="bottom",
            fontsize=7.2,
            color=PALETTE["teal"],
        )

    # Reference wall-clock lines assuming 5,000 exec/s
    refs = [
        (5.0e3, "5,000 exec/s → 1 秒"),
        (4.32e8, "5,000 exec/s → 1 天"),
        (1.577e13, "5,000 exec/s → 100 年"),
    ]
    for val, text in refs:
        ax.axhline(val, color=PALETTE["muted"], ls="--", lw=0.85, alpha=0.75, zorder=1)
        ax.text(3.48, val * 1.65, text, ha="right", va="bottom", fontsize=7.6, color=PALETTE["muted"])

    ax.set_yscale("log")
    ax.set_ylim(1, 1e23)
    ax.set_xlim(-0.52, 3.56)
    ax.set_xticks(x)
    ax.set_xticklabels(widths, fontsize=9.4)
    ax.set_yticks([10.0 ** e for e in (0, 3, 6, 9, 12, 15, 18, 21)])
    ax.set_yticklabels([f"$10^{{{e}}}$" for e in (0, 3, 6, 9, 12, 15, 18, 21)], fontsize=9.0)
    ax.set_xlabel("條件分支比對寬度 b（魔數 / 校驗和欄位）", fontsize=10, labelpad=8)
    ax.set_ylabel("預期嘗試次數（對數尺度）", fontsize=10, labelpad=8)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.3)

    return save_figure(fig, OUT_DIR / "fig30-fuzzing-vs-hybrid.png")


def main():
    font = apply_editorial_style()
    print(f"font={font}")
    for fn in (
        build_fig15_aes_gcm_nonce,
        build_fig29_afl_bitmap_collision,
        build_fig30_fuzzing_vs_hybrid,
    ):
        out = fn()
        print(f"saved={out}")


if __name__ == "__main__":
    main()
