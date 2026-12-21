"""Shared editorial Matplotlib styling and glyph-checked export for book figures.

Usage inside a book's build_figures.py:

    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools/md-reader"))
    from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

    apply_editorial_style()
    fig, ax = new_figure("圖表主標題", "副標題或成立條件")
    ...
    save_figure(fig, Path(__file__).parent / "book-src/figures/my-chart.png")
"""

import argparse
import os
import tempfile
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

PALETTE = {
    "ink": "#2f2b24",
    "muted": "#787062",
    "grid": "#e6decb",
    "accent": "#b05a1e",
    "blue": "#2b5c8f",
    "teal": "#2d7a6e",
    "red": "#c94a38",
    "purple": "#7a528a",
    "bg": "#ffffff",
    "wash": "#f7f2e9",
}

DEFAULT_CJK_FONTS = (
    "PingFang TC",
    "Heiti TC",
    "Noto Sans CJK TC",
    "Hiragino Sans GB",
    "Apple LiGothic",
    "Arial Unicode MS",
)


def pick_cjk_font(candidates=DEFAULT_CJK_FONTS):
    """Return the first installed Traditional-Chinese-capable sans font name."""
    available = {entry.name for entry in font_manager.fontManager.ttflist}
    for name in candidates:
        if name in available:
            return name
    return "DejaVu Sans"


def apply_editorial_style(font_candidates=DEFAULT_CJK_FONTS):
    """Apply consistent book-grade Matplotlib defaults and return the chosen font."""
    font = pick_cjk_font(font_candidates)
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": [font, "DejaVu Sans"],
            "axes.unicode_minus": False,
            "axes.edgecolor": PALETTE["muted"],
            "axes.labelcolor": PALETTE["muted"],
            "xtick.color": PALETTE["muted"],
            "ytick.color": PALETTE["muted"],
            "grid.color": PALETTE["grid"],
            "grid.linewidth": 0.9,
            "figure.facecolor": PALETTE["bg"],
            "axes.facecolor": PALETTE["bg"],
            "svg.fonttype": "none",
        }
    )
    return font


def new_figure(title, subtitle=None, figsize=(8.6, 4.5), dpi=220, y_grid=True):
    """Create a clean editorial (fig, ax) pair with top/right spines removed."""
    fig, ax = plt.subplots(figsize=figsize, dpi=dpi)
    fig.patch.set_facecolor(PALETTE["bg"])
    ax.set_facecolor(PALETTE["bg"])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(PALETTE["grid"])
    ax.spines["bottom"].set_color(PALETTE["muted"])
    if y_grid:
        ax.grid(axis="y", color=PALETTE["grid"], lw=0.9, zorder=0)
    if title:
        fig.suptitle(
            title,
            x=0.04,
            y=0.96,
            ha="left",
            fontsize=13.5,
            fontweight=600,
            color=PALETTE["ink"],
        )
    if subtitle:
        ax.set_title(
            subtitle,
            loc="left",
            fontsize=10,
            color=PALETTE["muted"],
            pad=10,
        )
    return fig, ax


def save_figure(fig, path, dpi=220, strict_glyphs=True, close=True, tight_rect=(0, 0, 1, 0.91)):
    """Atomically save a figure and fail fast if any glyph is missing from the font."""
    dest = Path(path).resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    suffix = dest.suffix or ".png"

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", UserWarning)
        if tight_rect is not None:
            fig.tight_layout(rect=tight_rect)
        fd, tmp_name = tempfile.mkstemp(dir=dest.parent, prefix=f".{dest.stem}.", suffix=suffix)
        os.close(fd)
        try:
            fig.savefig(tmp_name, dpi=dpi, facecolor=PALETTE["bg"])
            missing = [
                str(w.message)
                for w in caught
                if "missing from font" in str(w.message).lower()
            ]
            if strict_glyphs and missing:
                raise ValueError(
                    f"Missing font glyph(s) while rendering {dest.name}: {'; '.join(missing)}"
                )
            os.replace(tmp_name, dest)
        except Exception:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
            raise
        finally:
            if close:
                plt.close(fig)
    return dest


def main():
    parser = argparse.ArgumentParser(description="Verify editorial Matplotlib figure style.")
    parser.add_argument("--smoke", help="Write a tiny smoke-test PNG to this path.")
    args = parser.parse_args()
    font = apply_editorial_style()
    print(f"font={font}")
    if args.smoke:
        fig, ax = new_figure("樣式測試", "確認繁中字型與輸出流程正常")
        ax.plot([0, 1, 2], [1, 3, 2], color=PALETTE["blue"], lw=2.2, marker="o")
        out = save_figure(fig, args.smoke)
        print(f"saved={out}")


if __name__ == "__main__":
    main()
