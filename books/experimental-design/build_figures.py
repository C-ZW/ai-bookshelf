#!/usr/bin/env python3
"""Generate editorial statistical figures for books/experimental-design."""
import math
import sys
from pathlib import Path

import numpy as np

BOOK_DIR = Path(__file__).resolve().parent
TOOLS_DIR = BOOK_DIR.parent.parent / "tools/md-reader"
sys.path.insert(0, str(TOOLS_DIR))

from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

OUT_DIR = BOOK_DIR / "book-src/figures"


def build_fig02():
    fig, ax = new_figure(
        "為何常數是 16：顯著門檻與檢定力的幾何距離",
        "雙尾 α = 0.05、檢定力 80%（等變異常態近似）",
        figsize=(8.6, 4.5),
        y_grid=False,
    )
    x = np.linspace(-3.4, 6.2, 800)
    mu0, mu1, se = 0.0, 2.80, 1.0
    z_crit = 1.96
    y0 = np.exp(-0.5 * ((x - mu0) / se) ** 2) / (se * math.sqrt(2 * math.pi))
    y1 = np.exp(-0.5 * ((x - mu1) / se) ** 2) / (se * math.sqrt(2 * math.pi))

    ax.fill_between(x, 0, y0, where=(x >= z_crit), color=PALETTE["red"], alpha=0.30)
    ax.fill_between(x, 0, y1, where=(x <= z_crit), color=PALETTE["muted"], alpha=0.18)
    ax.fill_between(x, 0, y1, where=(x >= z_crit), color=PALETTE["teal"], alpha=0.22)

    ax.plot(x, y0, color=PALETTE["ink"], lw=2.2)
    ax.plot(x, y1, color=PALETTE["blue"], lw=2.2)

    ax.plot([mu0, mu0], [0, 0.415], color=PALETTE["ink"], ls=":", lw=1.1, alpha=0.55)
    ax.plot([mu1, mu1], [0, 0.415], color=PALETTE["blue"], ls=":", lw=1.1, alpha=0.55)
    ax.plot([z_crit, z_crit], [0, 0.435], color=PALETTE["red"], ls="--", lw=1.7)

    ax.text(mu0, 0.425, "虛無假設（無效，中心 = 0）", ha="center", va="bottom", fontsize=10.5, color=PALETTE["ink"], fontweight=600)
    ax.text(mu1 + 0.35, 0.425, "真實效應（中心 = δ）", ha="center", va="bottom", fontsize=10.5, color=PALETTE["blue"], fontweight=600)
    ax.text(z_crit - 0.12, 0.375, "顯著門檻\n1.96 SE", ha="right", va="center", fontsize=9.5, color=PALETTE["red"], fontweight=600)

    ax.annotate("α/2 = 2.5%\n誤報區", xy=(2.32, 0.022), xytext=(3.65, 0.095),
                arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.15),
                fontsize=9, color=PALETTE["red"], ha="left")
    ax.annotate("β = 20%\n漏報區", xy=(1.35, 0.088), xytext=(-0.15, 0.145),
                arrowprops=dict(arrowstyle="->", color=PALETTE["muted"], lw=1.15),
                fontsize=9, color=PALETTE["muted"], ha="right")
    ax.text(3.45, 0.225, "檢定力\n1 − β = 80%", ha="center", va="center", fontsize=10, color=PALETTE["teal"], fontweight=600)

    y_arr1, y_arr2 = -0.058, -0.118
    ax.annotate("", xy=(z_crit, y_arr1), xytext=(mu0, y_arr1), arrowprops=dict(arrowstyle="<->", color=PALETTE["ink"], lw=1.3))
    ax.text((mu0 + z_crit) / 2, y_arr1 - 0.012, "1.96 SE", ha="center", va="top", fontsize=9.5, color=PALETTE["ink"])

    ax.annotate("", xy=(mu1, y_arr1), xytext=(z_crit, y_arr1), arrowprops=dict(arrowstyle="<->", color=PALETTE["blue"], lw=1.3))
    ax.text((z_crit + mu1) / 2, y_arr1 - 0.012, "0.84 SE", ha="center", va="top", fontsize=9.5, color=PALETTE["blue"])

    ax.annotate("", xy=(mu1, y_arr2), xytext=(mu0, y_arr2), arrowprops=dict(arrowstyle="<->", color=PALETTE["accent"], lw=1.6))
    ax.text((mu0 + mu1) / 2, y_arr2 - 0.015, "δ = (1.96 + 0.84) SE_diff = 2.80 σ√(2/n)   →   n ≈ 16 σ² / δ²",
            ha="center", va="top", fontsize=10, color=PALETTE["accent"], fontweight=600)

    ax.set_xlim(-3.2, 6.1)
    ax.set_ylim(-0.175, 0.475)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_position(("data", 0))
    ax.set_yticks([])
    ax.set_xticks([0, 1.96, 2.80])
    ax.set_xticklabels(["0", "1.96", "δ"], fontsize=9.5, color=PALETTE["muted"])
    ax.tick_params(axis="x", length=4, color=PALETTE["muted"], pad=3)
    save_figure(fig, OUT_DIR / "fig02-power-16.png")


