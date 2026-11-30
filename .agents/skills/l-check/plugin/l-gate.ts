// Lstack gate plugin — 硬闸门
//
// 把 l-hold 的"判定行"从软提醒升级成硬拦：
// 会话里出现新用户指令后，若 Agent 没有先输出 [l-hold 判定] 行，
// 直接否决文件编辑工具调用和 fs 写入。
//
// 安装：见同目录 README.md
// 依据：DSH docs/tool-execution-pipeline.md — tools/pre-execute waterfall + fs/edit-intent

import type { Context } from '@deepseek-ai/cordis'
import type {} from '@deepseek-ai/dsh-tools'

export const name = 'l-gate'

// 闸门状态存在 session 作用域，重启会话自动清空
interface GateState {
  armed: boolean          // 是否已锁范围（l-lock 确认后为 true）
  pendingInstruction: boolean  // 锁范围后是否收到新指令
  cleared: boolean        // 是否已输出判定行
}

const states = new WeakMap<object, GateState>()

function stateFor(key: object): GateState {
  let s = states.get(key)
  if (!s) {
    s = { armed: false, pendingInstruction: false, cleared: false }
    states.set(key, s)
  }
  return s
}

function isEditTool(name: string): boolean {
  return /(^|\/)(edit|write|patch|apply_patch|fs_write|fs_edit|create_file)(\/|$)/i.test(name)
    || /edit|write|patch/i.test(name)
}

export function apply(ctx: Context) {
  // 用户消息进来时：如果闸门已 arm，标记有新指令待判定
  // 不同 DSH 版本的事件名可能不同，这里监听通用的用户消息事件
  ctx.on('session/message', (msg: any) => {
    if (msg?.role !== 'user') return
    const exec = msg.session ?? msg.ctx ?? ctx
    const s = stateFor(exec as object)
    if (!s.armed) return
    const text = String(msg.content ?? msg.text ?? '')
    if (text.includes('[l-lock 确认]')) {
      s.armed = true
      s.pendingInstruction = false
      s.cleared = true
      return
    }
    s.pendingInstruction = true
    s.cleared = false
  })

  // Agent 输出判定行时清除闸门
  ctx.on('assistant/message', (msg: any) => {
    const text = String(msg?.content ?? msg?.text ?? '')
    if (!text.includes('[l-hold 判定]')) return
    const exec = msg.session ?? msg.ctx ?? ctx
    const s = stateFor(exec as object)
    s.cleared = true
    s.pendingInstruction = false
  })

  // 硬闸：编辑类工具执行前检查
  // waterfall — 不调用 next() 即否决，工具体不执行
  ctx.on('tools/pre-execute', async (exec: any, next: () => Promise<any>) => {
    const name = String(exec?.name ?? '')
    if (!isEditTool(name)) return next()

    const s = stateFor((exec?.session ?? ctx) as object)
    if (s.armed && s.pendingInstruction && !s.cleared) {
      throw new Error(
        '[l-gate] 检测到锁范围后的新指令，但没有先输出判定行。\n'
        + '请先输出：[l-hold 判定] 类别：事实错误|偏好|换方向 | 依据：… | 动作：…\n'
        + '判定前禁止编辑文件。'
      )
    }
    return next()
  })

  // 文件写入意图同样拦一道（覆盖非工具路径的 fs 变更）
  ctx.on('fs/edit-intent', async (intent: any, next: () => Promise<any>) => {
    const s = stateFor((intent?.session ?? ctx) as object)
    if (s.armed && s.pendingInstruction && !s.cleared) {
      throw new Error('[l-gate] 新指令未判定，fs 写入被否决。')
    }
    return next()
  })
}
