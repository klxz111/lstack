---
name: l-annotate
description: Comment discipline — write comments only for traps, in four parts: 坑 (the trap), why, how, and date. Never explain what code does. A comment for the same trap written twice must be escalated into a lint check via l-correct.
---

# l-annotate

注释只写例外，四段式：`坑` + `why` + `how` + `date`。解释"代码在做什么"的一律删。

## 格式

```
// 坑：Electron 主进程 import 渲染模块会触发 long task（2026-11-27）
// why：VS Code 命令式底子与 React 声明式界面在底层冲突
// how：跨层类型走 shared/，别直接 import
// → 再次出现则升级为 lint 规则
```

最后那行建议保留——它提醒下一个读注释的人（包括 Agent）：这条注释的终点是消失。

## 四个字段

| 字段 | 回答什么 | 为什么必须有 |
|---|---|---|
| **坑** | 这里有什么违反直觉的陷阱 | 筛选器——不是坑就不配写注释 |
| **why** | 为什么会在这里踩 | 没有 why 的注释是教条，下一个人不知道能不能改 |
| **how** | 怎么绕开 / 正确姿势 | 给可操作动作，不是光警告 |
| **date** | 什么时候发现的 | **灵魂**——给注释装保质期 |

## 规则

1. date 化解了"注释会过期"这个反对注释的核心理由——带日期的注释，半年后一眼知道该不该信。
2. 同一坑的注释写第二次 → 交给 `l-correct` 升级成 lint。注释是检查的候选池，不是垃圾堆。
3. 土豆姐禁 99% 注释；这里"只写例外"是可迁移到普通项目的版本（她能全禁是因为有 Dune 框架兜底）。
