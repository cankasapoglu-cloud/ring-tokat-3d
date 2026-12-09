import { expect, test } from 'claude-code/testing'

const PANE = {
  plugin: 'panelim',
  component: 'Pane',
  requestId: 'panelim',
  props: {
    title: 'Panelim',
    isFocused: false,
    bodyColumns: 50,
    placement: 'dock',
    scroll: { offset: 0, bodyRows: 30 },
    view: {},
  },
} as const

test('/yap panele iş ekler, panel gösterir', async ($, on) => {
  on('command.register', (_, e) => ({ value: { command: e.name } }))
  on('tool.register', (_, e) => ({ value: { tool: `mcp__panelim__${e.name}` } }))
  on('ui.open', () => ({ value: { isPlaced: true } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('store.get', () => ({ value: undefined }))
  on('store.set', () => ({ value: { isSet: true, version: 1 } }))
  on('clock.now', () => ({ value: 1000 }))

  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  const r = await $.command.run({ command: 'yap', args: 'Faturayı öde' } as any)
  expect(r.text).toContain('Faturayı öde')

  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ ...PANE, surface })
    expect((await ui.find({ type: 'Text', text: /Faturayı öde/ }))?.text).toBe('Faturayı öde')
    expect((await ui.find({ type: 'Text', text: /Yapılacaklar/ }))?.text).toContain('(1)')
    await ui.unmount()
  }
})
