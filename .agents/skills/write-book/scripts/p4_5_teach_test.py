"""write-book P4.5 (Antigravity run_workflow): per-chapter teach-test — weak solver reads only the chapter, judge grades whether the chapter taught.

Normative spec: references/phases.md §P4.5; roles: templates/teach-test.md.

Args contract (all paths absolute):
  skillDir      str   — write-book skill directory
  bookSrc       str   — book source directory
  templatePath  str   — references/templates/teach-test.md
  chapters      list  — [{ id, file, goal }] (`file` relative to bookSrc)
  solverModel   str?  — default "flash_lite" (weak BY DESIGN; must be non-empty)
  model         str?  — default "inherit" (for generator and judge)

Output (printed as JSON):
  { total, passed, failed, errored, solver_model, results: [{ id, status, passed, gaps, reason, stuck_points, problem }] }
"""
import json

A = json.loads(args) if isinstance(args, str) else args
if (
    not isinstance(A, dict)
    or not all(A.get(k) for k in ("skillDir", "bookSrc", "templatePath"))
    or not isinstance(A.get("chapters"), list)
    or len(A["chapters"]) == 0
):
    raise ValueError("args must include skillDir, bookSrc, templatePath, and a non-empty chapters array")

SOLVER_MODEL = str(A.get("solverModel", "flash_lite")).strip()
if not SOLVER_MODEL:
    raise ValueError("solverModel must be a non-empty model identifier")
MODEL = A.get("model") or "inherit"

GEN_SCHEMA = {
    "type": "object",
    "required": ["problem", "expected_approach", "pass_criteria"],
    "additionalProperties": False,
    "properties": {
        "problem": {"type": "string"},
        "expected_approach": {"type": "string"},
        "pass_criteria": {"type": "string"},
    },
}
SOLVE_SCHEMA = {
    "type": "object",
    "required": ["solution", "used_chapter_method", "stuck_points"],
    "additionalProperties": False,
    "properties": {
        "solution": {"type": "string"},
        "used_chapter_method": {"type": "boolean"},
        "stuck_points": {"type": "array", "items": {"type": "string"}},
    },
}
JUDGE_SCHEMA = {
    "type": "object",
    "required": ["passed", "gaps", "reason"],
    "additionalProperties": False,
    "properties": {
        "passed": {"type": "boolean"},
        "gaps": {"type": "array", "items": {"type": "string"}},
        "reason": {"type": "string"},
    },
}


def gen_prompt(ch):
    return "\n".join([
        "You are the teach-test GENERATOR.",
        f"Read {A['templatePath']} and follow its §Generator section exactly.",
        "Parameters:",
        f"- chapter_path: {A['bookSrc']}/{ch['file']}",
        f"- chapter_goal: {ch['goal']}",
        f"- baseline_path: {A['bookSrc']}/_meta/running-examples.md",
        f"- skill_dir: {A['skillDir']}",
        "Return the structured result via finish.",
    ])


def solve_prompt(ch, gen):
    return "\n".join([
        "You are the teach-test SOLVER (a learner).",
        f"Read {A['templatePath']} and follow its §Solver section exactly.",
        "Parameters:",
        f"- chapter_path: {A['bookSrc']}/{ch['file']}",
        f"- problem: {gen['problem']}",
        "Return the structured result via finish.",
    ])


def judge_prompt(ch, gen, sol):
    return "\n".join([
        "You are the teach-test JUDGE.",
        f"Read {A['templatePath']} and follow its §Judge section exactly.",
        "Parameters:",
        f"- chapter_path: {A['bookSrc']}/{ch['file']}",
        f"- problem: {gen['problem']}",
        f"- expected_approach: {gen['expected_approach']}",
        f"- pass_criteria: {gen['pass_criteria']}",
        f"- solver_output: {json.dumps(sol, ensure_ascii=False)}",
        "Return the structured result via finish.",
    ])


async def test_one(ch):
    gen = await agent(
        prompt=gen_prompt(ch),
        schema=GEN_SCHEMA,
        role=f"gen:{ch['id']}",
        type_name="self",
        workspace="inherit",
        model=MODEL,
    )
    if not isinstance(gen, dict):
        return {"id": ch["id"], "status": "error", "passed": False, "gaps": [], "reason": "generator errored", "stuck_points": [], "problem": None}
    sol = await agent(
        prompt=solve_prompt(ch, gen),
        schema=SOLVE_SCHEMA,
        role=f"solve:{ch['id']}",
        type_name="self",
        workspace="inherit",
        model=SOLVER_MODEL,
    )
    if not isinstance(sol, dict):
        return {"id": ch["id"], "status": "error", "passed": False, "gaps": [], "reason": "solver errored", "stuck_points": [], "problem": gen["problem"]}
    verdict = await agent(
        prompt=judge_prompt(ch, gen, sol),
        schema=JUDGE_SCHEMA,
        role=f"judge:{ch['id']}",
        type_name="self",
        workspace="inherit",
        model=MODEL,
    )
    if not isinstance(verdict, dict):
        return {"id": ch["id"], "status": "error", "passed": False, "gaps": [], "reason": "judge errored", "stuck_points": sol["stuck_points"], "problem": gen["problem"]}
    return {
        "id": ch["id"],
        "status": "passed" if verdict["passed"] else "failed",
        "passed": verdict["passed"],
        "gaps": verdict["gaps"],
        "reason": verdict["reason"],
        "stuck_points": sol["stuck_points"],
        "problem": gen["problem"],
    }


phase("Teach-Test")
raw_results = await parallel(A["chapters"], test_one)

results = []
for i, ch in enumerate(A["chapters"]):
    r = raw_results[i] if raw_results and i < len(raw_results) else None
    if isinstance(r, dict) and r.get("status") in ("passed", "failed", "error"):
        results.append(r)
    else:
        results.append({"id": ch["id"], "status": "error", "passed": False, "gaps": [], "reason": "workflow returned empty result", "stuck_points": [], "problem": None})

passed = sum(1 for r in results if r["status"] == "passed")
failed = sum(1 for r in results if r["status"] == "failed")
errored = sum(1 for r in results if r["status"] == "error")
log(f"teach-test ({SOLVER_MODEL}): passed={passed}, failed={failed}, errored={errored} / {len(A['chapters'])}")
print(json.dumps({"total": len(A["chapters"]), "passed": passed, "failed": failed, "errored": errored, "solver_model": SOLVER_MODEL, "results": results}, ensure_ascii=False, indent=2))
