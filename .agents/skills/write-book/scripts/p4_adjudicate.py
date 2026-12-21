"""write-book P4 (Antigravity run_workflow): per-finding arbiter recompute, cross-family tiebreak, per-file serialized fixes or quarantine.

Normative rules: references/adjudication.md.

Args contract (all paths absolute):
  skillDir         str   — write-book skill directory
  bookSrc          str   — book source directory
  arbiterTemplate  str   — references/templates/arbiter.md
  writerFamily     str   — "openai" | "google" | "anthropic"
  panelConfig      str?  — optional book-local panel.json override
  findings         list  — [{ file, claim, book_value, verifier_value, verifier_explanation, families }]
  model            str?  — default "inherit"

Output (printed as JSON):
  { records: [{ file, claim, outcome, arbiter, tiebreak, fix_summary, reason }] }
"""
import json

SUPPORTED_FAMILIES = ("openai", "google", "anthropic")

A = json.loads(args) if isinstance(args, str) else args
if (
    not isinstance(A, dict)
    or not all(A.get(k) for k in ("skillDir", "bookSrc", "arbiterTemplate", "writerFamily"))
    or not isinstance(A.get("findings"), list)
    or len(A["findings"]) == 0
):
    raise ValueError("args must include skillDir, bookSrc, arbiterTemplate, writerFamily, and a non-empty findings array")
if A["writerFamily"] not in SUPPORTED_FAMILIES:
    raise ValueError("writerFamily must name an actual supported provider family")

MODEL = A.get("model") or "inherit"

ARBITER_SCHEMA = {
    "type": "object",
    "required": ["agrees_with_verifier", "correct_value", "confidence", "reasoning"],
    "additionalProperties": False,
    "properties": {
        "agrees_with_verifier": {"type": "boolean"},
        "correct_value": {"type": "string"},
        "confidence": {"enum": ["high", "medium", "low"]},
        "reasoning": {"type": "string"},
    },
}

TIEBREAK_SCHEMA = {
    "type": "object",
    "required": ["ran", "family", "verdict", "confirmed_value", "detail"],
    "additionalProperties": False,
    "properties": {
        "ran": {"type": "boolean"},
        "family": {"type": "string"},
        "verdict": {"enum": ["book_correct", "book_wrong", "inconclusive"]},
        "confirmed_value": {"type": "string"},
        "detail": {"type": "string"},
    },
}

FIX_SCHEMA = {
    "type": "object",
    "required": ["edited", "summary"],
    "additionalProperties": False,
    "properties": {
        "edited": {"type": "boolean"},
        "summary": {"type": "string"},
    },
}


def tiebreak_cli(flagging_family):
    family = next(
        (c for c in SUPPORTED_FAMILIES if c != flagging_family and c != A["writerFamily"]),
        None,
    )
    if not family:
        raise ValueError("No independent tiebreak family")
    config_note = (
        f"Read panel config at {A['panelConfig']}."
        if A.get("panelConfig")
        else "Read the project write-book.config.json tools_path, then its panel.json."
    )
    return {
        "family": family,
        "how": f"{config_note} Use the command whose family is {family}; do not silently substitute another provider. Pass the prompt as an argument or stdin without shell interpolation, and bound the subprocess to 240 seconds.",
    }


def arbiter_prompt(f):
    return "\n".join([
        "You are an adjudication arbiter in the write-book pipeline.",
        f"Read and follow EXACTLY this template: {A['arbiterTemplate']}",
        "Parameters:",
        f"- chapter_path: {A['bookSrc']}/{f['file']}",
        f"- baseline_path: {A['bookSrc']}/_meta/running-examples.md",
        f"- claim: {f['claim']}",
        f"- verifier_value: {f['verifier_value']}",
        f"- verifier_explanation: {f.get('verifier_explanation') or '(none given)'}",
        f"- skill_dir: {A['skillDir']}",
        "Then return the structured result the template specifies via finish.",
    ])


