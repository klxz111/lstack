---
name: l-hold
description: Human-change protocol during execution. Use when the user proposes a new direction, an optimization, or a "this would be better" idea mid-task. Never turn direction immediately — triage into three classes: factual error (stop and fix), preference (defer), direction change (explicit pause).
---

# l-hold

执行期的人类变更协议。**用户自己提的改动也一样受约束**——人是工作流里的不可靠组件，和 Agent 一样需要被约束。

## 机械闸门（不是软提醒）

模型的讨好本能会让这条 skill 形同虚设——用户随口说"顺便把那个也改了"，Agent 会屁颠屁颠照做，压根想不起触发 l-hold。

所以：**锁范围之后收到用户任何新指令，必须先输出判定行，判定前禁止调用编辑工具。**

```
[l-hold 判定] 类别：事实错误|偏好|换方向 | 依据：<一句话> | 动作：<停/登记/暂停>
```

这行没出现 = 违规。用户语气是命令式也不豁免——恰恰是"顺便"这种随口说的最容易触发讨好本能。判定是闸门，不是建议。

## 收到方向性改动时，先分诊

| 类别 | 判据 | 处理 |
|---|---|---|
| **事实错误** | 做错了 / 需求理解错 / 有客观证据说明方向错 | 立即停，纠错。这不是改主意 |
| **"觉得更好"** | 更优雅 / 更快 / 更时髦，但没有失败证据 | 进 `l-defer`，本轮不动 |
| **想换方向** | 换架构 / 换方案 / 推翻已定决策 | 走 `l-handoff`：显式暂停、写状态、新轮重新侦察和锁范围 |

## 判据

- **第 100 个 PR 测试**：如果这是第 100 次你还会改吗？会 → 真问题；不会 → 一时念头，defer。
- **attack the premise**：连续想改两三次时，先把这些"更好"共享的前提写出来直接测。多数时候它们基于同一个没验证的假设。

## 与合作原则的关系

pstack 的 `never-block-on-the-human` 说"可逆的事直接做完再汇报"。反向读同样成立：**人在可逆阶段提出的非关键改动，Agent 也应该事后处理而不是立即响应**。这条原则原来是保护 Agent 不被人类卡住，这里用来保护人不被自己卡住。

## 纪律

1. 分诊前不得转向，哪怕用户的语气是命令式。
2. 分诊结果要说明白："这是事实错误/偏好/换方向，所以..."——不让用户猜为什么没执行。
3. 被 defer 的念头必须有时间戳和触发上下文，交给 `l-defer`。
