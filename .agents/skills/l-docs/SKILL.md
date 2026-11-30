---
name: l-docs
description: Markdown whitelist. Use before creating any .md file, or when an agent starts writing spec/plan/research documents. Only five types are allowed — AGENTS.md, long-lived facts, PRD, index, handoff — each with a fixed lifecycle. Code is the source of truth; documents are clues.
---

# l-docs

工作区只允许五类 Markdown。想写 spec / plan / 调研报告 —— 没有合法位置，在对话里说完就散。

## 五类白名单

| 类型 | 回答什么 | 谁写 | 生命周期 | 真相等级 |
|---|---|---|---|---|
| **AGENTS.md** | 这里怎么干活 | 人确认后写 | 永久，改了即生效 | 约束，不是事实 |
| **长期事实**（`docs/*.md`） | 代码里读不到的口径、判据、清单 | 人确认后写 | 跟随内容，事实变了即同笔改 | 事实，与代码冲突时以代码为准 |
| **PRD**（含范围锁卡片、DEFERRED.md） | 这轮做什么 | 人确认后写 | 本轮，验收后归档/清空 | 本轮唯一依据 |
| **index**（`docs/README.md`） | 东西在哪 | 人维护 | 跟随内容 | 不含真相，只指向 |
| **handoff** | 上一轮干到哪 | Agent 写 | 下轮读完即作废 | 一次性状态 |

## 规则

1. 其他任何 .md 不得落盘。
2. **代码是唯一真相源，文档只是线索。** 文档与代码冲突时以代码为准，并回头修文档。
3. 堆积的根因不是"写太多"，是**一次性文档当永久文档写**。每类自带失效规则，从结构上不可能堆积。
4. 归约测试：spec 归 PRD，架构约束归 AGENTS.md，长期事实归 `docs/`，文件清单归 index，进度归 handoff。归不进去的就是当时的脑补。
5. 文档清晰判据：Agent 读完能写出可判定的验收条件（见 `l-lock`）。
6. **长期事实的判据**：这条信息能不能从代码或 git 直接读出来？能，就不该写成文档。
   典型长期事实：产品定位、编码规范、密钥缝隙口径、发布流程——这些代码里没有。
7. **不留悬空指向。** 引用的文件被删时，同笔改掉指向；确实需要留痕的，写明「已删除，见 git 历史」。
8. **不留归档目录。** 一次性文档不进仓库，需要留档就进 git 历史——历史足够找回。

## 与 pstack 的关系

土豆姐只说"prose 是最薄的一层"，没给分类。五类白名单 + 生命周期是 Lstack 的结构化版本——从空间上封死，不靠文字劝说。