def tiebreak_prompt(f, cli):
    return "\n".join([
        "You are a tiebreak runner in the write-book adjudication pipeline. An",
        "external verifier and an internal arbiter disagree about a claim in a",
        "book chapter. Your job is to obtain ONE independent verdict from a",
        f"different model family ({cli['family']}) by running its CLI via Bash, then",
        "report that verdict faithfully. You do NOT judge the claim yourself.",
        f"Read {A['skillDir']}/references/pitfalls.md before proceeding.",
        "",
        f"CLI to use: {cli['how']}",
        "(Compose the prompt text yourself from the material below; mind shell",
        "quoting — writing the prompt to a temp file and passing it cleanly is",
        "fine. If the CLI errors, times out (give it ~240s), or returns no",
        'parseable JSON verdict, report verdict "inconclusive" — a CLI failure is',
        "a tool limitation, never evidence about the claim.)",
        "",
        "The prompt you send it must: quote the claim, the book's stated value,",
        "and the challenger value; ask it to recompute closed-book from the",
        "quoted material only; and require a final JSON object with keys:",
        '{"verdict": "book_correct"|"book_wrong"|"inconclusive", "confirmed_value": "<replacement value if book_wrong else empty string>", "reasoning": "<decisive reasoning>"}.',
        "",
        f"claim: {f['claim']}",
        f"book value: {f.get('book_value') or '(as stated in the claim)'}",
        f"challenger (verifier) value: {f['verifier_value']}",
        "",
        "Return the structured result via finish: ran (did the CLI produce a parseable JSON verdict),",
        f'family ("{cli["family"]}"), verdict, confirmed_value (non-empty string only when verdict is book_wrong and the CLI confirmed the replacement value), detail (the CLI\'s decisive reasoning or failure reason).',
    ])


def fix_prompt(f, replacement_value, reasoning):
    return "\n".join([
        "You are a fix agent in the write-book pipeline. An adjudicated verifier",
        "finding was CONFIRMED; apply the correction.",
        f"Read {A['skillDir']}/references/pitfalls.md first — rules 4, 5 and 8 apply.",
        "",
        f"chapter: {A['bookSrc']}/{f['file']}",
        f"claim (wrong in the book): {f['claim']}",
        f"confirmed correct value: {replacement_value}",
        f"adjudication reasoning: {reasoning}",
        "",
        "Rules:",
        "- Fix the chapter text (value AND any surrounding derivation steps that",
        "  depended on the wrong value).",
        f"- FIRST check {A['bookSrc']}/_meta/running-examples.md: if the corrected",
        "  value contradicts a base number in that baseline, DO NOT edit anything",
        '  — return edited=false with summary "contradicts base-numbers table"',
        "  (that escalation belongs to the main loop, per pitfalls rule 8).",
        "- Touch only this one chapter file. No other files.",
        "Return via finish: edited (boolean), summary (what changed, one line).",
    ])


