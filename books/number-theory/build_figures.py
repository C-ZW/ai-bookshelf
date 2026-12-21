"""Generate publication-grade editorial figures for《乘法的原子》(primes).

Outputs PNGs to book-src/figures/ using tools/md-reader/plot_style.py.
"""

import math
import sys
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

BOOK_ROOT = Path(__file__).resolve().parent
OUT_DIR = BOOK_ROOT / "book-src" / "figures"
sys.path.insert(0, str(BOOK_ROOT.parents[1] / "tools" / "md-reader"))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure


def sieve_primes(limit):
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    spf = [0] * (limit + 1)
    for p in range(2, limit + 1):
        if is_prime[p]:
            spf[p] = p
            for m in range(p * p, limit + 1, p):
                if is_prime[m]:
                    is_prime[m] = False
                    spf[m] = p
    primes = [i for i, ok in enumerate(is_prime) if ok]
    return primes, is_prime, spf


def offset_li(x):
    """Offset logarithmic integral Li(x) = ∫₂ˣ dt / ln t via u = ln t."""
    if x <= 2.0:
        return 0.0
    a, b = math.log(2.0), math.log(x)
    n = max(400, int((b - a) * 200))
    if n % 2 == 1:
        n += 1
    u = np.linspace(a, b, n + 1)
    y = np.exp(u) / u
    h = (b - a) / n
    return float((y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-2:2].sum()) * h / 3.0)


def build_fig04_sieve():
    """2..100 Sieve of Eratosthenes color-coded by smallest prime factor."""
    _, is_prime, spf = sieve_primes(100)
    color_map = {
        2: "#e8d5c4",  # muted warm tan
        3: "#d4e0ec",  # muted blue tint
        5: "#d6e6e1",  # muted teal tint
        7: "#e5dceb",  # muted purple tint
    }
    border_map = {
        2: "#c49c79",
        3: "#7d9fc2",
        5: "#7aaea3",
        7: "#a388b5",
    }

    fig, ax = plt.subplots(figsize=(8.6, 6.2), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    ax.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "埃拉托斯特尼篩法：1–100 的合數如何依最小質因數被劃除",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    ax.set_title(
        "僅需篩掉 p ≤ √100 = 10 的質數（2, 3, 5, 7）倍數，剩下深色格即全部 25 個質數",
        loc="left",
        fontsize=9.8,
        color=PALETTE["muted"],
        pad=10,
    )

    pad = 0.06
    for n in range(1, 101):
        row = 9 - (n - 1) // 10
        col = (n - 1) % 10
        if n == 1:
            fc, ec, tc, fw = PALETTE["wash"], PALETTE["grid"], PALETTE["muted"], "normal"
        elif is_prime[n]:
            fc, ec, tc, fw = PALETTE["accent"], PALETTE["accent"], "#ffffff", "bold"
        else:
            f = spf[n]
            fc = color_map.get(f, PALETTE["wash"])
            ec = border_map.get(f, PALETTE["grid"])
            tc = PALETTE["ink"]
            fw = "normal"

        rect = mpatches.FancyBboxPatch(
            (col + pad, row + pad),
            1 - 2 * pad,
            1 - 2 * pad,
            boxstyle="round,pad=0.02,rounding_size=0.10",
            facecolor=fc,
            edgecolor=ec,
            linewidth=0.9,
        )
        ax.add_patch(rect)
        label = "1*" if n == 1 else str(n)
        ax.text(
            col + 0.5,
            row + 0.5,
            label,
            ha="center",
            va="center",
            fontsize=10,
            fontweight=fw,
            color=tc,
        )

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect("equal")
    ax.axis("off")

    legend_items = [
        mpatches.Patch(facecolor=PALETTE["accent"], edgecolor=PALETTE["accent"], label="質數（25 個）"),
        mpatches.Patch(facecolor=color_map[2], edgecolor=border_map[2], label="最小質因數 2"),
        mpatches.Patch(facecolor=color_map[3], edgecolor=border_map[3], label="最小質因數 3"),
        mpatches.Patch(facecolor=color_map[5], edgecolor=border_map[5], label="最小質因數 5"),
        mpatches.Patch(facecolor=color_map[7], edgecolor=border_map[7], label="最小質因數 7"),
        mpatches.Patch(facecolor=PALETTE["wash"], edgecolor=PALETTE["grid"], label="1* 非質非合"),
    ]
    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.02),
        ncol=3,
        frameon=False,
        fontsize=9.2,
        handlelength=1.4,
    )

    save_figure(fig, OUT_DIR / "fig04-sieve.png", tight_rect=(0.02, 0.06, 0.98, 0.92))


