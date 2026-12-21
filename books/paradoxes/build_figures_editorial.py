#!/usr/bin/env python3
"""Build 5 publication-grade editorial PNG figures for pdox《沒說出口的那句》.

Uses the shared editorial Matplotlib style in tools/md-reader/plot_style.py
with strict glyph checking enabled.
"""

import math
import sys
from itertools import product
from pathlib import Path

import numpy as np

BOOK_ROOT = Path(__file__).resolve().parent
REPO_ROOT = BOOK_ROOT.parents[1]
OUT_DIR = BOOK_ROOT / "book-src" / "figures" / "out"

sys.path.insert(0, str(REPO_ROOT / "tools" / "md-reader"))
from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

import matplotlib.pyplot as plt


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


# ---------------------------------------------------------------------------
# 1. ch07 — Simpson's paradox (Berkeley 6 largest departments vs pooled)
# ---------------------------------------------------------------------------
def build_ch07_simpson():
    # Exact UCBAdmissions counts from ch07-simpson.md
    labels = ["A 系", "B 系", "C 系", "D 系", "E 系", "F 系", "六系合併"]
    men_rate = [512 / 825 * 100, 353 / 560 * 100, 120 / 325 * 100,
                138 / 417 * 100, 53 / 191 * 100, 22 / 373 * 100,
                1198 / 2691 * 100]
    women_rate = [89 / 108 * 100, 17 / 25 * 100, 202 / 593 * 100,
                  131 / 375 * 100, 94 / 393 * 100, 24 / 341 * 100,
                  557 / 1835 * 100]

    fig, ax = new_figure(
        "辛普森反轉：柏克萊六大系所錄取率 vs 合併總計",
        "六個系中有四個系女性錄取率高於男性，合併後卻反轉為男性高出 14.1 個百分點",
        figsize=(8.8, 4.9),
        y_grid=True,
    )

    x = np.arange(len(labels))
    w = 0.34

    # Subtle wash background behind the pooled bar group
    ax.axvspan(5.52, 6.55, color=PALETTE["wash"], zorder=0)
    ax.axvline(5.52, color=PALETTE["muted"], lw=1.0, ls="--", zorder=1)

    b_m = ax.bar(x - w / 2, men_rate, width=w, color=PALETTE["blue"], label="男性錄取率", zorder=3)
    b_f = ax.bar(x + w / 2, women_rate, width=w, color=PALETTE["accent"], label="女性錄取率", zorder=3)

    for bar, val in zip(b_m, men_rate):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 1.3, f"{val:.1f}%",
                ha="center", va="bottom", fontsize=7.6, color=PALETTE["blue"], fontweight=600)
    for bar, val in zip(b_f, women_rate):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 1.3, f"{val:.1f}%",
                ha="center", va="bottom", fontsize=7.6, color=PALETTE["accent"], fontweight=600)

    # Mark winner above each department pair
    for i in range(6):
        winner = "女高" if women_rate[i] > men_rate[i] else "男高"
        wcol = PALETTE["accent"] if women_rate[i] > men_rate[i] else PALETTE["blue"]
        top_y = max(men_rate[i], women_rate[i]) + 6.5
        ax.text(i, top_y, winner, ha="center", va="bottom", fontsize=7.2, color=wcol)

    ax.text(6, max(men_rate[6], women_rate[6]) + 6.5, "反轉：男高",
            ha="center", va="bottom", fontsize=7.6, color=PALETTE["red"], fontweight=600)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.5, color=PALETTE["ink"])
    ax.set_ylabel("錄取率（%）", fontsize=9.5)
    ax.set_ylim(0, 98)
    ax.set_xlim(-0.55, 6.55)
    ax.legend(loc="upper right", bbox_to_anchor=(0.82, 0.99), frameon=False, fontsize=9)

    save_figure(fig, OUT_DIR / "ch07-simpson-reversal.png", tight_rect=(0.01, 0.01, 0.99, 0.90))


