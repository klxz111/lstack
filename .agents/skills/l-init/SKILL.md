---
name: l-init
description: Manual project entry for Lstack. Use ONLY when the user explicitly says to bring a project into Lstack — e.g. "l-init", "初始化这个项目", "把这个项目纳入 Lstack", "进到这个项目里". Probes the workspace, installs the three permanent files if missing, verifies with l-check rot, then hands off to l-mode. Idempotent: re-running on an initialized project reports instead of overwriting. Never touches business code, dependencies, CI, or scaffolding.
---

# l-init

**项目级入口**，和 `l-mode` 分工不同：

| | `l-init` | `l-mode` |
|---|---|---|
| 什么时候跑 | 进入一个新项目，一次 | 每轮任务 |
| 回答什么 | 这个项目**能不能**按 Lstack 运转 | 这轮**做什么** |
| 结束标志 | 三件套就位 + `rot` 干净 | 验收通过 |
| 触发 | **仅手动**，用户点名才跑 | 用户说开始做任务 |

**不自动触发。** 不因为"发现目录里没有 AGENTS.md"就自己初始化——那是替用户做决定。

## 一、探测（只读，不落盘）

| 项 | 怎么查 | 结果影响 |
|---|---|---|
| 是否 git 仓库 | `git rev-parse --is-inside-work-tree` | 不是则报告，不擅自 `git init` |
| 三件套 | `AGENTS.md` / `DEFERRED.md` / `corrections.tsv` 是否存在 | 缺才装 |
| 项目类型 | 按 `l-recon` 分流：二次开发 / 从0-1 / 混合 | 决定查证深度建议 |
| 已有文档 | 扫 `*.md` 数量与用途 | 判断是否已有人工约定，避免覆盖 |
| 承载环境 | 本 skill 从哪个 skills 目录加载（`~/.dsh/` 或 `~/.workbuddy/`） | 决定 AGENTS.md 里写的路径 |

## 二、报告后按需装（幂等）

先输出探测结果和"打算装什么、跳过什么"，再动手。**已存在的文件一律跳过，不覆盖、不"顺手优化"**——误触一次冲掉既有规则，比不装更糟。

| 文件 | 缺失时 | 已存在时 |
|---|---|---|
| `AGENTS.md` | 按五节骨架生成：五类白名单 · 注释规则 · DEFERRED 唯一性 · 入口 · 过期授权删除。**每节标题带 `· YYYY-MM-DD`** | 跳过，报告"已存在" |
| `DEFERRED.md` | 装空模板（含三行条目注释 + 验收清空规则） | 跳过 |
| `corrections.tsv` | 装四列表头（日期/症状/根因/升级落点）+ 判据注释 | 跳过 |

AGENTS.md 的路径引用必须指向**实际承载环境**：DSH 用 `~/.dsh/skills/l-*`，WorkBuddy 用 `~/.workbuddy/skills/l-*`。写错路径等于规则指向空处。

## 三、验证

```bash
python <skill目录>/scripts/l-check.py rot <项目路径>
```

必须 `CLEAN` 或只剩可解释信号。报 `UNDATED` 说明 AGENTS.md 有段落漏了 date——补上，别放过。

## 四、交接

输出一段初始化报告，然后**停下**：

```text
初始化完成：<项目路径>
装了什么：AGENTS.md / DEFERRED.md / corrections.tsv（或：全部已存在，未改动）
项目类型：<二次开发 / 从0-1 / 混合>
rot：CLEAN
下一步：/l-mode 开始第一轮
```

**不写范围卡。** 范围卡要人确认目标，`l-init` 不知道这轮要做什么，替用户定目标就越界了。交接给 `l-mode` 的 `l-lock`。

## 明确不做

- 不改业务代码、不装依赖、不建 CI、不生成脚手架、不猜技术栈
- 不 `git init`、不建远程仓库、不提交
- 不写范围卡、不写 PRD、不写任何汇报文档
- 不新增 skill、不修改其他 skill——`l-init` 只编排，不发明机制

## 规则

1. **仅手动触发。** 用户没点名，不跑。
2. **幂等。** 第二次跑只报告，不改任何已有文件。
3. **先报告再动手。** 探测结果说清楚，让人有机会喊停。
4. **装完必验。** 不跑 `rot` 不算初始化完成。
5. **到此为止。** 初始化完就交接，不顺手把第一轮也做了。