def build_fig07():
    fig, ax = new_figure(
        "反應曲面法（RSM）：最陡上升爬坡與山頂中心複合設計（CCD）",
        "對應 ch07 化工場景：沿梯度路徑前進 5 步，於 (190°C, 80 分鐘) 附近展開局部二次曲面",
        figsize=(8.6, 4.8),
        y_grid=False,
    )
    T = np.linspace(142, 212, 300)
    M = np.linspace(52, 94, 300)
    TT, MM = np.meshgrid(T, M)
    # Smooth yield surface peaking near (191°C, 81 min) at ~76.5% matching ch07 table values
    dt = (TT - 191.0) / 24.0
    dm = (MM - 81.0) / 14.0
    Z = 76.4 - 4.8 * dt**2 - 4.2 * dm**2 + 2.2 * dt * dm

    levels = [64, 68, 71, 73.5, 75.5]
    cf = ax.contourf(TT, MM, Z, levels=np.linspace(56, 77, 15), cmap="YlOrBr", alpha=0.22)
    cs = ax.contour(TT, MM, Z, levels=levels, colors=PALETTE["muted"], linewidths=1.0, alpha=0.75)
    ax.clabel(cs, fmt="%.1f%%", fontsize=8.5, colors=PALETTE["muted"], inline=True)

    # Steepest ascent points from ch07 table
    pts_t = np.array([150, 160, 170, 180, 190, 200])
    pts_m = np.array([60, 65, 70, 75, 80, 85])

    ax.plot(pts_t[:5], pts_m[:5], color=PALETTE["accent"], lw=2.2, zorder=4)
    ax.plot(pts_t[4:], pts_m[4:], color=PALETTE["red"], lw=1.8, ls="--", zorder=4)
    ax.scatter(pts_t[:5], pts_m[:5], color=PALETTE["accent"], s=48, zorder=5)
    ax.scatter([pts_t[5]], [pts_m[5]], color=PALETTE["red"], s=52, marker="x", lw=2.0, zorder=5)

    ax.annotate("起點 62.0%\n(150°C, 60分)", xy=(150, 60), xytext=(145, 69),
                arrowprops=dict(arrowstyle="->", color=PALETTE["ink"], lw=1.0),
                fontsize=9, color=PALETTE["ink"], fontweight=600)
    ax.annotate("第 4 步高點 76.1%\n(190°C, 80分)", xy=(190, 80), xytext=(161, 88),
                arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.1),
                fontsize=9.2, color=PALETTE["blue"], fontweight=600)
    ax.annotate("第 5 步反轉 74.9%\n（越過山脊）", xy=(200, 85), xytext=(201, 91.2),
                arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.0),
                fontsize=8.8, color=PALETTE["red"], ha="center")

    # Local 2-factor rotatable CCD around (190, 80), half-width (dt=7°C, dm=4.5 min), axial a=sqrt(2)
    c_t, c_m, ht, hm = 190.0, 80.0, 6.5, 4.2
    a = math.sqrt(2)
    cube_t = [c_t - ht, c_t + ht, c_t + ht, c_t - ht, c_t - ht]
    cube_m = [c_m - hm, c_m - hm, c_m + hm, c_m + hm, c_m - hm]
    ax.plot(cube_t, cube_m, color=PALETTE["blue"], lw=1.2, ls=":", alpha=0.85, zorder=3)
    ax.scatter(cube_t[:4], cube_m[:4], color=PALETTE["blue"], s=36, zorder=6, label="CCD 立方點 (2²)")
    star_t = [c_t - a * ht, c_t + a * ht, c_t, c_t]
    star_m = [c_m, c_m, c_m - a * hm, c_m + a * hm]
    ax.scatter(star_t, star_m, color=PALETTE["teal"], s=56, marker="D", zorder=6, label="CCD 軸點 (±√2)")
    ax.scatter([c_t], [c_m], color=PALETTE["ink"], s=58, marker="o", facecolors=PALETTE["bg"], edgecolors=PALETTE["ink"], lw=1.8, zorder=7, label="中心重複點")

    ax.text(165, 57.5, "階段二：最陡上升路徑", fontsize=9.5, color=PALETTE["accent"], fontweight=600, rotation=16)
    ax.legend(loc="lower right", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=8.8)
    ax.set_xlabel("反應溫度 (°C)", fontsize=10, color=PALETTE["muted"])
    ax.set_ylabel("反應時間 (分鐘)", fontsize=10, color=PALETTE["muted"])
    ax.set_xlim(142, 212)
    ax.set_ylim(52, 96.5)
    save_figure(fig, OUT_DIR / "fig07-rsm-contour.png")


