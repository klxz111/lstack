---
name: l-verify
description: Round acceptance. Use at the end of every task — check each acceptance criterion against evidence (path, output, screenshot), not self-report. Also process DEFERRED.md (promote / discard / escalate) and clear it, and run l-check rot to scan environment decay. A "pass" without evidence is a fail.
---

# l-verify

收尾验收。逐条对证据，不信自报，处理 DEFERRED，清空。

## 验收输出

```markdown
**本轮验收**
1. [通过/未过] <标准> —— 证据：<路径 / 输出 / 截图>
...
**未过项**：<原因 + 是否进下一轮>
**DEFERRED 裁决**：D 丢弃 N 条 / P 下轮唯一 PRD 1 条 / E 升级检查 N 条 —— 文件已清空
**环境腐烂快照**：`l-check rot` 报 N 个信号 —— 已按 AGENTS.md 第 5 节授权处理（删 / 更新 date / 留待确认）
```

## 规则

1. **只有带证据的"通过"才算通过。** "应该没问题"写未过。
2. 证据是对真实产物的验证：真跑一次、读实际值、看 diff——不是编译通过，不是 Agent 自报。
3. 断言检查用户能观察到的行为，不复述实现（`test behavior not implementation`）。
4. 数字要过审：热缓存、跳过的代码路径能伪造提速。报告任何 speedup 前先说清楚什么在限制它。
5. DEFERRED 走**三选一强制裁决**（D 丢弃 / P 提成下轮唯一 PRD / E 升级检查），**P 最多一条**。验收结束时文件必须为空——"留到下次"不是一个选项。疲劳时选不出来就选 D。
6. 未过项不要悄悄放宽验收标准来"宣告胜利"——要么修，要么明确记入下一轮。
7. **收尾前跑 `l-check deferred <DEFERRED.md 路径>`**——检查每条有裁决、没有"待处理"、P 最多一条、文件清空。FAIL 不算验收完成。
8. **顺手跑 `l-check rot <工作区路径>`**——扫注释过期 / index 断链 / 规则无 date。它**永远 exit 0，不阻塞验收**（腐烂是程度问题，发现就 FAIL 会逼出橡皮图章）。报告里的信号按 AGENTS.md 第 5 节授权处理：说不清 why 就删，能说清就更新 date，拿不准就留待确认。这是房子层维护寄生在验收上的唯一入口，不要单独开"维护任务"。

### 边界：未过项 vs DEFERRED

执行期的"坏消息"分两类，别混：

| 类型 | 判据 | 去哪 |
|---|---|---|
| **未过项** | 本轮验收标准没达成（含外部依赖阻塞、权限失败） | 写进验收输出的"未过项"，附证据。**不进 DEFERRED** |
| **DEFERRED** | 不影响本轮验收的念头（优化、方向探索、"觉得更好"） | 写进 `DEFERRED.md`，三选一裁决 |

判据一句话：**没满足本轮验收标准 = 未过项；满足但冒出新念头 = DEFERRED。** 把阻塞塞进 DEFERRED 会让它被当成"下轮再说"而逃避责任——未过项必须在本轮如实判失败。

## 证据存放

截图、日志、测试输出要有固定位置，别散落在对话里。跟 `l-handoff` 一起归档。
