#!/usr/bin/env python3
"""Build a local offline bookshelf from books.json with multi-category filtering."""
import argparse
import html
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import quote
from common import ROOT, atomic_write, manifest, read_json

DEFAULT_PALETTE = [
    "#2b5b84",
    "#3d6b59",
    "#8c3b3b",
    "#5a4b81",
    "#485e74",
    "#b5651d",
    "#9a5b32",
    "#8a5a75",
    "#2f6f6d",
    "#7a6a3f",
    "#5f7350",
]
DEFAULT_CATEGORY = "未分類"


def _normalize_categories(book):
    raw = book.get("categories")
    if isinstance(raw, list):
        cats = [str(c).strip() for c in raw if str(c).strip()]
    elif isinstance(book.get("category"), str) and book["category"].strip():
        cats = [book["category"].strip()]
    else:
        cats = []
    # Deduplicate while preserving order
    seen, out = set(), []
    for c in cats:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out or [DEFAULT_CATEGORY]


def _render_static_fallback(books, cat_order, cat_colors):
    """Render initial grouped HTML so links work without JS and paint immediately."""
    grouped = {c: [] for c in cat_order}
    for b in books:
        primary = b["categories"][0]
        grouped.setdefault(primary, []).append(b)
    parts = []
    show_headers = not (len(cat_order) == 1 and cat_order[0] == DEFAULT_CATEGORY)
    for cat in cat_order:
        items = grouped.get(cat) or []
        if not items:
            continue
        color = cat_colors.get(cat, DEFAULT_PALETTE[0])
        cards = []
        for b in items:
            sub = html.escape(b["subtitle"])
            tags_html = "".join(
                f'<span class="tag" data-cat="{html.escape(t)}">{html.escape(t)}</span>'
                for t in b["categories"][1:]
            )
            cards.append(
                f'<a class="card" href="{b["href"]}" data-book-id="{html.escape(b["id"])}" '
                f'style="--spine:{html.escape(color)}">'
                f'<span class="x" title="從書架隱藏">✕</span>'
                f'<div class="ct">{html.escape(b["title"])}</div>'
                f'<div class="cs">{sub}</div>'
                f'<div class="card-foot">'
                f'<div class="tags">{tags_html}</div>'
                f'<div class="meta"><span class="cm">{b["count"]} 篇</span></div>'
                f'<div class="prog"><span class="pbar"><i></i></span><span class="ptxt"></span></div>'
                f'</div></a>'
            )
        head = (
            f'<div class="sec-bar" style="--spine:{html.escape(color)}">'
            f'<h2 class="sec-title"><span class="sec-dot"></span>{html.escape(cat)}'
            f'<span class="sec-cnt">{len(items)}</span></h2></div>'
            if show_headers
            else ""
        )
        parts.append(
            f'<section class="shelf-sec" data-cat="{html.escape(cat)}">'
            f'{head}<div class="grid">{"".join(cards)}</div></section>'
        )
    return "\n".join(parts)


def build(registry_path, output_override=None):
    registry_path = Path(registry_path).resolve()
    registry = read_json(registry_path)
    output = (
        Path(output_override).resolve()
        if output_override
        else (registry_path.parent / registry["shelf_output"]).resolve()
    )

    cat_order = []
    cat_colors = {}
    for entry in registry.get("categories", []):
        if isinstance(entry, dict) and entry.get("name"):
            name = str(entry["name"]).strip()
            if name and name not in cat_colors:
                cat_order.append(name)
                cat_colors[name] = str(entry.get("color") or DEFAULT_PALETTE[len(cat_colors) % len(DEFAULT_PALETTE)])
        elif isinstance(entry, str) and entry.strip():
            name = entry.strip()
            if name not in cat_colors:
                cat_order.append(name)
                cat_colors[name] = DEFAULT_PALETTE[len(cat_colors) % len(DEFAULT_PALETTE)]

    books, ids, titles = [], set(), set()
    total_chapters = 0
    for book in registry["books"]:
        cfg_path = (registry_path.parent / book["config"]).resolve()
        cfg, chapters = manifest(cfg_path)
        if cfg["id"] != book["id"]:
            raise ValueError(f"Registry/config id mismatch: {cfg_path}")
        if cfg["id"] in ids or cfg["title"] in titles:
            raise ValueError(f"Duplicate registry id or title: {cfg['id']}")
        ids.add(cfg["id"])
        titles.add(cfg["title"])
        target = (cfg_path.parent / cfg.get("output", "index.html")).resolve()
        href = quote(os.path.relpath(target, output.parent), safe="/")
        cats = _normalize_categories(book)
        for c in cats:
            if c not in cat_colors:
                cat_order.append(c)
                cat_colors[c] = DEFAULT_PALETTE[len(cat_colors) % len(DEFAULT_PALETTE)]
        total_chapters += len(chapters)
        books.append(
            dict(
                id=cfg["id"],
                title=cfg["title"],
                subtitle=cfg.get("subtitle", ""),
                href=href,
                count=len(chapters),
                chapters=[c["id"] for c in chapters],
                categories=cats,
            )
        )
    if not books:
        raise ValueError("Registry contains zero books")

    # Keep only categories that contain at least one book (primary or secondary)
    used_cats = {c for b in books for c in b["categories"]}
    cat_order = [c for c in cat_order if c in used_cats]

    catalog = dict(
        title=registry.get("title", "書架"),
        subtitle=registry.get("subtitle", "個人書庫"),
        totalBooks=len(books),
        totalChapters=total_chapters,
        categories=[dict(name=c, color=cat_colors[c]) for c in cat_order],
        books=books,
    )
    payload = (
        json.dumps(catalog, ensure_ascii=False)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )
    template = (Path(__file__).parent / "templates/shelf.html").read_text(encoding="utf-8")
    values = dict(
        TITLE=html.escape(catalog["title"]),
        SUBTITLE=html.escape(catalog["subtitle"]),
        BOOK_COUNT=str(len(books)),
        CHAPTER_COUNT=str(total_chapters),
        CATEGORY_COUNT=str(0 if cat_order == [DEFAULT_CATEGORY] else len(cat_order)),
        FALLBACK_SECTIONS=_render_static_fallback(books, cat_order, cat_colors),
        CATALOG_DATA=payload,
    )
    atomic_write(output, re.sub(r"@@([A-Z_]+)@@", lambda m: values[m[1]], template))
    return dict(output=str(output), books=len(books), categories=len(cat_order))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=ROOT / "books.json")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(build(args.registry, args.output), ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
