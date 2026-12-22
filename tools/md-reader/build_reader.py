#!/usr/bin/env python3
"""Build a self-contained reader from an ordered JSON chapter manifest."""
import argparse
import base64
import html
import json
import mimetypes
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
from common import HERE, ROOT, atomic_write, manifest, read_json


def script_json(value):
    # HTML parsers recognize </script> even inside a JSON string.
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


_FENCE_LINE_RE = re.compile(r"^([ \t]*)(`{3,}|~{3,})([^\n]*)$")
_INLINE_CODE_RE = re.compile(r"(`+)([^`]*?)\1")
_MD_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
_REF_IMAGE_RE = re.compile(r"!\[[^\]]*\]\[[^\]]*\]")
_HTML_IMG_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE)


def _transform_prose_segments(text, fn):
    """Apply fn(line) only to non-fenced, non-inline-code Markdown segments."""
    out = []
    in_fence = None  # (char, length)
    for line in text.splitlines(keepends=True):
        body = line.rstrip("\r\n")
        eol = line[len(body):]
        if in_fence is not None:
            fchar, flen = in_fence
            if re.match(rf"^[ \t]*{re.escape(fchar)}{{{flen},}}[ \t]*$", body):
                in_fence = None
            out.append(line)
            continue
        m = _FENCE_LINE_RE.match(body)
        if m:
            tok = m.group(2)
            if tok[0] != "`" or "`" not in m.group(3):
                in_fence = (tok[0], len(tok))
                out.append(line)
                continue
        # Protect inline code spans on this line
        slots = []
        def _stash(match):
            idx = len(slots)
            slots.append(match.group(0))
            return f"\x00CODE{idx}\x00"
        masked = _INLINE_CODE_RE.sub(_stash, body)
        transformed = fn(masked)
        restored = re.sub(r"\x00CODE(\d+)\x00", lambda sm: slots[int(sm.group(1))], transformed)
        out.append(restored + eol)
    return "".join(out)


def has_prose_images(text):
    found = False
    def _check(line):
        nonlocal found
        if _MD_IMAGE_RE.search(line) or _REF_IMAGE_RE.search(line) or _HTML_IMG_RE.search(line):
            found = True
        return line
    _transform_prose_segments(text, _check)
    return found


def embed_images(text, source, allowed_root=None):
    source = Path(source).resolve()
    root_bound = Path(allowed_root).resolve() if allowed_root else source.parent

    def _process_line(line):
        if _REF_IMAGE_RE.search(line):
            raise ValueError("Reference-style images are unsupported in offline builds; use ![caption](local/path.png)")
        if _HTML_IMG_RE.search(line):
            raise ValueError("Raw HTML <img> tags are unsupported in offline builds; use ![caption](local/path.png)")

        def replace(match):
            alt, target = match.groups()
            target = target.strip().strip("<>")
            if target.startswith("data:image/"):
                return match[0]
            if urlsplit(target).scheme or target.startswith("//"):
                raise ValueError(f"Offline reader requires local image: {target}")
            path = (source.parent / unquote(target)).resolve()
            if not path.is_relative_to(root_bound):
                raise ValueError(f"Image escapes book directory: {target}")
            if not path.is_file():
                raise ValueError(f"Missing local image: {target}")
            mime = mimetypes.guess_type(path.name)[0]
            if not mime or not mime.startswith("image/"):
                raise ValueError(f"Unsupported image type: {target}")
            data = base64.b64encode(path.read_bytes()).decode("ascii")
            return f"![{alt}](data:{mime};base64,{data})"

        return _MD_IMAGE_RE.sub(replace, line)

    return _transform_prose_segments(text, _process_line)


def validate_registry(config_path, cfg, registry_path):
    registry = read_json(registry_path)
    entries = registry["books"]
    ids = [book["id"] for book in entries]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate book IDs in registry")
    conflicts = [book for book in entries if book["id"] == cfg["id"] and (registry_path.parent / book["config"]).resolve() != config_path]
    if conflicts:
        raise ValueError(f"Book id {cfg['id']} belongs to another config")
    return registry


