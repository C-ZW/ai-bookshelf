# Adjudication protocol (P4)

Rules for resolving Tier-2 verifier findings (every ❌ `incorrect`, every ⚠️
`imprecise`). Implemented by `scripts/p4-adjudicate.js` (Claude Code) and
`scripts/p4_adjudicate.py` (Antigravity); this file is the normative spec.
Core principle: **the executor's (or any single agent's) own recomputation is
never the final authority for dismissing a finding.**

Findings must be grouped **per claim** before adjudication: two panelists
flagging *different* claims in the same chapter can trigger a chapter-level
FAIL, but each claim's `families` list records only the distinct families
that flagged *that specific claim*.

## Per-finding flow

1. **Arbiter** (session model; `templates/arbiter.md`) recomputes the claim
   closed-book from the chapter + `_meta/running-examples.md` baseline. No
   browsing. Output:
   `{agrees_with_verifier, correct_value, confidence, reasoning}`.

2. **Arbiter agrees** the book is wrong → queue a confirmed fix for that
   chapter file (`correct_value` from arbiter).
   If the value contradicts a base number in `_meta/running-examples.md`,
   the fix agent must NOT edit the chapter — it returns `edited=false` and
   escalates to the main loop to edit `outline.md` first and regenerate
   copies (pitfalls rule 8).

3. **Arbiter disagrees** (thinks the book is right) → never dismiss on that
   alone:
   - Missing, empty, or invalid `families` → immediate `quarantined` (never
     fall through to tiebreak).
   - Flagged by **≥2 distinct families**: a lone arbiter never mechanically
     overrules two independent families. Outcome: `quarantined` + escalation
     entry. No vote.
   - Flagged by **1 family**: run a **tiebreaker** — an agent that wraps ONE
     panel CLI via Bash whose family is **neither the flagging family nor
     the writer family** (using the same effective `panelConfig` as
     `verify_book.py`):

     | `writerFamily` | Single flagger → Tiebreaker |
     |---|---|
     | `anthropic` | `openai` → `google`; `google` → `openai` |
     | `openai` | `anthropic` → `google`; `google` → `anthropic` |
     | `google` | `openai` → `anthropic`; `anthropic` → `openai` |

     *(Why reusing the other non-writer panelist is valid: omitting a claim
     during whole-chapter verification is NOT an endorsement of that claim.
     Sending a claim-specific closed-book prompt obtains an explicit verdict
     on that claim — provided the same family is never counted as two
     independent votes.)*

     The tiebreak CLI prompt must quote the claim, the book's stated value,
     and the verifier's proposed value; ask it to recompute closed-book;
     and require a final **JSON object**:
     `{"verdict": "book_correct" | "book_wrong" | "inconclusive", "confirmed_value": "<replacement value when book_wrong, else empty>", "reasoning": "<decisive reasoning>"}`.

     - Tiebreaker: `book_wrong` AND non-empty `confirmed_value` → queue a
       confirmed fix using `confirmed_value` → `fixed`.
     - Tiebreaker: `book_wrong` WITHOUT a confirmed replacement value →
       `quarantined` (knowing the book is wrong does not prove the verifier's
       proposed value is right).
     - Tiebreaker: `book_correct` → `dismissed` (tiebreak record attached).
     - Tiebreaker: `inconclusive` / CLI failure / mismatched family →
       `quarantined`.

4. **Per-file fix serialization:** arbitration and tiebreaking run in
   parallel across findings, but confirmed fixes targeting the **same chapter
   file** MUST be applied **sequentially per file** (never concurrently by
   two sibling fix agents racing on one file).

5. **Logging** — every input finding MUST produce exactly one record (no
   silent dropping) and append one block to `_meta/verify-log.md` (written
   by the main loop from the script's returned records):

   ```
   ## [<date>] <chapter-file> — <outcome>
   claim: <claim>
   book value: <…>  verifier value: <…>  flagging families: <…>
   arbiter: agrees=<bool> conf=<…> — <one-line reasoning>
   tiebreak: <family>/<verdict> | n/a
   action: <edit summary | dismissed-with-concurrence | quarantined+escalated>
   ```

   A `dismissed` record MUST carry the tiebreaker's concurrence; a lone
   arbiter dismissal is invalid by construction.

6. **Rounds:** after fixes, re-verify the touched chapters
   (`--no-cache --chapters <fixed>`). At most **2 adjudication rounds**; then
   halt with the quarantine report. Non-interactive runs: "escalate" = exit
   with the report (claim, all verdicts, sources per finding).

7. **INCONCLUSIVE chapters & channel independence:** a panelist erroring or
   timing out is a tool matter, out of scope for adjudication: retry the
   failed chapters **without `--no-cache`** (`verify_book.py` caches only
   successful responses, so omitting `--no-cache` avoids re-running healthy
   providers and burning quota). Note that model-family independence is
   distinct from CLI-channel independence: if two families share a CLI
   binary (e.g. `agy`), a single CLI/auth/quota outage can degrade both —
   use a book-local `--panel-config` override (and pass the same
   `panelConfig` to adjudication) after smoke-testing it.

8. **Source independence** (for facts, as opposed to derivations): distinct
   primary sources, not distinct models — two families citing one URL = one
   source. A major correction to the fact baseline needs two independent
   sources; single-source corrections are quarantined and escalated.
