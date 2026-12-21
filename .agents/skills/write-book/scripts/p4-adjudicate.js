export const meta = {
  name: 'write-book-p4-adjudicate',
  description: 'write-book P4: per-finding arbiter recompute, cross-family tiebreak, per-file serialized fixes or quarantine',
  phases: [
    { title: 'Arbitrate', detail: 'closed-book recompute of each verifier finding' },
    { title: 'Resolve', detail: 'cross-family tiebreak and per-file serialized fixes / quarantine' },
  ],
}
// Normative rules: references/adjudication.md. Summary implemented here:
//   arbiter agrees the book is wrong                -> queue fix
//   arbiter disagrees, missing/invalid families     -> quarantine
//   arbiter disagrees, flagged by >=2 families      -> quarantine (no vote)
//   arbiter disagrees, flagged by 1 family          -> tiebreak via a panel CLI
//     whose family is neither the flagging family nor the writer family;
//     book_wrong + confirmed_value -> queue fix ;
//     book_wrong without confirmed_value -> quarantine ;
//     book_correct -> dismissed ; else -> quarantine
// Confirmed fixes targeting the SAME chapter file run sequentially so two fix
// agents never race on one file. Every input finding produces exactly 1 record.
//
// args contract (paths absolute):
//   skillDir         string  — write-book skill directory
//   bookSrc          string  — book source directory
//   arbiterTemplate  string  — references/templates/arbiter.md
//   writerFamily     string  — "openai" | "google" | "anthropic"
//   panelConfig      string? — optional book-local panel.json override
//   findings         array   — [{ file, claim, book_value, verifier_value,
//                                 verifier_explanation, families }]
// returns: { records: [{ file, claim, outcome, arbiter, tiebreak, fix_summary, reason }] }

const SUPPORTED_FAMILIES = ['openai', 'google', 'anthropic']

const A = typeof args === 'string' ? JSON.parse(args) : args
if (!A || !A.skillDir || !A.bookSrc || !A.arbiterTemplate || !A.writerFamily ||
    !Array.isArray(A.findings) || A.findings.length === 0) {
  throw new Error('args must include skillDir, bookSrc, arbiterTemplate, writerFamily, and a non-empty findings array')
}
if (!SUPPORTED_FAMILIES.includes(A.writerFamily)) {
  throw new Error('writerFamily must name an actual supported provider family')
}

const ARBITER_SCHEMA = {
  type: 'object',
  required: ['agrees_with_verifier', 'correct_value', 'confidence', 'reasoning'],
  additionalProperties: false,
  properties: {
    agrees_with_verifier: { type: 'boolean' },
    correct_value: { type: 'string' },
    confidence: { enum: ['high', 'medium', 'low'] },
    reasoning: { type: 'string' },
  },
}

const TIEBREAK_SCHEMA = {
  type: 'object',
  required: ['ran', 'family', 'verdict', 'confirmed_value', 'detail'],
  additionalProperties: false,
  properties: {
    ran: { type: 'boolean' },
    family: { type: 'string' },
    verdict: { enum: ['book_correct', 'book_wrong', 'inconclusive'] },
    confirmed_value: { type: 'string' },
    detail: { type: 'string' },
  },
}

const FIX_SCHEMA = {
  type: 'object',
  required: ['edited', 'summary'],
  additionalProperties: false,
  properties: {
    edited: { type: 'boolean' },
    summary: { type: 'string' },
  },
}

function tiebreakCli(flaggingFamily) {
  const family = SUPPORTED_FAMILIES.find(
    (candidate) => candidate !== flaggingFamily && candidate !== A.writerFamily,
  )
  if (!family) throw new Error('No independent tiebreak family')
  const configNote = A.panelConfig
    ? `Read panel config at ${A.panelConfig}.`
    : 'Read the project write-book.config.json tools_path, then its panel.json.'
  return {
    family,
    how: `${configNote} Use the command whose family is ${family}; do not silently substitute another provider. Pass the prompt as an argument or stdin without shell interpolation, and bound the subprocess to 240 seconds.`,
  }
}

