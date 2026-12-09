import { atom, read, update } from 'claude-code'
import type { Register } from 'claude-code'

import type { Choice, Limit, Tier } from '../types'

// Mod 2: kullanımı optimize et. Her isteği önce ucuz bir sınıflandırıcıya
// sorar, işe göre en hesaplı modeli seçer ve o turun isteklerini o modele yollar.
const isOn = atom({ plugin: 'akilli-model', key: 'isOn' } as const, true)
const choice = atom({ plugin: 'akilli-model', key: 'choice' } as const, null)
const limits = atom({ plugin: 'akilli-model', key: 'limits' } as const, [])
const saved = atom({ plugin: 'akilli-model', key: 'saved' } as const, 0)

const LABELS = ['basit', 'orta', 'zor'] as const
const TIER_OF: Record<(typeof LABELS)[number], Tier> = {
  basit: 'haiku',
  orta: 'sonnet',
  zor: 'opus',
}
const NAME: Record<Tier, string> = { haiku: 'Haiku', sonnet: 'Sonnet', opus: 'Opus' }
const OWN_KINDS = new Set(['composer', 'plugin', 'bridge', 'sdk'])
const OVERRIDE = /^!(haiku|sonnet|opus)\b\s*/i

const GUIDE = [
  'Bir yazılım asistanına gelen isteği zorluğuna göre etiketle.',
  'basit: kısa soru, selamlaşma, tek satırlık düzeltme, dosya okuma/listeleme, çeviri, kısa açıklama.',
  'orta: birkaç dosyalık değişiklik, normal özellik ekleme, hata ayıklama, test yazma.',
  'zor: mimari tasarım, çok adımlı büyük iş, karmaşık algoritma, derin analiz, güvenlik incelemesi.',
  'İstek:',
].join('\n')

const limitLabel = (kind: string) =>
  kind === 'five_hour' ? '5 saatlik' : kind === 'seven_day' ? 'haftalık' : kind

const keepLimits = (list: readonly { kind: string; percentUsed: number }[]): Limit[] =>
  list.map(({ kind, percentUsed }) => ({ kind, percentUsed }))

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'akilli-model',
      description: 'Otomatik model seçimini aç/kapat: /akilli-model ac | kapat | durum',
    })
    const usage = await $.session.usage()
    await update($, limits, () => keepLimits(usage.rateLimits))

    return next(e)
  })

  on('command.run', { command: 'akilli-model' }, async ($, e) => {
    const arg = e.args.trim().toLowerCase()
    if (arg === 'ac' || arg === 'aç') await update($, isOn, () => true)
    if (arg === 'kapat') await update($, isOn, () => false)
    const picked = await read($, choice)
    const count = await read($, saved)

    return {
      text: [
        `Akıllı model ${(await read($, isOn)) ? 'açık' : 'kapalı'}.`,
        picked ? `Son seçim: ${NAME[picked.tier]} (${picked.reason}).` : '',
        `${count} iş Opus yerine daha ucuz modelde çalıştı.`,
        'İpucu: istemin başına !haiku, !sonnet veya !opus yazarak elle seçebilirsin.',
      ]
        .filter(Boolean)
        .join('\n'),
    }
  })

  on('prompt.submit', async ($, e, next) => {
    // Komutlar, gizli istemler ve başka oturumlardan gelen mesajlar dokunulmadan geçer;
    // o turlarda oturumun kendi modeli kalır.
    const kind = e.origin?.kind ?? 'composer'
    if (e.command || e.isMeta || !OWN_KINDS.has(kind) || !(await read($, isOn))) {
      if (!e.command && !e.isMeta) await update($, choice, () => null)
      return next(e)
    }

    const forced = OVERRIDE.exec(e.text)
    if (forced) {
      const tier = (forced[1] ?? 'sonnet').toLowerCase() as Tier
      await update($, choice, () => ({ tier, reason: 'elle seçildi', prompt: e.text }))
      return next({ ...e, text: e.text.slice(forced[0].length) || e.text })
    }

    const label = await $.model
      .classify(`${GUIDE}\n${e.text.slice(0, 4000)}`, LABELS, { model: 'haiku' })
      .catch(() => undefined)
    const tier = TIER_OF[(label ?? 'orta') as (typeof LABELS)[number]] ?? 'sonnet'
    const picked: Choice = {
      tier,
      reason: label ? `${label} iş` : 'emin olunamadı',
      prompt: e.text.slice(0, 60),
    }
    await update($, choice, () => picked)
    if (tier !== 'opus') {
      await update($, saved, n => n + 1)
    }

    return next(e)
  }).catch(($, e, next) => next(e))

  // Ana sohbetin her model isteğini seçilen modele yönlendirir; alt ajanlara dokunmaz.
  on('turn.step', async function* ($, e, next) {
    const picked = await read($, choice)
    if (e.agentId || !picked || !(await read($, isOn))) {
      return yield* next(e)
    }

    return yield* next({ ...e, model: picked.tier })
  })

  on('session.measure', async ($, e, next) => {
    if (e.rateLimits) {
      const list = keepLimits(e.rateLimits)
      await update($, limits, () => list)
      const top = Math.max(0, ...list.map(l => l.percentUsed))
      if (top >= 90) {
        $.ui.toast(`Limitin %${top} dolu: basit işlerde Haiku kullanılıyor.`)
      }
    }

    return next(e)
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const picked = await read($, choice)
    const on_ = await read($, isOn)
    if (e.props.hasSurvey || (!picked && on_)) {
      return next(e)
    }

    const { Box, Button, Text } = $.ui.resolve(e)
    const list = await read($, limits)
    const count = await read($, saved)
    const color = (p: number) => (p >= 90 ? 'red' : p >= 70 ? 'yellow' : 'green')

    return (
      <Box gap={1} flexWrap="wrap">
        {on_ && picked ? (
          <Text>
            ⚡ <Text bold>{NAME[picked.tier]}</Text>
            <Text dimColor> ({picked.reason})</Text>
          </Text>
        ) : (
          <Text dimColor>Akıllı model kapalı</Text>
        )}
        {list.map(l => (
          <Text color={color(l.percentUsed)}>
            Limit {limitLabel(l.kind)} %{l.percentUsed}
          </Text>
        ))}
        {count > 0 && <Text dimColor>· {count} iş ucuz modelde</Text>}
        <Button
          key="toggle"
          label={on_ ? 'Kapat' : 'Aç'}
          plain
          onPress={() => update($, isOn, v => !v)}
        />
      </Box>
    )
  })
}
