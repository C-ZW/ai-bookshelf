// Exercise all three JS Workflow scripts without dispatching agents or model calls.
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'

const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor

async function loadScript(relPath, argNames) {
  const source = await readFile(new URL(relPath, import.meta.url), 'utf8')
  return new AsyncFunction(...argNames, source.replace('export const meta', 'const meta'))
}

const p2Exec = await loadScript('../../../.agents/skills/write-book/scripts/p2-write-chapters.js', ['args', 'pipeline', 'agent', 'phase', 'log'])
const p4Exec = await loadScript('../../../.agents/skills/write-book/scripts/p4-adjudicate.js', ['args', 'pipeline', 'agent', 'log'])
const p45Exec = await loadScript('../../../.agents/skills/write-book/scripts/p4_5-teach-test.js', ['args', 'pipeline', 'agent', 'log'])

const families = ['openai', 'google', 'anthropic']
const runPipeline = async (items, first, second) => Promise.all(items.map(async (item) => (second ? second(await first(item), item) : first(item))))

// 1. p4-adjudicate.js: 9 writer/flagger combinations + wrong family quarantine + panelConfig forwarding
async function runP4Combo(writer, flagger, wrongFamily = false) {
  let chosen
  let sawPanelConfig = false
  const agent = async (prompt, options) => {
    if (options.label.startsWith('arbiter:')) {
      return { agrees_with_verifier: false, correct_value: '4', confidence: 'high', reasoning: 'Direct addition' }
    }
    chosen = prompt.match(/family \((\w+)\)/)[1]
    sawPanelConfig = prompt.includes('/custom/panel.json')
    return { ran: true, family: wrongFamily ? writer : chosen, verdict: 'book_correct', confirmed_value: '', detail: 'Independent addition' }
  }
  const result = await p4Exec(
    { skillDir: '/skill', bookSrc: '/book', arbiterTemplate: '/arbiter', writerFamily: writer, panelConfig: '/custom/panel.json', findings: [{ file: 'ch01.md', claim: '2+2=4', verifier_value: '5', families: [flagger] }] },
    runPipeline,
    agent,
    () => {},
  )
  assert.notEqual(chosen, writer)
  assert.notEqual(chosen, flagger)
  assert.equal(sawPanelConfig, true)
  assert.equal(result.records[0].outcome, wrongFamily ? 'quarantined' : 'dismissed')
}

for (const writer of families) {
  for (const flagger of families) await runP4Combo(writer, flagger)
}
await runP4Combo('openai', 'google', true)

// 2. p4-adjudicate.js: missing/invalid families, unconfirmed book_wrong, and per-file fix serialization
{
  const fixEvents = []
  const agent = async (prompt, options) => {
    if (options.label.startsWith('arbiter:')) {
      if (prompt.includes('AGREE')) return { agrees_with_verifier: true, correct_value: '42', confidence: 'high', reasoning: 'ok' }
      return { agrees_with_verifier: false, correct_value: '4', confidence: 'high', reasoning: 'disagree' }
    }
    if (options.label.startsWith('tiebreak:')) {
      const fam = prompt.match(/family \((\w+)\)/)[1]
      return { ran: true, family: fam, verdict: 'book_wrong', confirmed_value: '', detail: 'wrong but unconfirmed' }
    }
    fixEvents.push('start')
    await new Promise((r) => setTimeout(r, 10))
    fixEvents.push('end')
    return { edited: true, summary: 'fixed' }
  }
  const res = await p4Exec(
    {
      skillDir: '/s',
      bookSrc: '/b',
      arbiterTemplate: '/a',
      writerFamily: 'google',
      findings: [
        { file: 'ch01.md', claim: 'AGREE1', verifier_value: '42', families: ['openai'] },
        { file: 'ch01.md', claim: 'AGREE2', verifier_value: '42', families: ['openai'] },
        { file: 'ch02.md', claim: 'EMPTY_FAM', verifier_value: '5', families: [] },
        { file: 'ch03.md', claim: 'BAD_FAM', verifier_value: '5', families: ['bogus'] },
        { file: 'ch04.md', claim: 'UNCONFIRMED', verifier_value: '5', families: ['openai'] },
      ],
    },
    runPipeline,
    agent,
    () => {},
  )
  assert.deepEqual(res.records.map((r) => r.outcome), ['fixed', 'fixed', 'quarantined', 'quarantined', 'quarantined'])
  assert.deepEqual(fixEvents, ['start', 'end', 'start', 'end'])
}

// 3. p2-write-chapters.js: maxAttempts cap + retry
{
  await assert.rejects(
    () => p2Exec({ skillDir: '/s', bookSrc: '/b', lang: 'zh-TW', form: 'narrative', templatePath: '/t', chapters: [{ id: 'ch01', file: 'ch01.md', brief: 'b' }], maxAttempts: 4 }, runPipeline, async () => null, () => {}, () => {}),
    /maxAttempts/,
  )
  let tries = 0
  const res = await p2Exec(
    { skillDir: '/s', bookSrc: '/b', lang: 'zh-TW', form: 'narrative', templatePath: '/t', chapters: [{ id: 'ch01', file: 'ch01.md', brief: 'b' }], maxAttempts: 2 },
    runPipeline,
    async () => (++tries === 1 ? null : { chapter_id: 'ch01', status: 'written', depth_units: 3000, terms_defined: [], bridge_used: 'none', notes: 'ok' }),
    () => {},
    () => {},
  )
  assert.equal(res.written, 1)
  assert.equal(res.results[0].attempts, 2)
}

// 4. p4_5-teach-test.js: error vs failed vs passed distinction
{
  const models = []
  const res = await p45Exec(
    {
      skillDir: '/s',
      bookSrc: '/b',
      templatePath: '/t',
      chapters: [
        { id: 'ch01', file: 'ch01.md', goal: 'g1' },
        { id: 'ch02', file: 'ch02.md', goal: 'g2' },
        { id: 'ch03', file: 'ch03.md', goal: 'g3' },
      ],
    },
    runPipeline,
    async (prompt, options) => {
      if (options.label.startsWith('gen:')) return { problem: 'p', expected_approach: 'a', pass_criteria: 'c' }
      if (options.label.startsWith('solve:')) {
        models.push(options.model)
        if (options.label === 'solve:ch02') return null
        return { solution: 's', used_chapter_method: true, stuck_points: [] }
      }
      return { passed: options.label === 'judge:ch01', gaps: options.label === 'judge:ch01' ? [] : ['gap'], reason: 'r' }
    },
    () => {},
  )
  assert.equal(res.solver_model, 'haiku')
  assert.deepEqual(models, ['haiku', 'haiku', 'haiku'])
  assert.deepEqual(res.results.map((r) => r.status), ['passed', 'error', 'failed'])
}

console.log('PASS: JS workflows (p2, p4, p4_5) contract, serialization, quarantine, and 9 family selections')
