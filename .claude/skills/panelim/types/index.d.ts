export type Todo = { id: string; text: string; isDone: boolean }
export type Inbox = { id: string; from: string; text: string; at: number }

declare module 'claude-code' {
  interface PluginState {
    panelim: {
      todos: Shaped<Todo[]>
      inbox: Shaped<Inbox[]>
    }
  }
}
