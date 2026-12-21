"""write-book P2 (Antigravity run_workflow): one writer agent per planned chapter, bounded retries (<=3).

Args contract (all paths absolute unless noted):
  skillDir      str  — write-book skill directory
  bookSrc       str  — book source directory
  lang          str  — book output language code (e.g. "zh-TW")
  form          str  — "instructional" | "narrative" | "reference"
  templatePath  str  — references/templates/chapter-writer.md
  chapters      list — [{ id, file, brief }] (`file` relative to bookSrc)
  maxAttempts   int? — default 3, must be 1..3
  model         str? — default "inherit"

Output (printed as JSON):
  { total, written, failed, results: [writer schema + attempts] }
"""
import json

A = json.loads(args) if isinstance(args, str) else args
if (
    not isinstance(A, dict)
    or not all(A.get(k) for k in ("skillDir", "bookSrc", "lang", "form", "templatePath"))
    or not isinstance(A.get("chapters"), list)
    or len(A["chapters"]) == 0
):
    raise ValueError("args must include skillDir, bookSrc, lang, form, templatePath, and a non-empty chapters array")

raw_max = A.get("maxAttempts", 3)
if isinstance(raw_max, bool) or not isinstance(raw_max, int) or raw_max < 1 or raw_max > 3:
    raise ValueError("maxAttempts must be an integer between 1 and 3")
MAX = raw_max
MODEL = A.get("model") or "inherit"

WRITER_SCHEMA = {
    "type": "object",
    "required": ["chapter_id", "status", "depth_units", "terms_defined", "bridge_used", "notes"],
    "additionalProperties": False,
    "properties": {
        "chapter_id": {"type": "string"},
        "status": {"enum": ["written", "failed"]},
        "depth_units": {"type": "number"},
        "terms_defined": {"type": "array", "items": {"type": "string"}},
        "bridge_used": {"type": "string"},
        "notes": {"type": "string"},
    },
}


def writer_prompt(ch):
    return "\n".join([
        "You are a chapter-writer agent in the write-book pipeline.",
        f"Read and follow EXACTLY this template: {A['templatePath']}",
        "Parameters:",
        f"- chapter_id: {ch['id']}",
        f"- output_file: {A['bookSrc']}/{ch['file']}",
        f"- book_src: {A['bookSrc']}",
        f"- skill_dir: {A['skillDir']}",
        f"- form: {A['form']}",
        f"- lang: {A['lang']}",
        f"- brief: {ch.get('brief') or '(see the outline entry for this chapter id)'}",
        "Then return the structured result the template specifies via finish.",
    ])


async def write_one(ch):
    last = None
    for attempt in range(1, MAX + 1):
        r = await agent(
            prompt=writer_prompt(ch),
            schema=WRITER_SCHEMA,
            role=f"write:{ch['id']}#{attempt}",
            type_name="self",
            workspace="inherit",
            model=MODEL,
        )
        if isinstance(r, dict) and r.get("status") == "written":
            return {**r, "attempts": attempt}
        last = r
        msg = f"reported failed: {r.get('notes')}" if isinstance(r, dict) else "errored (null result)"
        log(f"{ch['id']}: attempt {attempt}/{MAX} {msg}")
    return {
        "chapter_id": ch["id"],
        "status": "failed",
        "attempts": MAX,
        "depth_units": 0,
        "terms_defined": [],
        "bridge_used": "none",
        "notes": (last.get("notes") if isinstance(last, dict) else None) or "agent errored on every attempt",
    }


phase("Write")
raw_results = await parallel(A["chapters"], write_one)

results = []
for i, ch in enumerate(A["chapters"]):
    r = raw_results[i] if raw_results and i < len(raw_results) else None
    if isinstance(r, dict) and r.get("status") in ("written", "failed"):
        results.append(r)
    else:
        results.append({
            "chapter_id": ch["id"],
            "status": "failed",
            "attempts": MAX,
            "depth_units": 0,
            "terms_defined": [],
            "bridge_used": "none",
            "notes": "workflow returned empty result",
        })

written = sum(1 for r in results if r["status"] == "written")
failed = len(results) - written
log(f"chapters written: {written}/{len(A['chapters'])} (failed: {failed})")
print(json.dumps({"total": len(A["chapters"]), "written": written, "failed": failed, "results": results}, ensure_ascii=False, indent=2))