def build_fig08():
    fig, ax = new_figure(
        "CUPED 降變異效益：剩餘變異數比例 (1 − ρ²) 隨相關係數陡降",
        "ρ 越高，實驗前共變數扣掉的雜訊越多；基準點 ρ = 0.7 時變異數剩 51%（等效樣本約 1.96 倍）",
        figsize=(8.6, 4.4),
    )
    rho = np.linspace(0, 0.94, 400)
    rem = (1.0 - rho**2) * 100.0

    ax.fill_between(rho, rem, 100, color=PALETTE["teal"], alpha=0.14)
    ax.plot(rho, rem, color=PALETTE["blue"], lw=2.5)
    ax.axhline(100, color=PALETTE["muted"], ls=":", lw=1.0)

    highlights = [
        (0.30, "ρ = 0.30\n剩 91% (1.10×)\n體感幾乎無差", (0.06, 62), PALETTE["muted"]),
        (0.70, "基準點 ρ = 0.70\n剩 51%（約 1.96× 樣本）", (0.42, 36), PALETTE["accent"]),
        (0.85, "ρ = 0.85\n剩 27.8% (3.60×)", (0.58, 12), PALETTE["teal"]),
    ]
    for r_val, label, xy_txt, col in highlights:
        y_val = (1.0 - r_val**2) * 100.0
        ax.scatter([r_val], [y_val], color=col, s=62, zorder=5)
        ax.plot([r_val, r_val], [0, y_val], color=col, ls="--", lw=1.0, alpha=0.55)
        ax.annotate(label, xy=(r_val, y_val), xytext=xy_txt,
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.15),
                    fontsize=9.2, color=col, fontweight=600)

    ax.text(0.68, 86, "被實驗前共變數 X 消除的變異數比例 (ρ²)", fontsize=9.5, color=PALETTE["teal"], ha="center", fontweight=600)
    ax.set_xlabel("實驗前共變數 X 與結果 Y 的相關係數 ρ", fontsize=10, color=PALETTE["muted"])
    ax.set_ylabel("調整後剩餘變異數比例 (%)", fontsize=10, color=PALETTE["muted"])
    ax.set_xlim(0, 0.96)
    ax.set_ylim(0, 108)
    ax.set_xticks([0, 0.2, 0.3, 0.5, 0.7, 0.85, 0.95])
    save_figure(fig, OUT_DIR / "fig08-cuped-variance.png")


