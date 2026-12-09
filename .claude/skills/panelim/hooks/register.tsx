import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Inbox, Todo } from '../types'

// Mod 3: sohbetin yanında kendi panelin. Yapılacaklar ve cevaplaman gereken
// mesajlar; oturumlar arası $.store ile saklanır.
const PANE = 'panelim'
const todos = atom({ plugin: 'panelim', key: 'todos' } as const, [], { shape: 'todos-1' })
const inbox = atom({ plugin: 'panelim', key: 'inbox' } as const, [], { shape: 'inbox-1' })

const PEER_KINDS = new Set(['peer', 'peer-send-message', 'channel', 'projects-relay'])

let seq = 0

async function newId($: EngineInterface): Promise<string> {
  return `${await $.clock.now()}-${seq++}`
}

async function saveTodos($: EngineInterface, fn: (l: Todo[]) => Todo[]): Promise<void> {
  const next = await update($, todos, l => fn([...l]).slice(-100))
  await $.store.set('todos', next)
}

async function saveInbox($: EngineInterface, fn: (l: Inbox[]) => Inbox[]): Promise<void> {
  const next = await update($, inbox, l => fn([...l]).slice(-50))
  await $.store.set('inbox', next)
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const storedTodos = (await $.store.get('todos')) as Todo[] | undefined
    const storedInbox = (await $.store.get('inbox')) as Inbox[] | undefined
    if (Array.isArray(storedTodos)) await update($, todos, () => storedTodos)
    if (Array.isArray(storedInbox)) await update($, inbox, () => storedInbox)

    await $.command.register({ name: 'panel', description: 'Panelimi aç (yapılacaklar + mesajlar)' })
    await $.command.register({ name: 'yap', description: 'Panele yapılacak ekle: /yap <iş>' })
    await $.tool.register({
      name: 'panel_ekle',
      description:
        'Kullanıcının yan panelindeki listeye madde ekler. tur "yapilacak" bir görev, ' +
        '"mesaj" kullanıcının cevaplaması gereken bir mesaj içindir. Kullanıcı bir işi ' +
        'sonraya bırakmak istediğinde veya cevap bekleyen bir mesaj olduğunda kullan.',
      inputSchema: {
        type: 'object',
        properties: {
          tur: { type: 'string', enum: ['yapilacak', 'mesaj'] },
          metin: { type: 'string' },
          kimden: { type: 'string', description: 'mesaj için gönderen' },
        },
        required: ['tur', 'metin'],
      },
    })
    void $.ui.open({ id: PANE, title: 'Panelim' })

    return next(e)
  })

  on('command.run', { command: 'panel' }, async $ => {
    await $.ui.open({ id: PANE, title: 'Panelim' })
    return { text: 'Panelim açıldı.' }
  })

  on('command.run', { command: 'yap' }, async ($, e) => {
    const text = e.args.trim()
    if (!text) return { text: 'Kullanım: /yap <yapılacak iş>' }
    const id = await newId($)
    await saveTodos($, l => [...l, { id, text, isDone: false }])
    await $.ui.open({ id: PANE, title: 'Panelim' })
    return { text: `Eklendi: ${text}` }
  })

  on('tool.call', { tool: 'mcp__panelim__panel_ekle' }, async ($, e) => {
    const input = e.input as { tur?: string; metin?: string; kimden?: string }
    const text = String(input.metin ?? '').trim()
    if (!text) return { result: 'metin boş', isError: true }
    const id = await newId($)
    const at = await $.clock.now()
    if (input.tur === 'mesaj') {
      await saveInbox($, l => [...l, { id, from: input.kimden ?? 'bilinmiyor', text, at }])
    } else {
      await saveTodos($, l => [...l, { id, text, isDone: false }])
    }
    return { result: `Panele eklendi: ${text}` }
  })

  // Başka oturumlardan / kanallardan gelen mesajlar "cevaplanacaklar"a düşer.
  on('prompt.submit', async ($, e, next) => {
    if (PEER_KINDS.has(e.origin.kind)) {
      const id = await newId($)
      const at = await $.clock.now()
      await saveInbox($, l => [...l, { id, from: e.origin.kind, text: e.text.slice(0, 300), at }])
    }
    return next(e)
  }).catch(($, e, next) => next(e))

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Button, Input } = $.ui.resolve(e)
    const list = await read($, todos)
    const msgs = await read($, inbox)
    const open = list.filter(t => !t.isDone).length

    return (
      <Box flexDirection="column" gap={1}>
        <Text bold>📋 Yapılacaklar ({open})</Text>
        {list.length === 0 && <Text dimColor>Henüz iş yok. Aşağıdan ekle ya da /yap yaz.</Text>}
        {list.map(t => (
          <Box key={`t-${t.id}`} gap={1}>
            <Button
              key={`c-${t.id}`}
              plain
              label={t.isDone ? '☑' : '☐'}
              onPress={() => saveTodos($, l => l.map(x => (x.id === t.id ? { ...x, isDone: !x.isDone } : x)))}
            />
            <Text strikethrough={t.isDone} dimColor={t.isDone}>{t.text}</Text>
            <Button key={`d-${t.id}`} plain label="✕" onPress={() => saveTodos($, l => l.filter(x => x.id !== t.id))} />
          </Box>
        ))}
        <Input
          key="new-todo"
          placeholder="Yeni iş ekle…"
          submitLabel="Ekle"
          onSubmit={async value => {
            const text = value.trim()
            if (!text) return
            const id = await newId($)
            await saveTodos($, l => [...l, { id, text, isDone: false }])
          }}
        />
        {list.some(t => t.isDone) && (
          <Button key="clear-done" plain label="Bitenleri temizle" onPress={() => saveTodos($, l => l.filter(x => !x.isDone))} />
        )}

        <Text bold>✉️ Cevaplanacak mesajlar ({msgs.length})</Text>
        {msgs.length === 0 && <Text dimColor>Bekleyen mesaj yok.</Text>}
        {msgs.map(m => (
          <Box key={`m-${m.id}`} flexDirection="column">
            <Text>
              <Text bold>{m.from}</Text>: {m.text}
            </Text>
            <Box gap={1}>
              <Button
                key={`r-${m.id}`}
                plain
                label="Cevap taslağı"
                onPress={() => $.prompt.fill({ text: `Şu mesaja kısa ve kibar bir cevap taslağı yaz (${m.from}): "${m.text}"` })}
              />
              <Button key={`x-${m.id}`} plain label="Cevaplandı" onPress={() => saveInbox($, l => l.filter(x => x.id !== m.id))} />
            </Box>
          </Box>
        ))}
      </Box>
    )
  })
}