def build_fig06_pi_x():
    """π(x) step function for x <= 100."""
    primes, is_prime, _ = sieve_primes(100)
    xs = np.arange(0, 101)
    ys = np.cumsum([1 if is_prime[i] else 0 for i in xs])

    fig, ax = new_figure(
        "質數計數函數 π(x)（x ≤ 100）",
        "每遇到一個質數就往上跳 1；遠看平滑，近看全是離散階梯",
        figsize=(8.6, 4.7),
    )
    ax.step(xs, ys, where="post", color=PALETTE["blue"], lw=2.3, zorder=3, label="π(x) 階梯函數")
    ax.fill_between(xs, ys, step="post", color=PALETTE["blue"], alpha=0.08, zorder=2)

    milestones = [(10, 4, (0, 12)), (25, 9, (0, 12)), (50, 15, (0, 12)), (100, 25, (-16, 12))]
    for mx, my, offset in milestones:
        ax.scatter([mx], [my], color=PALETTE["accent"], s=42, zorder=5, edgecolor="#ffffff", linewidth=1.0)
        ax.annotate(
            f"π({mx}) = {my}",
            xy=(mx, my),
            xytext=offset,
            textcoords="offset points",
            ha="center",
            fontsize=9.2,
            fontweight=600,
            color=PALETTE["accent"],
            bbox=dict(boxstyle="round,pad=0.22", facecolor="#ffffff", edgecolor=PALETTE["grid"], lw=0.7),
        )

    ax.set_xlim(0, 103)
    ax.set_ylim(0, 29.5)
    ax.set_xlabel("x", fontsize=10.5, labelpad=6)
    ax.set_ylabel("π(x)（≤ x 的質數個數）", fontsize=10.2, labelpad=6)
    ax.set_xticks(range(0, 101, 10))
    ax.set_yticks(range(0, 26, 5))
    ax.legend(loc="upper left", frameon=False, fontsize=9.5)

    save_figure(fig, OUT_DIR / "fig06-pi-x.png")


def build_fig07_pnt():
    """π(x) vs x/ln x vs Li(x) three-curve comparison + error panel."""
    _, is_prime, _ = sieve_primes(10000)
    pi_arr = np.cumsum([1 if is_prime[i] else 0 for i in range(10001)])

    xs = np.linspace(10, 10000, 250)
    xi = np.round(xs).astype(int)
    pi_vals = pi_arr[xi].astype(float)
    xlnx_vals = xi / np.log(xi)
    li_vals = np.array([offset_li(float(v)) for v in xi])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 4.6), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "質數定理三曲線比較：π(x)、x/ln x 與 Li(x)",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )

    for ax in (ax1, ax2):
        ax.set_facecolor(PALETTE["bg"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(PALETTE["grid"])
        ax.spines["bottom"].set_color(PALETTE["muted"])
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)

    # Left panel: curves up to 10,000
    ax1.plot(xi, li_vals, color=PALETTE["teal"], lw=2.0, ls="--", label=r"Li(x) = $\int_2^x dt/\ln t$", zorder=4)
    ax1.plot(xi, pi_vals, color=PALETTE["ink"], lw=2.0, label="π(x) 真值", zorder=3)
    ax1.plot(xi, xlnx_vals, color=PALETTE["accent"], lw=2.0, label="x / ln x（系統性低估）", zorder=2)
    ax1.set_title("x ≤ 10,000：Li(x) 幾乎貼合真值", loc="left", fontsize=10, color=PALETTE["muted"], pad=8)
    ax1.set_xlabel("x", fontsize=10)
    ax1.set_ylabel("質數個數 / 逼近值", fontsize=10)
    ax1.set_xlim(0, 10200)
    ax1.set_ylim(0, 1340)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.8)

    # Highlight final gap at x=10,000
    ax1.annotate(
        "x/ln x 低估 143",
        xy=(10000, 1085.7),
        xytext=(5700, 620),
        fontsize=8.6,
        color=PALETTE["accent"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.0),
    )

    # Right panel: approximation error (approx - π(x))
    err_xlnx = xlnx_vals - pi_vals
    err_li = li_vals - pi_vals
    ax2.axhline(0, color=PALETTE["muted"], lw=1.0, zorder=1)
    ax2.plot(xi, err_li, color=PALETTE["teal"], lw=2.0, ls="--", label="Li(x) − π(x)（略微高估）", zorder=4)
    ax2.plot(xi, err_xlnx, color=PALETTE["accent"], lw=2.0, label="x/ln x − π(x)（明顯低估）", zorder=3)
    ax2.set_title("絕對誤差（逼近值 − π(x)）", loc="left", fontsize=10, color=PALETTE["muted"], pad=8)
    ax2.set_xlabel("x", fontsize=10)
    ax2.set_ylabel("誤差", fontsize=10)
    ax2.set_xlim(0, 10200)
    ax2.set_ylim(-170, 38)
    ax2.legend(loc="lower left", frameon=False, fontsize=8.8)

    # Final point labels
    ax2.scatter([10000], [err_li[-1]], color=PALETTE["teal"], s=28, zorder=5)
    ax2.text(9850, err_li[-1] + 9, f"+{err_li[-1]:.0f}", ha="right", fontsize=8.6, color=PALETTE["teal"], fontweight=600)
    ax2.scatter([10000], [err_xlnx[-1]], color=PALETTE["accent"], s=28, zorder=5)
    ax2.text(9850, err_xlnx[-1] - 16, f"{err_xlnx[-1]:.0f}", ha="right", fontsize=8.6, color=PALETTE["accent"], fontweight=600)

    save_figure(fig, OUT_DIR / "fig07-pnt.png", tight_rect=(0.01, 0.01, 0.99, 0.91))