def build_fig09():
    fig, ax = new_figure(
        "固定門檻偷看膨脹：雙尾 α = 0.05 下反覆偷看的實際偽陽性率",
        "對照 ch09 數值表：即使各次檢定高度相關，每天偷看仍讓偽陽性率飆升至近 20%",
        figsize=(8.6, 4.4),
    )
    ks = np.array([1, 2, 5, 10, 20, 50, 100])
    actual = np.array([5.0, 8.3, 14.2, 19.3, 24.8, 32.0, 37.4])
    indep = (1.0 - 0.95**ks) * 100.0

    ax.axhline(5.0, color=PALETTE["teal"], ls="--", lw=1.3, label="名目誤報門檻 (5.0%)")
    ax.plot(ks, indep, color=PALETTE["muted"], ls=":", lw=1.8, marker="s", ms=4.5, label="完全獨立上界 1 − 0.95^K")
    ax.plot(ks, actual, color=PALETTE["red"], lw=2.6, marker="o", ms=6.2, label="實際累積偷看偽陽性率（等距偷看）")

    ax.annotate("守紀律 K=1\n5.0%", xy=(1, 5.0), xytext=(1.35, 16),
                arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.0),
                fontsize=9, color=PALETTE["teal"], fontweight=600)
    ax.annotate("兩週每天看 K=10\n≈ 19.3%", xy=(10, 19.3), xytext=(5.5, 36),
                arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.15),
                fontsize=9.5, color=PALETTE["red"], fontweight=600)
    ax.annotate("K=100\n≈ 37.4%", xy=(100, 37.4), xytext=(48, 49),
                arrowprops=dict(arrowstyle="->", color=PALETTE["red"], lw=1.15),
                fontsize=9.5, color=PALETTE["red"], fontweight=600)

    ax.set_xscale("log")
    ax.set_xticks(ks)
    ax.set_xticklabels([str(k) for k in ks], fontsize=9.5, color=PALETTE["ink"])
    ax.set_xlabel("等距偷看次數 K（對數尺度）", fontsize=10, color=PALETTE["muted"])
    ax.set_ylabel("累積偽陽性率 (%)", fontsize=10, color=PALETTE["muted"])
    ax.set_ylim(0, 105)
    ax.set_xlim(0.85, 125)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9)
    save_figure(fig, OUT_DIR / "fig09-peeking-inflation.png")


def build_fig10():
    fig, ax = new_figure(
        "叢集隨機化的設計效應：DEFF = 1 + (m − 1) × ρ_ICC",
        "當單一叢集規模 m 很大時，微小的組內相關係數就會讓有效樣本數劇烈崩塌",
        figsize=(8.6, 4.4),
    )
    m = np.linspace(1, 1000, 400)
    curves = [
        (0.01, PALETTE["teal"], "ρ_ICC = 0.01（m=1000 → 11.0×）"),
        (0.05, PALETTE["blue"], "ρ_ICC = 0.05（m=1000 → 51.0×）"),
        (0.20, PALETTE["red"], "ρ_ICC = 0.20（m=1000 → 200.8×）"),
    ]
    for icc, col, lbl in curves:
        deff = 1.0 + (m - 1.0) * icc
        ax.plot(m, deff, color=col, lw=2.3, label=lbl)

    # Highlight ch10 ride-sharing example: m=1000, icc=0.05 -> DEFF=50.95
    ax.scatter([1000], [50.95], color=PALETTE["accent"], s=70, zorder=6)
    ax.annotate("ch10 共乘平台案例\nm = 1,000, ρ_ICC = 0.05\nDEFF = 50.95（2萬人剩 393 有效人）",
                xy=(1000, 50.95), xytext=(555, 74),
                arrowprops=dict(arrowstyle="->", color=PALETTE["accent"], lw=1.25),
                fontsize=9.2, color=PALETTE["accent"], fontweight=600)

    ax.set_xlabel("單一叢集規模 m（每城／每校人數）", fontsize=10, color=PALETTE["muted"])
    ax.set_ylabel("設計效應 DEFF（所需樣本膨脹倍數）", fontsize=10, color=PALETTE["muted"])
    ax.set_xlim(0, 1040)
    ax.set_ylim(0, 218)
    ax.legend(loc="upper left", frameon=True, facecolor=PALETTE["bg"], edgecolor=PALETTE["grid"], fontsize=9)
    save_figure(fig, OUT_DIR / "fig10-cluster-deff.png")


