export type Tier = 'haiku' | 'sonnet' | 'opus'
export type Choice = { tier: Tier; reason: string; prompt: string }
export type Limit = { kind: string; percentUsed: number }

declare module 'claude-code' {
  interface PluginState {
    'akilli-model': {
      isOn: boolean
      choice: Choice | null
      limits: Limit[]
      saved: number
    }
  }
}