def build(config_path, registry_path=ROOT / "books.json", output_override=None):
    config_path = Path(config_path).resolve()
    cfg, chapters = manifest(config_path)
    if not re.fullmatch(r"[A-Za-z0-9_-]+", cfg["id"]):
        raise ValueError("Book id must be a non-empty safe namespace")
    if cfg.get("ui_lang", "zh-TW") != "zh-TW":
        raise ValueError("Only the zh-TW reader UI is bundled")
    math_head = ""
    math_scripts = ""
    if cfg.get("math", True):
        katex_dir = HERE / "vendor/katex"
        css_path = katex_dir / "katex-inline.css"
        js_path = katex_dir / "katex.min.js"
        if not (css_path.is_file() and js_path.is_file()):
            raise ValueError("KaTeX assets are not bundled; vendor them before using math=true")
        css_text = css_path.read_text(encoding="utf-8").replace("</style", "<\\/style")
        js_text = js_path.read_text(encoding="utf-8").replace("</script", "<\\/script")
        math_head = f"<style>{css_text}</style>\n"
        math_scripts = f"<script>{js_text}</script>\n"
    registry_path = Path(registry_path).resolve()
    registry = validate_registry(config_path, cfg, registry_path)
    output = Path(output_override).resolve() if output_override else (config_path.parent / cfg.get("output", "index.html")).resolve()
    shelf = (registry_path.parent / registry["shelf_output"]).resolve()
    if not shelf.is_file():
        raise ValueError("Build the shelf before building readers")
    for chapter in chapters:
        source = Path(chapter.pop("path")).resolve()
        if cfg.get("inline_images", True):
            allowed_root = Path(os.path.commonpath([config_path.parent, source.parent]))
            chapter["md"] = embed_images(chapter["md"], source, allowed_root=allowed_root)
        elif has_prose_images(chapter["md"]):
            raise ValueError("Book has images; set inline_images=true for offline delivery")
    brand = '<div class="brand">' + html.escape(cfg["title"]) + '<br><span style="font-weight:400;font-size:12px;color:var(--muted)">' + html.escape(cfg.get("subtitle", "")) + '</span></div>'
    cat_colors = {c["name"]: c["color"] for c in registry.get("categories", []) if isinstance(c, dict) and c.get("name") and c.get("color")}
    accent = "#9c581c"
    for entry in registry.get("books", []):
        if entry.get("id") == cfg["id"]:
            cats = entry.get("categories") or ([entry["category"]] if entry.get("category") else [])
            if cats and cats[0] in cat_colors:
                accent = cat_colors[cats[0]]
            break
    values = dict(BOOK_DATA=script_json(dict(chapters=chapters)), TITLE_HTML=html.escape(cfg["title"]), ID_JSON=script_json(cfg["id"]), TITLE_JSON=script_json(cfg["title"]), BRAND_JSON=script_json(brand), SHELF_HREF=html.escape(os.path.relpath(shelf, output.parent)), FOOTER_HTML=html.escape(cfg.get("footer", "")), ACCENT_COLOR=html.escape(accent), MATH_HEAD=math_head, MATH_SCRIPTS=math_scripts)
    template = (HERE / "templates/reader.html").read_text(encoding="utf-8")
    result = re.sub(r"@@([A-Z_]+)@@", lambda m: values[m[1]], template)
    atomic_write(output, result)
    return dict(output=str(output), chapters=len(chapters), bytes=len(result.encode()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("--registry", type=Path, default=ROOT / "books.json")
    parser.add_argument("--output", type=Path, help="Optional preview output; does not alter config")
    args = parser.parse_args()
    try:
        print(json.dumps(build(args.config, args.registry, args.output), ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