def build_fig12():
    fig, ax = new_figure(
        "雙重差分法（DiD）：Card & Krueger（1994）最低工資實證拆解",
        "借賓州對照組的同期下滑斜率 (−2.16)，推估新澤西州若未調薪的反事實落點 (18.28)",
        figsize=(8.6, 4.5),
    )
    x = np.array([0, 1])
    pa = np.array([23.33, 21.17])
    nj = np.array([20.44, 21.03])
    nj_cf = np.array([20.44, 20.44 - 2.16])  # 18.28

    ax.axvspan(0.45, 1.38, color=PALETTE["wash"], alpha=0.85, zorder=0)
    ax.axvline(0.45, color=PALETTE["muted"], ls="--", lw=1.2, zorder=1)
    ax.text(0.47, 24.45, "1992 年 4 月\n新澤西調升最低工資", fontsize=9, color=PALETTE["muted"], va="top")

    ax.plot(x, pa, color=PALETTE["muted"], lw=2.3, marker="o", ms=7, zorder=3)
    ax.plot(x, nj_cf, color=PALETTE["blue"], lw=1.9, ls="--", marker="o", ms=6, mfc=PALETTE["bg"], zorder=3)
    ax.plot(x, nj, color=PALETTE["blue"], lw=2.6, marker="o", ms=7, zorder=4)

    # Data point labels
    ax.text(-0.04, 23.33, "23.33", ha="right", va="center", fontsize=9.5, color=PALETTE["muted"], fontweight=600)
    ax.text(1.03, 21.62, "賓州對照組 21.17 (−2.16)", ha="left", va="center", fontsize=9.2, color=PALETTE["muted"], fontweight=600)
    ax.text(-0.04, 20.44, "20.44", ha="right", va="center", fontsize=9.5, color=PALETTE["blue"], fontweight=600)
    ax.text(1.03, 20.72, "新澤西實際 21.03 (+0.59)", ha="left", va="center", fontsize=9.2, color=PALETTE["blue"], fontweight=600)
    ax.text(1.03, 18.28, "新澤西反事實 18.28\n（平行趨勢推估）", ha="left", va="center", fontsize=9.0, color=PALETTE["blue"])

    # DiD bracket
    ax.annotate("", xy=(0.94, 21.03), xytext=(0.94, 18.28),
                arrowprops=dict(arrowstyle="<->", color=PALETTE["accent"], lw=2.1))
    ax.text(0.90, 19.65, "DiD 因果效應\n+2.75 FTE", ha="right", va="center",
            fontsize=10, color=PALETTE["accent"], fontweight=600)

    ax.text(0.18, 22.8, "賓州（未調薪）", fontsize=9.5, color=PALETTE["muted"], fontweight=600, rotation=-11)
    ax.text(0.15, 20.95, "新澤西（調薪）", fontsize=9.5, color=PALETTE["blue"], fontweight=600, rotation=3)

    ax.set_xlim(-0.22, 1.52)
    ax.set_ylim(17.2, 24.8)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["調薪前（1992 年初）", "調薪後（1992 年底）"], fontsize=10, color=PALETTE["ink"])
    ax.set_ylabel("平均每家速食店全職等值員工 (FTE)", fontsize=10, color=PALETTE["muted"])
    save_figure(fig, OUT_DIR / "fig12-did-parallel-trends.png")


