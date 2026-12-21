"""Shared, dependency-free book tool primitives."""
import fnmatch
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def atomic_write(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(text)
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def write_json(path, value):
    atomic_write(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def merge(base, extra):
    result = dict(base)
    for key, value in extra.items():
        result[key] = merge(result[key], value) if isinstance(value, dict) and isinstance(result.get(key), dict) else value
    return result


def _type_name(value):
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__


def validate_lint_config(cfg, source="lint.config.json"):
    if not isinstance(cfg, dict):
        raise ValueError(f"{source}: root expected object, got {_type_name(cfg)}")
    depth_min = cfg.get("depth_min")
    if isinstance(depth_min, bool) or not isinstance(depth_min, int) or depth_min <= 0:
        raise ValueError(f"{source}: depth_min expected positive integer, got {_type_name(depth_min)}")
    for glob_key, allow_empty in [("chapter_globs", False), ("appendix_globs", True)]:
        globs = cfg.get(glob_key)
        if not isinstance(globs, list) or (not allow_empty and not globs) or any(not isinstance(g, str) or not g for g in globs):
            raise ValueError(f"{source}: {glob_key} expected {'array<string>' if allow_empty else 'non-empty array<string>'}, got {_type_name(globs)}")
    severity = cfg.get("severity", {})
    if not isinstance(severity, dict):
        raise ValueError(f"{source}: severity expected object<string, error|warn|off>, got {_type_name(severity)}")
    for k, v in severity.items():
        if not isinstance(k, str) or v not in {"error", "warn", "off"}:
            raise ValueError(f"{source}: severity.{k} expected error|warn|off, got {v!r}")
    vocab_error = cfg.get("vocab_error", {})
    if not isinstance(vocab_error, dict):
        raise ValueError(f"{source}: vocab_error expected object<string,string>, got {_type_name(vocab_error)}")
    for k, v in vocab_error.items():
        if not isinstance(k, str) or not k.strip() or not isinstance(v, str):
            raise ValueError(f"{source}: vocab_error entries must map non-empty string -> string (bad key {k!r})")
    vocab_regex = cfg.get("vocab_regex_warn", [])
    if not isinstance(vocab_regex, list):
        raise ValueError(f"{source}: vocab_regex_warn expected array<object>, got {_type_name(vocab_regex)}")
    for idx, rule in enumerate(vocab_regex):
        if not isinstance(rule, dict):
            raise ValueError(f"{source}: vocab_regex_warn[{idx}] expected object, got {_type_name(rule)}")
        for field in ("pattern", "term", "replace"):
            if not isinstance(rule.get(field), str) or not rule[field]:
                raise ValueError(f"{source}: vocab_regex_warn[{idx}].{field} expected non-empty string")
        try:
            re.compile(rule["pattern"])
        except re.error as exc:
            raise ValueError(f"{source}: vocab_regex_warn[{idx}].pattern invalid regex ({exc})") from exc
    slots = cfg.get("skeleton_slots", [])
    if not isinstance(slots, list):
        raise ValueError(f"{source}: skeleton_slots expected array, got {_type_name(slots)}")
    for idx, slot in enumerate(slots):
        if isinstance(slot, str):
            if not slot:
                raise ValueError(f"{source}: skeleton_slots[{idx}] must not be empty")
        elif isinstance(slot, list) and slot and all(isinstance(v, str) and v for v in slot):
            pass
        else:
            raise ValueError(f"{source}: skeleton_slots[{idx}] expected non-empty string or array<string>")
    forbidden = cfg.get("forbidden_chars", "")
    if not isinstance(forbidden, str):
        raise ValueError(f"{source}: forbidden_chars expected string, got {_type_name(forbidden)}")
    for key in ["depth_unit_pattern", "solution_pattern", "difficulty_pattern", "time_pattern"]:
        pat = cfg.get(key)
        if not isinstance(pat, str) or not pat:
            raise ValueError(f"{source}: {key} expected regex string, got {_type_name(pat)}")
        try:
            re.compile(pat)
        except re.error as exc:
            raise ValueError(f"{source}: {key} invalid regex ({exc})") from exc
    return cfg


def load_config(lang="zh-TW", config=None):
    base = read_json(HERE / "lang" / (lang + ".json"))
    if not isinstance(base, dict):
        raise ValueError(f"lang/{lang}.json: root expected object, got {_type_name(base)}")
    if config:
        extra = read_json(config)
        if not isinstance(extra, dict):
            raise ValueError(f"{config}: root expected object, got {_type_name(extra)}")
        result = merge(base, extra)
        source = Path(config).name
    else:
        result = base
        source = f"lang/{lang}.json"
    return validate_lint_config(result, source=source)


def book_config(root, lang="zh-TW", config=None):
    inferred = Path(root) / "_meta/lint.config.json"
    return load_config(lang, config or (inferred if inferred.is_file() else None))


def matches(path, patterns):
    return any(fnmatch.fnmatch(path.as_posix(), p) or fnmatch.fnmatch(path.name, p) for p in patterns)


def markdown_files(root):
    return sorted(p for p in Path(root).rglob("*.md") if not any(part.startswith(".") for part in p.relative_to(root).parts))


def is_chapter(path, root, config):
    rel = path.relative_to(root)
    return "_meta" not in rel.parts and matches(rel, config["chapter_globs"]) and not matches(rel, config["appendix_globs"])


def chapter_files(root, config):
    return [p for p in markdown_files(root) if is_chapter(p, root, config)]


def digest(*values):
    return hashlib.sha256(json.dumps(values, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def manifest(config_path):
    config_path = Path(config_path).resolve()
    cfg = read_json(config_path)
    chapters, seen, paths = [], set(), set()
    for group in cfg.get("groups", []):
        files = [config_path.parent / p for p in group.get("files", [])]
        if "dir" in group:
            matches_in_dir = sorted((config_path.parent / group["dir"]).glob(group.get("pattern", "*.md")))
            if not matches_in_dir:
                raise ValueError(f"Manifest group matched zero files: {group['dir']}")
            files += matches_in_dir
        for path in files:
            path = path.resolve()
            if not path.is_file():
                raise ValueError(f"Missing manifest file: {path}")
            if path in paths:
                raise ValueError(f"Repeated manifest file: {path}")
            paths.add(path)
            chapter_id = path.stem
            if chapter_id in seen:
                raise ValueError(f"Duplicate chapter id: {chapter_id}")
            if not re.fullmatch(r"[A-Za-z0-9_-]+", chapter_id):
                raise ValueError(f"Unsafe chapter id: {chapter_id}")
            seen.add(chapter_id)
            text = path.read_text(encoding="utf-8")
            title = re.search(r"^#\s+(.+)$", text, re.M)
            chapters.append(dict(id=chapter_id, file=path.name, group=group["title"], title=title.group(1) if title else chapter_id, md=text, path=str(path)))
    if not chapters:
        raise ValueError("Manifest contains zero chapters")
    return cfg, chapters