# ---------------------------------------------------------------------------
# 2. ch09 — Birthday paradox collision probability curve
# ---------------------------------------------------------------------------
def build_ch09_birthday():
    def p_match(n, days=365):
        p_no = 1.0
        for i in range(n):
            p_no *= (days - i) / days
        return 1.0 - p_no

    ns = np.arange(1, 76)
    ps = np.array([p_match(int(n)) * 100 for n in ns])
    p23 = p_match(23) * 100
    p50 = p_match(50) * 100

    fig, ax = new_figure(
        "生日問題：至少一對同生日的機率曲線",
        "配對數隨人數平方成長 C(n,2) = n(n−1)/2，23 人即跨過 50%，50 人達 97.0%",
        figsize=(8.6, 4.7),
        y_grid=True,
    )

    ax.fill_between(ns, ps, color=PALETTE["blue"], alpha=0.08, zorder=1)
    ax.plot(ns, ps, color=PALETTE["blue"], lw=2.4, zorder=3)

    ax.axhline(50, color=PALETTE["muted"], lw=1.0, ls="--", zorder=1)
    ax.axhline(97.04, color=PALETTE["grid"], lw=0.9, ls=":", zorder=1)

    ax.scatter([23], [p23], s=58, color=PALETTE["red"], zorder=5)
    ax.vlines(23, 0, p23, color=PALETTE["red"], lw=1.0, ls=":", zorder=2)
    ax.annotate(
        f"n = 23 → {p23:.1f}%\n（剛好過半，253 組配對）",
        xy=(23, p23), xytext=(30, 34),
        arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.2),
        fontsize=9, color=PALETTE["red"], fontweight=600,
    )

    ax.scatter([50], [p50], s=58, color=PALETTE["teal"], zorder=5)
    ax.vlines(50, 0, p50, color=PALETTE["teal"], lw=1.0, ls=":", zorder=2)
    ax.annotate(
        f"n = 50 → {p50:.1f}%\n（1,225 組配對）",
        xy=(50, p50), xytext=(51.5, 76),
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.2),
        fontsize=9, color=PALETTE["teal"], fontweight=600,
    )

    ax.set_xlabel("房間裡的人數 n", fontsize=9.5)
    ax.set_ylabel("至少一對同生日的機率（%）", fontsize=9.5)
    ax.set_xlim(0, 75)
    ax.set_ylim(0, 106)

    save_figure(fig, OUT_DIR / "ch09-birthday-curve.png", tight_rect=(0.01, 0.01, 0.99, 0.90))