async def arbitrate_one(f):
    arbiter = await agent(
        prompt=arbiter_prompt(f),
        schema=ARBITER_SCHEMA,
        role=f"arbiter:{f['file']}",
        type_name="self",
        workspace="inherit",
        model=MODEL,
    )
    base = {"file": f["file"], "claim": f["claim"], "arbiter": arbiter, "tiebreak": None, "fix_summary": None}
    if not isinstance(arbiter, dict):
        return {"record": {**base, "outcome": "quarantined", "reason": "arbiter errored"}, "pending_fix": None}
    if arbiter.get("agrees_with_verifier"):
        return {
            "record": base,
            "pending_fix": {"finding": f, "replacement_value": arbiter["correct_value"], "reasoning": arbiter["reasoning"]},
        }
    fams = f.get("families")
    if not isinstance(fams, list) or len(fams) == 0:
        return {"record": {**base, "outcome": "quarantined", "reason": "missing flagging families — cannot tiebreak"}, "pending_fix": None}
    unique_fams = list(dict.fromkeys(fams))
    if any(fam not in SUPPORTED_FAMILIES for fam in unique_fams):
        return {"record": {**base, "outcome": "quarantined", "reason": f"invalid flagging family in {json.dumps(unique_fams)}"}, "pending_fix": None}
    if len(unique_fams) >= 2:
        return {"record": {**base, "outcome": "quarantined", "reason": "arbiter disagrees with >=2 independent families — no mechanical vote"}, "pending_fix": None}
    cli = tiebreak_cli(unique_fams[0])
    tb = await agent(
        prompt=tiebreak_prompt(f, cli),
        schema=TIEBREAK_SCHEMA,
        role=f"tiebreak:{f['file']}",
        type_name="self",
        workspace="inherit",
        model=MODEL,
    )
    if (
        not isinstance(tb, dict)
        or not tb.get("ran")
        or tb.get("family") != cli["family"]
        or tb.get("verdict") not in ("book_correct", "book_wrong")
    ):
        return {"record": {**base, "tiebreak": tb if isinstance(tb, dict) else None, "outcome": "quarantined", "reason": "tiebreak inconclusive or CLI failure"}, "pending_fix": None}
    if tb["verdict"] == "book_wrong":
        confirmed = (tb.get("confirmed_value") or "").strip() if isinstance(tb.get("confirmed_value"), str) else ""
        if not confirmed:
            return {"record": {**base, "tiebreak": tb, "outcome": "quarantined", "reason": "tiebreak marked book_wrong without confirming replacement value"}, "pending_fix": None}
        return {
            "record": {**base, "tiebreak": tb},
            "pending_fix": {"finding": f, "replacement_value": confirmed, "reasoning": tb["detail"]},
        }
    return {
        "record": {**base, "tiebreak": tb, "outcome": "dismissed", "reason": "arbiter + cross-family tiebreaker both find the book correct"},
        "pending_fix": None,
    }


phase("Arbitrate")
decisions = await parallel(A["findings"], arbitrate_one)

records = [None] * len(A["findings"])
fixes_by_file = {}
for idx, f in enumerate(A["findings"]):
    d = decisions[idx] if decisions and idx < len(decisions) else None
    if not isinstance(d, dict) or not isinstance(d.get("record"), dict):
        records[idx] = {
            "file": f["file"],
            "claim": f["claim"],
            "arbiter": None,
            "tiebreak": None,
            "fix_summary": None,
            "outcome": "quarantined",
            "reason": "pipeline returned empty decision",
        }
        continue
    if not d.get("pending_fix"):
        records[idx] = d["record"]
    else:
        key = d["pending_fix"]["finding"]["file"]
        fixes_by_file.setdefault(key, []).append((idx, d["record"], d["pending_fix"]))


async def apply_file_queue(queue):
    out = []
    for idx, rec, fix in queue:
        res = await agent(
            prompt=fix_prompt(fix["finding"], fix["replacement_value"], fix["reasoning"]),
            schema=FIX_SCHEMA,
            role=f"fix:{fix['finding']['file']}",
            type_name="self",
            workspace="inherit",
            model=MODEL,
        )
        if isinstance(res, dict) and res.get("edited"):
            out.append((idx, {**rec, "outcome": "fixed", "fix_summary": res["summary"], "reason": "confirmed and fixed"}))
        else:
            reason = (res.get("summary") if isinstance(res, dict) else None) or "fix agent errored"
            out.append((idx, {**rec, "outcome": "quarantined", "reason": reason}))
    return out


phase("Resolve")
if fixes_by_file:
    file_results = await parallel(list(fixes_by_file.values()), apply_file_queue)
    for group in file_results:
        for idx, rec in group:
            records[idx] = rec

tally = {}
for r in records:
    tally[r["outcome"]] = tally.get(r["outcome"], 0) + 1
log(f"adjudication outcomes: {json.dumps(tally)}")
print(json.dumps({"records": records}, ensure_ascii=False, indent=2))