def _gsd_crossing_prob(bounds, k_looks=5):
    """Exact two-sided crossing probability for Brownian motion at t_k = k / K."""
    from scipy import stats

    dt = 1.0 / k_looks
    sd = math.sqrt(dt)
    w = np.array([0.0])
    p = np.array([1.0])
    for k in range(1, k_looks + 1):
        tk = k / k_looks
        lim = bounds[k - 1] * math.sqrt(tk)
        n_grid = 1601
        w_next = np.linspace(-lim, lim, n_grid)
        dw = w_next[1] - w_next[0]
        wt = np.full(n_grid, dw)
        wt[0] *= 0.5
        wt[-1] *= 0.5
        if k == 1:
            p_next = stats.norm.pdf(w_next, 0.0, sd) * wt
        else:
            diff = w_next[:, None] - w[None, :]
            kern = np.exp(-0.5 * (diff / sd) ** 2) / (sd * math.sqrt(2.0 * math.pi))
            p_next = (kern @ p) * wt
        w, p = w_next, p_next
    return 1.0 - float(p.sum())


def build_fig09_sequential_bounds():
    from scipy import optimize

    k_looks = 5
    looks = np.arange(1, k_looks + 1)
    c_poc = optimize.brentq(
        lambda c: _gsd_crossing_prob([c] * k_looks, k_looks) - 0.05, 2.0, 3.0
    )
    c_obf = optimize.brentq(
        lambda c: _gsd_crossing_prob(
            [c * math.sqrt(k_looks / k) for k in range(1, k_looks + 1)], k_looks
        )
        - 0.05,
        1.8,
        2.5,
    )
    pocock = np.full(k_looks, c_poc)
    obf = np.array([c_obf * math.sqrt(k_looks / k) for k in range(1, k_looks + 1)])

    fig, ax = new_figure(
        "群組序貫停損邊界：Pocock vs O'Brien–Fleming（K = 5 等距檢查）",
        "雙尾總 α = 0.05：OBF 前緊後鬆，終點臨界值 2.040 幾乎貼近固定樣本的 1.960",
        figsize=(8.6, 4.6),
    )

    ax.axhline(
        1.96,
        color=PALETTE["red"],
        ls="--",
        lw=1.5,
        label="固定樣本單次門檻 (|Z| = 1.960，偷看會膨脹)",
    )
    ax.plot(
        looks,
        pocock,
        color=PALETTE["accent"],
        lw=2.3,
        marker="s",
        ms=6.0,
        label=f"Pocock 邊界（固定 |Z| = {c_poc:.3f}）",
    )
    ax.plot(
        looks,
        obf,
        color=PALETTE["blue"],
        lw=2.6,
        marker="o",
        ms=6.8,
        label="O'Brien–Fleming 邊界（前緊後鬆）",
    )

    # Direct value labels for OBF
    for idx, (lk, val) in enumerate(zip(looks, obf)):
        if idx == 3:
            ax.text(
                lk,
                val - 0.13,
                f"{val:.3f}",
                ha="center",
                va="top",
                fontsize=9.2,
                color=PALETTE["blue"],
                fontweight=600,
            )
        elif idx == 4:
            ax.annotate(
                f"{val:.3f}",
                xy=(lk, val),
                xytext=(lk - 0.06, val + 0.14),
                ha="right",
                va="bottom",
                fontsize=9.2,
                color=PALETTE["blue"],
                fontweight=600,
            )
        else:
            ax.text(
                lk + 0.04,
                val + 0.13,
                f"{val:.3f}",
                ha="center",
                va="bottom",
                fontsize=9.2,
                color=PALETTE["blue"],
                fontweight=600,
            )

    # Label Pocock constant level once on the right-mid side
    ax.text(
        1.0,
        c_poc + 0.12,
        f"{c_poc:.3f}",
        ha="center",
        va="bottom",
        fontsize=9.0,
        color=PALETTE["accent"],
        fontweight=600,
    )
    ax.text(
        5.0,
        c_poc + 0.13,
        f"{c_poc:.3f}",
        ha="center",
        va="bottom",
        fontsize=9.0,
        color=PALETTE["accent"],
        fontweight=600,
    )
    ax.text(
        5.02,
        1.96 - 0.16,
        "1.960",
        ha="center",
        va="top",
        fontsize=8.8,
        color=PALETTE["red"],
        fontweight=600,
    )

    # Shaded callout for early strictness
    ax.annotate(
        "早期極嚴格：\n僅壓倒性證據才提前中止",
        xy=(1.0, obf[0]),
        xytext=(1.55, 4.38),
        arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=1.1),
        fontsize=9.0,
        color=PALETTE["blue"],
        va="center",
    )

    ax.set_xticks(looks)
    ax.set_xticklabels(
        [f"第 {k} 次\n({k * 20}%)" for k in looks], fontsize=9.5, color=PALETTE["ink"]
    )
    ax.set_xlabel("等距期中檢查點（資訊進度 t = n / N_max）", fontsize=10, color=PALETTE["muted"])
    ax.set_ylabel("雙尾拒絕臨界值 |Z|", fontsize=10, color=PALETTE["muted"])
    ax.set_xlim(0.68, 5.32)
    ax.set_ylim(1.45, 5.15)
    ax.legend(
        loc="upper right",
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=8.9,
    )
    save_figure(fig, OUT_DIR / "fig09-sequential-bounds.png")