# ---------------------------------------------------------------------------
# 3. ch11 — Miller–Sanjurjo (2018) finite-sequence selection bias
# ---------------------------------------------------------------------------
def build_ch11_hot_hand():
    # Fast exact enumeration for n=4..18 using integer bitmasks
    def exact_expectation(n):
        total = 0.0
        count = 0
        # For small n, iterate over 2^n sequences using numpy vectorization
        num = 1 << n
        chunk = 1 << 16
        for start in range(0, num, chunk):
            end = min(start + chunk, num)
            idx = np.arange(start, end, dtype=np.uint32)
            # Build matrix of bits (m, n)
            bits = ((idx[:, None] >> np.arange(n, dtype=np.uint32)) & 1)
            hh = (bits[:, :-2] == 1) & (bits[:, 1:-1] == 1)
            opp = hh.sum(axis=1)
            hits = (hh & (bits[:, 2:] == 1)).sum(axis=1)
            valid = opp > 0
            if np.any(valid):
                total += np.sum(hits[valid] / opp[valid])
                count += int(np.sum(valid))
        return total / count

    def mc_expectation(n, trials=200_000, seed=0):
        rng = np.random.default_rng(seed + n)
        total = 0.0
        count = 0
        batch = 50_000
        remaining = trials
        while remaining > 0:
            m = min(batch, remaining)
            bits = rng.integers(0, 2, size=(m, n), dtype=np.int8)
            hh = (bits[:, :-2] == 1) & (bits[:, 1:-1] == 1)
            opp = hh.sum(axis=1)
            hits = (hh & (bits[:, 2:] == 1)).sum(axis=1)
            valid = opp > 0
            if np.any(valid):
                total += float(np.sum(hits[valid] / opp[valid]))
                count += int(np.sum(valid))
            remaining -= m
        return total / count

    exact_ns = [4, 6, 8, 10, 12, 14, 16, 18]
    exact_vals = [exact_expectation(n) * 100 for n in exact_ns]

    mc_ns = [20, 30, 50, 80, 120]
    mc_vals = [mc_expectation(n) * 100 for n in mc_ns]

    fig, ax = new_figure(
        "Miller–Sanjurjo 選擇偏誤：公正硬幣連丟 HH 後再出現 H 的條件比例",
        "即使每一次丟擲都真正獨立（真值 50%），有限序列的條件平均仍系統性低於 50%",
        figsize=(8.6, 4.7),
        y_grid=True,
    )

    ax.axhline(50.0, color=PALETTE["ink"], lw=1.2, ls="--", zorder=2)
    ax.text(121, 50.45, "真值 = 50.0%（真正獨立）", ha="right", va="bottom",
            fontsize=8.6, color=PALETTE["ink"], fontweight=600)

    ax.axhspan(34, 50, color=PALETTE["red"], alpha=0.04, zorder=0)

    ax.plot(exact_ns, exact_vals, "o-", color=PALETTE["red"], lw=2.2, ms=6,
            label="窮舉精確值（$2^n$ 種序列）", zorder=4)
    ax.plot(mc_ns, mc_vals, "s--", color=PALETTE["blue"], lw=2.0, ms=5.5,
            label="蒙地卡羅估計（各 20 萬次模擬）", zorder=4)

    # Key annotations matching chapter text
    ax.annotate(f"n = 4 → {exact_vals[0]:.1f}%",
                xy=(exact_ns[0], exact_vals[0]), xytext=(10, 44.3),
                arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1),
                fontsize=8.5, color=PALETTE["red"], fontweight=600)
    ax.annotate(f"n = 8 → {exact_vals[2]:.1f}%\n（先降後升）",
                xy=(exact_ns[2], exact_vals[2]), xytext=(14, 35.6),
                arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1),
                fontsize=8.5, color=PALETTE["red"], fontweight=600)
    ax.annotate(f"n = 50 → {mc_vals[2]:.1f}%",
                xy=(mc_ns[2], mc_vals[2]), xytext=(52, 42.6),
                arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.1),
                fontsize=8.5, color=PALETTE["blue"], fontweight=600)
    ax.annotate(f"n = 120 → {mc_vals[4]:.1f}%",
                xy=(mc_ns[4], mc_vals[4]), xytext=(96, 45.2),
                arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.1),
                fontsize=8.5, color=PALETTE["blue"], fontweight=600)

    ax.set_xlabel("硬幣序列長度 n", fontsize=9.5)
    ax.set_ylabel("E[ HH 後命中率 | 至少出現一次 HH ]（%）", fontsize=9.5)
    ax.set_xlim(0, 125)
    ax.set_ylim(34, 52.5)
    ax.legend(loc="lower right", frameon=False, fontsize=8.8)

    save_figure(fig, OUT_DIR / "ch11-hot-hand-bias.png", tight_rect=(0.01, 0.01, 0.99, 0.90))


