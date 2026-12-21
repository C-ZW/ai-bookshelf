#!/usr/bin/env python3
"""Check book contracts. Zero matched chapters always fails."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unicodedata
from common import HERE, book_config, is_chapter, markdown_files


def is_punct(ch):
    return bool(ch) and unicodedata.category(ch).startswith(("P", "S"))


_FENCE_OPEN_RE = re.compile(r"^([ \t]*)(`{3,}|~{3,})([^\n]*)$")
_SINGLE_DOLLAR_MATH_RE = re.compile(
    r"(?<!\\)(?<!\$)\$(?!\$)(?!\s)([^$\n]{1,120}?)(?<!\s)(?<!\\)\$(?!\$)"
)
_CURRENCY_LIKE_RE = re.compile(
    r"^\d[\d,]*(?:\.\d+)?(?:\s*[kKmMbBtT%])?(?:\s*(?:–|—|-|~|to|至)\s*\$?\d[\d,]*(?:\.\d+)?)?$"
)
_LATEX_HINT_RE = re.compile(r"\\[A-Za-z]+|[_^]|[=<>±×÷∑∫√∞α-ωΑ-Ω]|[A-Za-z]\([^)]*\)")


def _strip_inline_code_and_urls(line):
    # Replace inline code spans and URLs with spaces of equal length to preserve indices.
    def _blank(m):
        return " " * len(m.group(0))

    cleaned = re.sub(r"(`+)([^`]*?)\1", _blank, line)
    cleaned = re.sub(r"https?://[^\s)]+", _blank, cleaned)
    return cleaned


def scan_markdown(text):
    """Scan Markdown into discrete blocks and KaTeX expressions with line numbers."""
    lines = text.splitlines()
    blocks = []
    math_items = []
    syntax_issues = []
    single_dollar_issues = []

    in_fence = None  # (fence_char, fence_len, start_line, buf)
    in_display = None  # (start_line, buf)
    prose_lines = []
    no_fence_lines = []

    for lineno, line in enumerate(lines, 1):
        if in_fence is not None:
            fchar, flen, fstart, fbuf = in_fence
            if re.match(rf"^[ \t]*{re.escape(fchar)}{{{flen},}}[ \t]*$", line):
                blocks.append(dict(kind="fenced_code", start=fstart, end=lineno, content="\n".join(fbuf)))
                in_fence = None
            else:
                fbuf.append(line)
            prose_lines.append("")
            no_fence_lines.append("")
            continue

        m_fence = _FENCE_OPEN_RE.match(line)
        if m_fence and in_display is None:
            token = m_fence.group(2)
            # CommonMark: backtick fence info string cannot contain backticks
            if token[0] != "`" or "`" not in m_fence.group(3):
                in_fence = (token[0], len(token), lineno, [])
                prose_lines.append("")
                no_fence_lines.append("")
                continue

        no_fence_lines.append(line)
        prose_lines.append(_strip_inline_code_and_urls(line))

        scan = prose_lines[-1]
        pos = 0
        while pos < len(scan):
            if in_display is not None:
                close_idx = scan.find("$$", pos)
                if close_idx == -1:
                    in_display[1].append(line[pos:])
                    break
                in_display[1].append(line[pos:close_idx])
                tex = "\n".join(in_display[1]).strip()
                blocks.append(dict(kind="display_math", start=in_display[0], end=lineno, content=tex))
                if tex:
                    math_items.append(dict(line=in_display[0], display=True, tex=tex))
                in_display = None
                pos = close_idx + 2
                continue

            next_disp = scan.find("$$", pos)
            next_open = scan.find(r"\(", pos)
            next_close = scan.find(r"\)", pos)
            candidates = [(i, kind) for i, kind in ((next_disp, "$$"), (next_open, r"\("), (next_close, r"\)")) if i != -1]
            if not candidates:
                # Check single-$ math on remaining prose fragment
                frag = scan[pos:]
                for sm in _SINGLE_DOLLAR_MATH_RE.finditer(frag):
                    inner = sm.group(1).strip()
                    if not inner or _CURRENCY_LIKE_RE.match(inner):
                        continue
                    if _LATEX_HINT_RE.search(inner):
                        single_dollar_issues.append((lineno, f"Use \\(...\\) instead of single-$ math: ${inner[:40]}$"))
                break

            idx, kind = min(candidates, key=lambda x: x[0])
            # Check single-$ math in the gap before this delimiter
            frag = scan[pos:idx]
            for sm in _SINGLE_DOLLAR_MATH_RE.finditer(frag):
                inner = sm.group(1).strip()
                if not inner or _CURRENCY_LIKE_RE.match(inner):
                    continue
                if _LATEX_HINT_RE.search(inner):
                    single_dollar_issues.append((lineno, f"Use \\(...\\) instead of single-$ math: ${inner[:40]}$"))

            if kind == "$$":
                in_display = (lineno, [line[idx + 2 :]])
                # Look for closing $$ on the same line
                same_close = scan.find("$$", idx + 2)
                if same_close != -1:
                    tex = line[idx + 2 : same_close].strip()
                    blocks.append(dict(kind="display_math", start=lineno, end=lineno, content=tex))
                    if tex:
                        math_items.append(dict(line=lineno, display=True, tex=tex))
                    in_display = None
                    pos = same_close + 2
                else:
                    break
            elif kind == r"\)":
                syntax_issues.append((lineno, r"Unmatched closing math delimiter \)"))
                pos = idx + 2
            else:  # \(
                close_inline = scan.find(r"\)", idx + 2)
                nested_open = scan.find(r"\(", idx + 2)
                if close_inline == -1 or (nested_open != -1 and nested_open < close_inline):
                    syntax_issues.append((lineno, r"Unclosed or nested inline math delimiter \("))
                    pos = idx + 2
                else:
                    tex = line[idx + 2 : close_inline].strip()
                    if tex:
                        math_items.append(dict(line=lineno, display=False, tex=tex))
                    pos = close_inline + 2

    if in_display is not None:
        syntax_issues.append((in_display[0], "Unclosed display math delimiter $$"))

    return dict(
        blocks=blocks,
        math_items=math_items,
        syntax_issues=syntax_issues,
        single_dollar_issues=single_dollar_issues,
        prose_lines=prose_lines,
        no_fence_lines=no_fence_lines,
    )


def verify_katex_strict(items_by_file):
    """Run one batched Node invocation against vendored katex.min.js with throwOnError=true."""
    katex_js = HERE / "vendor/katex/katex.min.js"
    if not katex_js.is_file():
        raise ValueError(f"KaTeX strict check requested but {katex_js} is missing")
    node_bin = shutil.which("node")
    if not node_bin:
        raise ValueError("KaTeX strict check requested (--strict-math) but `node` is not on PATH")
    payload = [
        dict(file=fname, line=item["line"], display=item["display"], tex=item["tex"])
        for fname, items in items_by_file.items()
        for item in items
    ]
    if not payload:
        return {}
    js = (
        "const fs=require('fs');"
        f"const katex=require({json.dumps(str(katex_js))});"
        "const items=JSON.parse(fs.readFileSync(0,'utf8'));"
        "const errs=[];"
        "for(const it of items){"
        "try{katex.renderToString(it.tex,{displayMode:it.display,throwOnError:true});}"
        "catch(e){errs.push({file:it.file,line:it.line,message:String(e.message||e)});}"
        "}"
        "process.stdout.write(JSON.stringify(errs));"
    )
    proc = subprocess.run([node_bin, "-e", js], input=json.dumps(payload, ensure_ascii=False), capture_output=True, text=True, timeout=60)
    if proc.returncode != 0:
        raise ValueError(f"KaTeX strict runner failed: {proc.stderr.strip()[:200]}")
    by_file = {}
    for err in json.loads(proc.stdout):
        by_file.setdefault(err["file"], []).append((err["line"], err["message"]))
    return by_file


def lint(root, config, strict_math=False):
    root = Path(root).resolve()
    files, errors = [], []
    all_math = {}
    entries_by_file = {}

    for path in markdown_files(root):
        if "_meta" in path.relative_to(root).parts:
            continue
        text = path.read_text(encoding="utf-8")
        scanned = scan_markdown(text)
        prose = "\n".join(scanned["prose_lines"])
        rel_name = str(path.relative_to(root))
        chapter = is_chapter(path, root, config)
        entry = dict(
            file=rel_name,
            is_chapter=chapter,
            depth_units=len(re.findall(config["depth_unit_pattern"], prose)),
            findings=[],
        )

        def add(rule, message, line=None, default_sev="error"):
            severity = config.get("severity", {}).get(rule, default_sev)
            if severity != "off":
                entry["findings"].append(dict(rule=rule, severity=severity, message=message, line=line))

        if chapter:
            if entry["depth_units"] < config["depth_min"]:
                add("depth", f"Depth {entry['depth_units']} < {config['depth_min']}")
            headings = re.findall(r"(?m)^#{2,4}\s+(.+)$", prose)
            positions = []
            for slot in config.get("skeleton_slots", []):
                variants = [slot] if isinstance(slot, str) else slot
                pos = next((i for i, h in enumerate(headings) if any(v in h for v in variants)), None)
                if pos is None:
                    add("skeleton", f"Missing heading: {variants}")
                else:
                    positions.append(pos)
            if positions != sorted(positions):
                add("skeleton_order", "Skeleton headings are out of order")
            if not re.search(config["solution_pattern"], prose):
                add("solution", "Missing worked-solution heading")
            for rule in ["difficulty", "time"]:
                if not re.search(config[rule + "_pattern"], prose):
                    add(rule, "Missing " + rule + " marker")
            has_example = any(
                re.search(r"\d", b["content"])
                for b in scanned["blocks"]
                if b["kind"] in {"fenced_code", "display_math"}
            )
            if not has_example:
                add("worked_example", "No fenced or display-math numerical example; review manually")

        for lineno, msg in scanned["syntax_issues"]:
            add("math_syntax", msg, lineno, default_sev="error")
        for lineno, msg in scanned["single_dollar_issues"]:
            add("single_dollar_math", msg, lineno, default_sev="warn")
        if scanned["math_items"]:
            all_math[rel_name] = scanned["math_items"]

        for number, (line, raw_line) in enumerate(zip(scanned["prose_lines"], scanned["no_fence_lines"]), 1):
            chars = sorted(set(line) & set(config.get("forbidden_chars", "")))
            if chars:
                add("forbidden_chars", "Review simplified characters: " + "".join(chars), number)
            for term, replacement in config.get("vocab_error", {}).items():
                if term in line:
                    add("vocab", f"{term} -> {replacement}", number)
            for rule in config.get("vocab_regex_warn", []):
                if re.search(rule["pattern"], line):
                    add("vocab_regex", f"{rule['term']} -> {rule['replace']}", number, default_sev="warn")
            for m in re.finditer(r"\*\*([^*\n]+)\*\*", raw_line):
                inner = m.group(1)
                before = raw_line[m.start() - 1] if m.start() > 0 else " "
                after = raw_line[m.end()] if m.end() < len(raw_line) else " "
                if (
                    inner[0].isspace()
                    or inner[-1].isspace()
                    or (is_punct(inner[0]) and not before.isspace() and not is_punct(before))
                    or (is_punct(inner[-1]) and not after.isspace() and not is_punct(after))
                ):
                    add(
                        "bold_flanking",
                        f"CommonMark bold will not render: {before.strip()}**{inner}**{after.strip()} -> move outer punctuation outside **",
                        number,
                    )
        files.append(entry)
        entries_by_file[rel_name] = entry

    if strict_math:
        katex_errs = verify_katex_strict(all_math)
        sev = config.get("severity", {}).get("math_katex", "error")
        if sev != "off":
            for rel_name, errs in katex_errs.items():
                target = entries_by_file[rel_name]
                for lineno, msg in errs:
                    target["findings"].append(dict(rule="math_katex", severity=sev, message=msg, line=lineno))

    count = sum(f["is_chapter"] for f in files)
    if count == 0:
        errors.append("Zero chapters matched chapter_globs")
    return dict(
        chapter_count=count,
        files=files,
        errors=errors,
        passed=not errors and not any(f["severity"] == "error" for e in files for f in e["findings"]),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book_src", type=Path)
    parser.add_argument("--lang", default="zh-TW")
    parser.add_argument("--config", type=Path)
    parser.add_argument("--strict-math", action="store_true", help="Batch-render all KaTeX formulas via Node (throwOnError=true)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        report = lint(args.book_src, book_config(args.book_src, args.lang, args.config), strict_math=args.strict_math)
    except (OSError, ValueError, KeyError, re.error) as exc:
        report = dict(passed=False, chapter_count=0, files=[], errors=[str(exc)])
    if args.json:
        print(json.dumps(report, ensure_ascii=False))
    else:
        print(f"Chapters: {report['chapter_count']}; {'PASS' if report['passed'] else 'FAIL'}")
        for error in report["errors"]:
            print("ERROR:", error)
        for entry in report["files"]:
            for finding in entry["findings"]:
                print(f"{entry['file']}:{finding['line'] or '-'}: {finding['severity']}: {finding['message']}")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