def build_fig08_mod12_clock():
    """mod 12 congruence clock ring highlighting coprime units {1, 5, 7, 11}."""
    units = {1, 5, 7, 11}
    fig, ax = plt.subplots(figsize=(6.8, 6.4), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    ax.set_facecolor(PALETTE["bg"])
    fig.suptitle(
        "mod 12 同餘時鐘與可逆元",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    ax.set_title(
        "僅與 12 互質的 {1, 5, 7, 11} 存在乘法逆元，其餘 8 格無法做除法（φ(12) = 4）",
        loc="left",
        fontsize=9.4,
        color=PALETTE["muted"],
        pad=10,
    )

    R = 1.0
    ring = plt.Circle((0, 0), R, fill=False, edgecolor=PALETTE["grid"], lw=2.2, zorder=1)
    ax.add_patch(ring)

    # Subtle polygon connecting the 4 invertible elements
    u_angles = [math.pi / 2 - 2 * math.pi * k / 12 for k in sorted(units)]
    poly_x = [R * math.cos(a) for a in u_angles]
    poly_y = [R * math.sin(a) for a in u_angles]
    ax.fill(poly_x, poly_y, color=PALETTE["teal"], alpha=0.08, zorder=1)
    ax.plot(poly_x + [poly_x[0]], poly_y + [poly_y[0]], color=PALETTE["teal"], lw=1.2, ls=":", alpha=0.75, zorder=2)

    for k in range(12):
        angle = math.pi / 2 - 2 * math.pi * k / 12
        x, y = R * math.cos(angle), R * math.sin(angle)
        is_unit = k in units
        if is_unit:
            fc, ec, tc, rad = PALETTE["teal"], PALETTE["teal"], "#ffffff", 0.145
            fw = "bold"
        else:
            fc, ec, tc, rad = PALETTE["wash"], PALETTE["muted"], PALETTE["muted"], 0.12
            fw = "normal"

        c = plt.Circle((x, y), rad, facecolor=fc, edgecolor=ec, lw=1.3, zorder=4)
        ax.add_patch(c)
        ax.text(x, y, str(k), ha="center", va="center", fontsize=12.5, fontweight=fw, color=tc, zorder=5)

        # Outer annotation for units: self-inverse property
        if is_unit:
            ox, oy = (R + 0.25) * math.cos(angle), (R + 0.25) * math.sin(angle)
            ax.text(
                ox,
                oy,
                f"{k}² ≡ 1",
                ha="center",
                va="center",
                fontsize=8.8,
                fontweight=600,
                color=PALETTE["teal"],
            )

    ax.text(0, 0.08, "Z / 12Z", ha="center", va="center", fontsize=15, fontweight="bold", color=PALETTE["ink"])
    ax.text(0, -0.10, "可逆元 4 個\ngcd(a, 12) = 1", ha="center", va="center", fontsize=9.6, color=PALETTE["muted"], linespacing=1.45)

    legend_items = [
        mpatches.Patch(facecolor=PALETTE["teal"], edgecolor=PALETTE["teal"], label="可逆元（與 12 互質）"),
        mpatches.Patch(facecolor=PALETTE["wash"], edgecolor=PALETTE["muted"], label="非可逆元（gcd > 1）"),
    ]
    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.02),
        ncol=2,
        frameon=False,
        fontsize=9.4,
    )

    ax.set_xlim(-1.42, 1.42)
    ax.set_ylim(-1.35, 1.38)
    ax.set_aspect("equal")
    ax.axis("off")

    save_figure(fig, OUT_DIR / "fig08-mod12-clock.png", tight_rect=(0.01, 0.04, 0.99, 0.91))