# ---------------------------------------------------------------------------
# 4. ch12 — St. Petersburg paradox: linear divergence vs log-utility limit
# ---------------------------------------------------------------------------
def build_ch12_stpetersburg():
    n_max = 22
    ns = np.arange(1, n_max + 1)
    money_partial = ns.astype(float)

    util_running = 0.0
    ce = []
    for n in ns:
        util_running += (2.0 ** -int(n)) * math.log(2.0 ** int(n))
        ce.append(math.exp(util_running))
    ce = np.array(ce)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.5), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "聖彼得堡悖論：期望報酬發散 vs 對數效用收斂",
        x=0.04, y=0.96, ha="left", fontsize=13.5, fontweight=600, color=PALETTE["ink"],
    )

    style_axes(ax1, y_grid=True)
    ax1.plot(ns, money_partial, "o-", color=PALETTE["red"], lw=2.1, ms=4.2, zorder=3)
    ax1.set_title("原始期望值部分和 $S_N = N$（永不封頂）", loc="left", fontsize=10,
                  color=PALETTE["muted"], pad=10)
    ax1.set_xlabel("納入的項數 N", fontsize=9.5)
    ax1.set_ylabel("達克特（期望報酬）", fontsize=9.5)
    ax1.set_xlim(0.5, n_max + 0.8)
    ax1.set_ylim(0, n_max + 2.5)
    ax1.annotate("每多一項就精確 +1\n→ ∞（發散）",
                 xy=(18, 18), xytext=(5, 18.5),
                 arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.1),
                 fontsize=8.6, color=PALETTE["red"], fontweight=600)

    style_axes(ax2, y_grid=True)
    ax2.axhline(4.0, color=PALETTE["muted"], lw=1.1, ls="--", zorder=2)
    ax2.plot(ns, ce, "o-", color=PALETTE["teal"], lw=2.1, ms=4.2, zorder=3)
    ax2.set_title("對數效用（w = 0）確定等值價格", loc="left", fontsize=10,
                  color=PALETTE["muted"], pad=10)
    ax2.set_xlabel("納入的項數 N", fontsize=9.5)
    ax2.set_ylabel("達克特（願付價格）", fontsize=9.5)
    ax2.set_xlim(0.5, n_max + 0.8)
    ax2.set_ylim(0, 5.0)
    ax2.text(n_max, 4.16, "極限 = 4.00 達克特", ha="right", va="bottom",
             fontsize=8.6, color=PALETTE["muted"], fontweight=600)
    ax2.annotate(f"N = 15 已達 {ce[14]:.3f}",
                 xy=(15, ce[14]), xytext=(7.5, 2.3),
                 arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.1),
                 fontsize=8.6, color=PALETTE["teal"], fontweight=600)

    save_figure(fig, OUT_DIR / "ch12-stpetersburg.png", tight_rect=(0.01, 0.01, 0.99, 0.90))