def build_fig13_fwer_inflation():
    fig, ax = new_figure(
        "多重比較危機：家族錯誤率 FWER = 1 − (1 − 0.05)^m 隨檢定數暴增",
        "即使全部虛無假設都成立且檢定彼此獨立，同時看 20 個指標仍有 64.2% 機率出現至少一次假陽性",
        figsize=(8.6, 4.5),
    )
    m_curve = np.arange(1, 56)
    fwer = (1.0 - 0.95**m_curve) * 100.0

    ax.fill_between(m_curve, 5.0, fwer, color=PALETTE["red"], alpha=0.09)
    ax.axhline(
        5.0,
        color=PALETTE["teal"],
        ls="--",
        lw=2.0,
        label="Bonferroni 校正控制上界（α_adj = 0.05 / m → FWER ≤ 5%）",
    )
    ax.plot(
        m_curve,
        fwer,
        color=PALETTE["red"],
        lw=2.6,
        label="未校正家族錯誤率 1 − (1 − 0.05)^m",
    )

    highlights = [
        (1, 5.0, "m = 1\n5.0%", (0.8, 25.0), PALETTE["teal"]),
        (10, (1.0 - 0.95**10) * 100.0, "m = 10\n40.1%", (12.8, 25.0), PALETTE["red"]),
        (20, (1.0 - 0.95**20) * 100.0, "m = 20\n64.2%", (24.0, 48.0), PALETTE["red"]),
        (50, (1.0 - 0.95**50) * 100.0, "m = 50\n92.3%", (41.5, 76.0), PALETTE["red"]),
    ]
    for m_val, y_val, label, xy_txt, col in highlights:
        ax.scatter([m_val], [y_val], color=col, s=64, zorder=6)
        ax.annotate(
            label,
            xy=(m_val, y_val),
            xytext=xy_txt,
            arrowprops=dict(arrowstyle="->", color=col, lw=1.15),
            fontsize=9.2,
            color=col,
            fontweight=600,
        )

    ax.text(
        35,
        8.6,
        "Bonferroni 嚴格守住 ≤ 5% 線",
        fontsize=9.0,
        color=PALETTE["teal"],
        fontweight=600,
        ha="center",
    )

    ax.set_xlabel("同時進行的獨立檢定數量 m（指標數 × 分群數）", fontsize=10, color=PALETTE["muted"])
    ax.set_ylabel("至少出現一次偽陽性的機率 FWER (%)", fontsize=10, color=PALETTE["muted"])
    ax.set_xlim(0, 56)
    ax.set_ylim(0, 108)
    ax.set_xticks([1, 10, 20, 30, 40, 50])
    ax.legend(
        loc="upper left",
        frameon=True,
        facecolor=PALETTE["bg"],
        edgecolor=PALETTE["grid"],
        fontsize=8.9,
    )
    save_figure(fig, OUT_DIR / "fig13-fwer-inflation.png")


def main():
    font = apply_editorial_style()
    print("Editorial font:", font)
    for fn in (
        build_fig02,
        build_fig07,
        build_fig08,
        build_fig09,
        build_fig09_sequential_bounds,
        build_fig10,
        build_fig12,
        build_fig13_fwer_inflation,
    ):
        fn()
        print("Built:", fn.__name__)


if __name__ == "__main__":
    main()