function arbiterPrompt(f) {
  return [
    'You are an adjudication arbiter in the write-book pipeline.',
    `Read and follow EXACTLY this template: ${A.arbiterTemplate}`,
    'Parameters:',
    `- chapter_path: ${A.bookSrc}/${f.file}`,
    `- baseline_path: ${A.bookSrc}/_meta/running-examples.md`,
    `- claim: ${f.claim}`,
    `- verifier_value: ${f.verifier_value}`,
    `- verifier_explanation: ${f.verifier_explanation || '(none given)'}`,
    `- skill_dir: ${A.skillDir}`,
    'Then return the structured result the template specifies.',
  ].join('\n')
}

function tiebreakPrompt(f, cli) {
  return [
    'You are a tiebreak runner in the write-book adjudication pipeline. An',
    'external verifier and an internal arbiter disagree about a claim in a',
    'book chapter. Your job is to obtain ONE independent verdict from a',
    `different model family (${cli.family}) by running its CLI via Bash, then`,
    'report that verdict faithfully. You do NOT judge the claim yourself.',
    `Read ${A.skillDir}/references/pitfalls.md before proceeding.`,
    '',
    `CLI to use: ${cli.how}`,
    '(Compose the prompt text yourself from the material below; mind shell',
    'quoting — writing the prompt to a temp file and passing it cleanly is',
    'fine. If the CLI errors, times out (give it ~240s), or returns no',
    'parseable JSON verdict, report verdict "inconclusive" — a CLI failure is',
    'a tool limitation, never evidence about the claim.)',
    '',
    'The prompt you send it must: quote the claim, the book\'s stated value,',
    'and the challenger value; ask it to recompute closed-book from the',
    'quoted material only; and require a final JSON object with keys:',
    '{"verdict": "book_correct"|"book_wrong"|"inconclusive", "confirmed_value": "<replacement value if book_wrong else empty string>", "reasoning": "<decisive reasoning>"}.',
    '',
    `claim: ${f.claim}`,
    `book value: ${f.book_value || '(as stated in the claim)'}`,
    `challenger (verifier) value: ${f.verifier_value}`,
    '',
    'Return the structured result: ran (did the CLI produce a parseable JSON verdict),',
    `family ("${cli.family}"), verdict, confirmed_value (non-empty string only when verdict is book_wrong and the CLI confirmed the replacement value), detail (the CLI's decisive reasoning or failure reason).`,
  ].join('\n')
}

function fixPrompt(f, replacementValue, reasoning) {
  return [
    'You are a fix agent in the write-book pipeline. An adjudicated verifier',
    'finding was CONFIRMED; apply the correction.',
    `Read ${A.skillDir}/references/pitfalls.md first — rules 4, 5 and 8 apply.`,
    '',
    `chapter: ${A.bookSrc}/${f.file}`,
    `claim (wrong in the book): ${f.claim}`,
    `confirmed correct value: ${replacementValue}`,
    `adjudication reasoning: ${reasoning}`,
    '',
    'Rules:',
    '- Fix the chapter text (value AND any surrounding derivation steps that',
    '  depended on the wrong value).',
    `- FIRST check ${A.bookSrc}/_meta/running-examples.md: if the corrected`,
    '  value contradicts a base number in that baseline, DO NOT edit anything',
    '  — return edited=false with summary "contradicts base-numbers table"',
    '  (that escalation belongs to the main loop, per pitfalls rule 8).',
    '- Touch only this one chapter file. No other files.',
    'Return: edited (boolean), summary (what changed, one line).',
  ].join('\n')
}