# ---------------------------------------------------------------------------
# 5. ch21 — Braess's paradox: quantitative equilibrium travel-time comparison
# ---------------------------------------------------------------------------
def build_ch21_braess():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.6), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "布雷斯悖論：加入零成本捷徑後，均衡通勤時間反而變慢 33%",
        x=0.04, y=0.96, ha="left", fontsize=13.5, fontweight=600, color=PALETTE["ink"],
    )

    # Panel 1: System Optimum vs User Equilibrium (before vs after)
    style_axes(ax1, y_grid=True)
    cats = ["加邊前\n（無捷徑）", "加邊後\n（含 B→C 捷徑）"]
    x = np.arange(len(cats))
    w = 0.30
    so_vals = [1.50, 1.50]
    ue_vals = [1.50, 2.00]

    b_so = ax1.bar(x - w / 2, so_vals, width=w, color=PALETTE["teal"], label="系統最優 SO", zorder=3)
    b_ue = ax1.bar(x + w / 2, ue_vals, width=w, color=PALETTE["red"], label="使用者均衡 UE", zorder=3)

    for bar, v in zip(b_so, so_vals):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.04, f"{v:.2f}",
                 ha="center", va="bottom", fontsize=9, color=PALETTE["teal"], fontweight=600)
    for bar, v in zip(b_ue, ue_vals):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.04, f"{v:.2f}",
                 ha="center", va="bottom", fontsize=9, color=PALETTE["red"], fontweight=600)

    # Bracket showing PoA = 4/3 penalty
    ax1.annotate(
        "+0.50（+33.3%）\nPoA = 4/3",
        xy=(1 + 0.01, 2.00), xytext=(0.56, 2.18),
        arrowprops=dict(arrowstyle="->", color=PALETTE["ink"], lw=1.1),
        fontsize=8.3, color=PALETTE["ink"], fontweight=600, ha="center",
    )

    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=9.5, color=PALETTE["ink"])
    ax1.set_ylabel("每人通勤時間（單位）", fontsize=9.5)
    ax1.set_title("系統最優不變，自私均衡惡化", loc="left", fontsize=10,
                  color=PALETTE["muted"], pad=10)
    ax1.set_ylim(0, 2.55)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.6)

    # Panel 2: Stacked route travel-time decomposition at equilibrium
    style_axes(ax2, y_grid=True)
    routes = ["加邊前\nS→B→E", "加邊前\nS→C→E", "加邊後\nS→B→C→E"]
    xr = np.arange(len(routes))
    wr = 0.48

    # Segments: congestion-sensitive edges vs fixed-cost edges
    seg_sb = np.array([0.50, 0.00, 1.00])
    seg_ce = np.array([0.00, 0.50, 1.00])
    seg_fix = np.array([1.00, 1.00, 0.00])

    ax2.bar(xr, seg_sb, width=wr, color=PALETTE["blue"], label="擁塞邊 S→B（cost = x）", zorder=3)
    ax2.bar(xr, seg_ce, width=wr, bottom=seg_sb, color=PALETTE["accent"], label="擁塞邊 C→E（cost = x）", zorder=3)
    ax2.bar(xr, seg_fix, width=wr, bottom=seg_sb + seg_ce, color=PALETTE["muted"], alpha=0.55,
            label="固定邊 B→E / S→C（cost = 1）", zorder=3)

    totals = seg_sb + seg_ce + seg_fix
    sub_labels = ["車流 50%", "車流 50%", "車流 100%\n（B→C 成本 0）"]
    for i, (tot, sl) in enumerate(zip(totals, sub_labels)):
        ax2.text(i, tot + 0.05, f"總計 {tot:.2f}\n{sl}",
                 ha="center", va="bottom", fontsize=7.8, color=PALETTE["ink"], fontweight=600)

    # Inside segment labels
    ax2.text(0, 0.25, "0.50", ha="center", va="center", fontsize=8, color="white", fontweight=600)
    ax2.text(0, 1.00, "1.00", ha="center", va="center", fontsize=8, color="white", fontweight=600)
    ax2.text(1, 0.25, "0.50", ha="center", va="center", fontsize=8, color="white", fontweight=600)
    ax2.text(1, 1.00, "1.00", ha="center", va="center", fontsize=8, color="white", fontweight=600)
    ax2.text(2, 0.50, "1.00", ha="center", va="center", fontsize=8, color="white", fontweight=600)
    ax2.text(2, 1.50, "1.00", ha="center", va="center", fontsize=8, color="white", fontweight=600)

    ax2.set_xticks(xr)
    ax2.set_xticklabels(routes, fontsize=9, color=PALETTE["ink"])
    ax2.set_ylabel("路徑旅行時間拆解（單位）", fontsize=9.5)
    ax2.set_title("捷徑吸光所有車流，兩條擁塞邊全部滿載", loc="left", fontsize=10,
                  color=PALETTE["muted"], pad=10)
    ax2.set_ylim(0, 2.75)
    ax2.legend(loc="upper left", frameon=False, fontsize=7.6)

    save_figure(fig, OUT_DIR / "ch21-braess-network.png", tight_rect=(0.01, 0.01, 0.99, 0.90))


def main():
    font = apply_editorial_style()
    print(f"font={font}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_ch07_simpson()
    print("saved ch07-simpson-reversal.png")
    build_ch09_birthday()
    print("saved ch09-birthday-curve.png")
    build_ch11_hot_hand()
    print("saved ch11-hot-hand-bias.png")
    build_ch12_stpetersburg()
    print("saved ch12-stpetersburg.png")
    build_ch21_braess()
    print("saved ch21-braess-network.png")


if __name__ == "__main__":
    main()
