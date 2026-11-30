---
name: l-mode
description: Default entry point for Lstack. Use at the start of any non-trivial task or P0/P1/P2 round — before exploration, editing, or planning. Routes through the Lstack phases and every other skill. Also use when the user changes direction mid-task or keeps adding features.
---

# l-mode

Lstack 的唯一入口。对标 pstack 的 `/poteto-mode`。

一次任务从打开这个 mode 开始：侦察 → 范围锁 → 深查 → 执行 → 验收。它持有 todo list 和 playbook，按步骤触发其他 skill，用户中途改主意时走 `l-hold`，不直接转向。

## 触发

- 用户说"开始做 X""下一轮 P1""新建任务"。
- 描述里出现三个以上并列目标。
- 用户说"不知道先做哪个""想加的太多"。
- 用户中途抛新需求或换方向。

## 一次任务的骨架

```
/l-mode
  ├─ l-recon      侦察：翻文档/服务，只回答能不能做，不落盘
  ├─ l-lock       范围锁：一页卡片，人确认，最后一次改主意的窗口
  ├─ l-recon      深查：带验收标准查到一次跑通的调用，不落盘
  ├─ 执行          方向锁死，用户改动走 l-hold
  └─ l-verify     验收：逐条对证据，处理 DEFERRED，清空
```

## 快车道阈值（防止人类绕过入口）

仪式感是工作流最大的敌人。大任务走完整流程，小改动必须有快车道——**但快车道仍在 l-mode 内，不许裸奔**。

满足**全部**四条才走快车道：

1. 单文件局部改动。
2. 验收标准一句话能写完。
3. 不需要查证（没有陌生 API / 服务）。
4. 不涉及架构、依赖、数据流。

快车道路径：`/l-mode` → 跳过 `l-lock` 卡片 → 直接执行 → `l-verify`。

快车道**仍受约束**：`l-docs`（不写废文档）、`l-verify`（证据验收）、`l-hold`（新指令判定）。只跳过范围锁卡片，不跳过其他。

判不准就走完整流程——宁可多一步，不要破戒裸奔。破戒几次整个工作流就闲置了。

## 机械闸门：新指令必须先判定

模型的讨好本能会让 `l-hold` 形同虚设——用户随口说"顺便把那个也改了"，Agent 会照做，想不起判定。所以判定不是软提醒，是**硬闸门**：

**锁范围之后，收到用户任何新指令，必须先输出这一行：**

```
[l-hold 判定] 类别：事实错误|偏好|换方向 | 依据：<一句话> | 动作：<停/登记/暂停>
```

**这行没出现之前，禁止调用任何编辑工具。** 判定完才决定要不要改代码。

这条闸门适用于快车道和完整流程，没有例外。用户语气是命令式也不豁免——恰恰是随口说的"顺便"最容易触发讨好本能。

## 规则

1. 卡片被确认前，禁止写代码、建文件、列实现计划。
2. 每个被触发的 skill 完成后才进入下一步，不并行跳步。
3. 回复里点名本次应用了哪条 principle 和它改变了什么决策——只报名字没改决策不算应用。
4. 用户中途改方向时，不得直接转向，交给 `l-hold` 分诊。
5. 在这个 mode 下，opening a PR 之前要走 `l-verify`；没有证据的"完成"不算完成。
6. `l-recon` 结束时必须写"查证锚点"进 l-lock 卡片（三步以内），防上下文压缩后重踩坑。
7. 新指令的 `[l-hold 判定]` 行优先于一切执行动作——这是闸门，不是建议。

## 与其他 skill 的关系

- 理解阶段：`l-recon`（侦察/深查）、`how`、`why` 风格的调用链与历史查询
- 范围阶段：`l-lock`、`l-docs`
- 执行阶段：`l-hold`、`l-defer`、`l-handoff`、`l-correct`、`l-annotate`
- 收尾阶段：`l-verify`、`l-reflect`
- 原则：`principle-encode-twice`、`principle-tend-the-garden`、`principle-ban-nuance-api`

## 为什么不内置规划 skill

用户有 P0/P1/P2 分批习惯，但"最好的 spec 是代码"。`l-lock` 只锁范围不设计实现——卡片是契约，不是 plan。详细的实施计划由任务本身在确认后展开，不预先打磨抽象计划（那是凭空造风险的来源）。