def build_fig12_prime_gaps():
    """Prime gaps scatter plot for primes <= 10,000 + ln(x) trend curve."""
    primes, _, _ = sieve_primes(10000)
    p_starts = np.array(primes[:-1])
    gaps = np.diff(primes)

    fig, ax = new_figure(
        r"前 10,000 以內的質數間隙 $g_n = p_{n+1} - p_n$",
        "個別間隙劇烈跳動（小到 2、大到 36），但平均趨勢緊貼 ln x",
        figsize=(8.8, 4.7),
    )

    twin_mask = gaps == 2
    ax.scatter(
        p_starts[~twin_mask],
        gaps[~twin_mask],
        s=11,
        color=PALETTE["blue"],
        alpha=0.45,
        linewidths=0,
        zorder=2,
        label=r"一般間隙（$g_n \geq 4$）",
    )
    ax.scatter(
        p_starts[twin_mask],
        gaps[twin_mask],
        s=13,
        color=PALETTE["accent"],
        alpha=0.80,
        linewidths=0,
        zorder=3,
        label=r"孿生質數（$g_n = 2$）",
    )

    xs = np.linspace(10, 10000, 300)
    ax.plot(xs, np.log(xs), color=PALETTE["red"], lw=2.2, zorder=4, label="平均間隙趨勢 ln x")

    # Annotate max gap <= 10,000
    max_idx = int(np.argmax(gaps))
    mx, mg = int(p_starts[max_idx]), int(gaps[max_idx])
    ax.scatter([mx], [mg], color=PALETTE["ink"], s=36, zorder=5)
    ax.annotate(
        f"最大間隙 {mg}\n({mx} → {mx + mg})",
        xy=(mx, mg),
        xytext=(-78, -4),
        textcoords="offset points",
        ha="right",
        va="center",
        fontsize=8.8,
        fontweight=600,
        color=PALETTE["ink"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["ink"], lw=0.9),
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#ffffff", edgecolor=PALETTE["grid"], lw=0.7),
    )

    ax.set_xlim(0, 10200)
    ax.set_ylim(0, 40)
    ax.set_xlabel(r"質數 $p_n$", fontsize=10.5, labelpad=6)
    ax.set_ylabel(r"間隙 $g_n = p_{n+1} - p_n$", fontsize=10.2, labelpad=6)
    ax.legend(loc="upper left", frameon=False, fontsize=9.2, ncol=3)

    save_figure(fig, OUT_DIR / "fig12-prime-gaps.png")


def build_fig18_ulam_spiral():
    """Ulam spiral prime density plot on a 101x101 grid."""
    N = 101
    grid = np.zeros((N, N), dtype=int)
    r = c = N // 2
    grid[r, c] = 1
    num = 2
    step = 1
    # Standard counter-clockwise outward spiral: Right, Up, Left, Down
    while num <= N * N:
        for dr, dc in ((0, 1), (-1, 0), (0, -1), (1, 0)):
            if dr == 0 and dc in (-1, 1):
                pass
            for _ in range(step):
                r += dr
                c += dc
                if 0 <= r < N and 0 <= c < N:
                    grid[r, c] = num
                num += 1
            if (dr, dc) in ((-1, 0), (1, 0)):
                step += 1

    _, is_prime, _ = sieve_primes(N * N)
    prime_mask = np.vectorize(lambda v: is_prime[v])(grid)

    pr, pc = np.where(prime_mask)
    fig, ax = plt.subplots(figsize=(6.8, 6.8), dpi=220)
    fig.patch.set_facecolor(PALETTE["bg"])
    ax.set_facecolor(PALETTE["wash"])

    fig.suptitle(
        "烏拉姆螺旋（101 × 101，共 10,201 個整數）",
        x=0.04,
        y=0.96,
        ha="left",
        fontsize=13.5,
        fontweight=600,
        color=PALETTE["ink"],
    )
    ax.set_title(
        "質數在平面螺旋中浮現密集斜線——每條對角線對應一條二次多項式",
        loc="left",
        fontsize=9.6,
        color=PALETTE["muted"],
        pad=10,
    )

    ax.scatter(pc, pr, s=6.5, marker="s", color=PALETTE["ink"], linewidths=0, zorder=3)
    # Mark center 1
    ax.scatter([N // 2], [N // 2], s=22, marker="s", color=PALETTE["accent"], zorder=4, label="起點 1（中心）")

    ax.set_xlim(-1, N)
    ax.set_ylim(N, -1)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_color(PALETTE["grid"])
        spine.set_linewidth(1.0)
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.015),
        frameon=False,
        fontsize=9.2,
    )

    save_figure(fig, OUT_DIR / "fig18-ulam-spiral.png", tight_rect=(0.02, 0.04, 0.98, 0.92))


def main():
    font = apply_editorial_style()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Using font: {font}")
    build_fig04_sieve()
    build_fig06_pi_x()
    build_fig07_pnt()
    build_fig08_mod12_clock()
    build_fig12_prime_gaps()
    build_fig18_ulam_spiral()
    print(f"Generated 6 figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
