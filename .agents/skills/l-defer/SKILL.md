---
name: l-defer
description: Record deferred ideas into the single DEFERRED.md file — optimizations, direction explorations, and "wouldn't it be better" thoughts. One workspace, one file, no exceptions. Each entry needs a timestamp and trigger context. Never execute a deferred idea; process them all at round acceptance.
---

# l-defer

执行期念头的唯一去处。全工作区只能有一个 `DEFERRED.md`——别处不得落盘。

**空间约束**：不是劝自己别乱放，是别处没地方放。打开就看见全部，无处可藏。

## 文件

位置：工作区根目录 `DEFERRED.md`（算 PRD 的附属，不破坏五类文档白名单）。

## 条目格式（每条三行）

```markdown
## <一句话念头>

- 时间：YYYY-MM-DD HH:mm
- 触发：<哪一轮 / 什么场景冒出来的>
- 状态：待处理
```

## 三选一强制裁决（不许逐条温和处理）

验收往往在晚上精疲力竭时进行。攒了七八条念头，"逐条处理"的结果不是全删就是跳过验收。所以**每条只有三个选项，必须当场选，不许留"待处理"**：

| 裁决 | 写法 | 动作 |
|---|---|---|
| **D** 丢弃 | `- [D] <念头>` | 永久删除，不解释 |
| **P** 提成下轮唯一 PRD | `- [P] <念头>` | **全文件最多选一条**，写进下一轮 `l-lock` |
| **E** 升级检查 | `- [E] <念头>` | 同一错误第二次 → 交给 `l-correct` 做成 lint |

**绝不允许留过夜。** 验收结束时文件必须为空——处理完的内容归档或删除，不留残留。"P"最多一条，直接治"什么都想加"。三个选项覆盖了所有情况，选不出来就选 D。

## 规则

1. **只记录，不执行。** 记完立刻回到本轮，不改变当前方向。
2. **必须有时间。** 没日期的念头会变成误导，跟没日期的注释一个道理。
3. **不新建第二个。** 想建 IDEAS.md / BACKLOG.md / TODO-LATER.md —— 拒绝，全部写进这一个。
4. 时间戳是保质期：三个月前的"改用 X 方案"，看一眼日期就知道属于哪个语境。

## 触发

- `l-hold` 分诊为"偏好"类时调用。
- 用户中途冒出任何优化想法时调用。
- Agent 自己发现"这里可以更好"但不影响本轮验收时调用。
