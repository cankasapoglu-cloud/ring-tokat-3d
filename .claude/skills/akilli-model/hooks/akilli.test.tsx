import { expect, test } from 'claude-code/testing'

const stubs = (on: any, label: string, withSubmit = true) => {
  on('command.register', (_: unknown, e: { name: string }) => ({ value: { command: e.name } }))
  on('session.start', (_: unknown, e: { cwd: string }) => ({ cwd: e.cwd }))
  on('session.usage', () => ({ value: { startedAt: 0, context: {}, rateLimits: [{ kind: 'five_hour', percentUsed: 42 }] } }))
  on('model.classify', () => ({ value: label }))
  on('model.complete', () => ({ value: { isAnswered: true, text: label, model: 'haiku', usage: {} } }))
  if (withSubmit) on('prompt.submit', (_: unknown, e: { text: string }) => ({ text: e.text }))
}

for (const [label, model] of [['basit', 'haiku'], ['orta', 'sonnet'], ['zor', 'opus']] as const) {
  test(`${label} iş ${model} modeline gider`, async ($, on) => {
    stubs(on, label)
    let sent = ''
    on('turn.step', async function* (_: unknown, e: any): any {
      sent = e.model
      return { turnId: e.turnId, index: e.index, answer: '', toolUses: [] }
    })
    await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
    await $.prompt.submit({ text: 'merhaba' } as any)
    for await (const _ of $.turn.step({ turnId: 't', index: 0, model: 'opus', messageCount: 1 })) {
    }
    expect(sent).toBe(model)
  })
}

test('!haiku ile elle seçim, önek silinir', async ($, on) => {
  stubs(on, 'zor', false)
  let sent = ''
  let text = ''
  on('prompt.submit', (_: unknown, e: { text: string }) => ((text = e.text), { text: e.text }))
  on('turn.step', async function* (_: unknown, e: any): any {
    sent = e.model
    return { turnId: e.turnId, index: e.index, answer: '', toolUses: [] }
  })
  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  await $.prompt.submit({ text: '!haiku README özetle' } as any)
  for await (const _ of $.turn.step({ turnId: 't', index: 0, model: 'opus', messageCount: 1 })) {
  }
  expect(text).toBe('README özetle')
  expect(sent).toBe('haiku')
})