// Stage 1: Arbitrate + tiebreak in parallel (read-only; no chapter writes yet).
const decisions = await pipeline(
  A.findings,
  (f) => agent(arbiterPrompt(f), {
    label: `arbiter:${f.file}`,
    phase: 'Arbitrate',
    schema: ARBITER_SCHEMA,
  }),
  async (arbiter, f) => {
    const base = { file: f.file, claim: f.claim, arbiter, tiebreak: null, fix_summary: null }
    if (!arbiter) {
      return { record: { ...base, outcome: 'quarantined', reason: 'arbiter errored' }, pendingFix: null }
    }
    if (arbiter.agrees_with_verifier) {
      return {
        record: base,
        pendingFix: { finding: f, replacementValue: arbiter.correct_value, reasoning: arbiter.reasoning },
      }
    }
    // Arbiter thinks the book is right.
    if (!Array.isArray(f.families) || f.families.length === 0) {
      return { record: { ...base, outcome: 'quarantined', reason: 'missing flagging families — cannot tiebreak' }, pendingFix: null }
    }
    const rawFamilies = [...new Set(f.families)]
    if (rawFamilies.some((fam) => !SUPPORTED_FAMILIES.includes(fam))) {
      return { record: { ...base, outcome: 'quarantined', reason: `invalid flagging family in ${JSON.stringify(rawFamilies)}` }, pendingFix: null }
    }
    if (rawFamilies.length >= 2) {
      return { record: { ...base, outcome: 'quarantined', reason: 'arbiter disagrees with >=2 independent families — no mechanical vote' }, pendingFix: null }
    }
    const cli = tiebreakCli(rawFamilies[0])
    const tb = await agent(tiebreakPrompt(f, cli), {
      label: `tiebreak:${f.file}`, phase: 'Resolve', schema: TIEBREAK_SCHEMA,
    })
    if (!tb || !tb.ran || tb.family !== cli.family || !['book_correct', 'book_wrong'].includes(tb.verdict)) {
      return { record: { ...base, tiebreak: tb || null, outcome: 'quarantined', reason: 'tiebreak inconclusive or CLI failure' }, pendingFix: null }
    }
    if (tb.verdict === 'book_wrong') {
      const confirmed = typeof tb.confirmed_value === 'string' ? tb.confirmed_value.trim() : ''
      if (!confirmed) {
        return { record: { ...base, tiebreak: tb, outcome: 'quarantined', reason: 'tiebreak marked book_wrong without confirming replacement value' }, pendingFix: null }
      }
      return {
        record: { ...base, tiebreak: tb },
        pendingFix: { finding: f, replacementValue: confirmed, reasoning: tb.detail },
      }
    }
    return {
      record: { ...base, tiebreak: tb, outcome: 'dismissed', reason: 'arbiter + cross-family tiebreaker both find the book correct' },
      pendingFix: null,
    }
  },
)

// Stage 2: Apply confirmed fixes sequentially per chapter file to prevent write races.
const records = new Array(A.findings.length)
const fixesByFile = new Map()
for (let i = 0; i < A.findings.length; i++) {
  const d = decisions && decisions[i]
  if (!d || !d.record) {
    const f = A.findings[i]
    records[i] = { file: f.file, claim: f.claim, arbiter: null, tiebreak: null, fix_summary: null, outcome: 'quarantined', reason: 'pipeline returned empty decision' }
    continue
  }
  if (!d.pendingFix) {
    records[i] = d.record
  } else {
    const key = d.pendingFix.finding.file
    if (!fixesByFile.has(key)) fixesByFile.set(key, [])
    fixesByFile.get(key).push({ index: i, record: d.record, fix: d.pendingFix })
  }
}

await Promise.all(
  Array.from(fixesByFile.values()).map(async (queue) => {
    for (const item of queue) {
      const res = await agent(
        fixPrompt(item.fix.finding, item.fix.replacementValue, item.fix.reasoning),
        { label: `fix:${item.fix.finding.file}`, phase: 'Resolve', schema: FIX_SCHEMA },
      )
      if (res && res.edited) {
        records[item.index] = { ...item.record, outcome: 'fixed', fix_summary: res.summary, reason: 'confirmed and fixed' }
      } else {
        records[item.index] = { ...item.record, outcome: 'quarantined', reason: (res && res.summary) || 'fix agent errored' }
      }
    }
  }),
)

const tally = {}
for (const r of records) tally[r.outcome] = (tally[r.outcome] || 0) + 1
log(`adjudication outcomes: ${JSON.stringify(tally)}`)
return { records }
