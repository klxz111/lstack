# Lstack

> **A scope-locked, env-first agent workflow stack.** 17 skills for coding agents.
> 入口锁范围，过程靠环境，出口验证据，人也被约束。

一套给 coding agent 用的工作流体系，全部以 skill 形式提供。对标 Lauren Tan 的 pstack（Potato Stack），不是照搬而是互补：pstack 的强项是过程约束（代码库、lint、验证、并行），Lstack 补的是**开工前的上游把关**——范围、查证深度、文档清晰度，以及一个不太舒服的前提：**人也是不可靠组件，一样要被约束**。

## 它解决什么

Agent 干活跑偏，多半不是「模型不够聪明」，而是这三个结构缺口：

| 根因 | 表现 |
|---|---|
| 范围没锁 | 一上来就写代码，边写边加需求，最后交付的不是要的东西 |
| 查证没跑通 | 自信地写下「应该可以」的 API 调用，其实从没真正运行过一次 |
| 环境在腐烂 | 上一轮写的规则这一轮已经过期，没人知道，Agent 照着旧规则干活 |

Lstack 的做法是把这三件事变成**结构约束**，而不是靠提示词劝说。规则写在 `AGENTS.md`，机械化部分落在脚本里，说不清的规则允许直接删除。

## 两个入口

| 入口 | 什么时候 | 做什么 |
|---|---|---|
| `/l-init` | 项目**第一次**接入 Lstack，手动触发 | 探测现状、装三件套、`rot` 验证、交接 |
| `/l-mode` | 之后**每一轮**任务 | 侦察 → 范围锁 → 深查 → 执行 → 验收 |

`l-init` 幂等、不覆盖已有文件、不碰业务代码 / 依赖 / CI / 脚手架。日常任务一律走 `/l-mode`。

## 17 个 skill

**入口**

| skill | 作用 |
|---|---|
| `l-init` | 项目级初始化：探测 → 装三件套 → 验证 → 交接 |
| `l-mode` | 任务级默认入口，串起其余所有 skill |

**开工**

| skill | 作用 |
|---|---|
| `l-lock` | 写一页范围锁卡片，确认后范围冻结；这是最后一个能改方向的窗口 |
| `l-recon` | 两段式查证：锁范围前查平台能力，锁范围后只查验收需要的那部分。以真实调用跑通为终点，不产出文档 |

**过程**

| skill | 作用 |
|---|---|
| `l-hold` | 执行期人类变更协议：新方向不立刻接，先分三类（事实错误 / 偏好 / 方向变更） |
| `l-defer` | 延后念头进唯一的 `DEFERRED.md`，只记录不执行，验收时当场裁决 |
| `l-handoff` | 一次性状态交接，读完即作废，不堆历史 |
| `l-docs` | Markdown 五类白名单 + 生命周期，从结构上防文档堆积 |

**写代码**

| skill | 作用 |
|---|---|
| `l-annotate` | 注释只写坑：`坑 / why / how / date` 四段，同一个坑写第二次就升级成检查 |

**收口**

| skill | 作用 |
|---|---|
| `l-verify` | 逐条验收标准对着证据判，不看自述；顺手清理 DEFERRED、跑 `rot` |
| `l-check` | 机械检查器，五个子命令：`anchor` / `deferred` / `gate` / `fast` / `rot` |

**升级**

| skill | 作用 |
|---|---|
| `l-correct` | 同一条纠正第二次出现，就升级成确定性检查（架构 → 类型 → lint/CI → 测试，文档最后） |
| `l-reflect` | 任务做完后复盘，把真正有效的做法折回 skill，别让配方烂在对话里 |

**原则**

| skill | 作用 |
|---|---|
| `principle-env-first` | 元原则：站在「住客 bot」视角设计环境，动接口层不动库存层 |
| `principle-encode-twice` | 同一个错纠正第二次，就别再写第三行文字，写成检查 |
| `principle-ban-nuance-api` | 需要专家分寸感才能用对的 API，直接删掉，不要补文档 |
| `principle-tend-the-garden` | AI 放大它看到的一切，代码库要像花园一样清掉杂草 |

## 四条核心机制

**1. 范围锁** — 任何非平凡任务先写一页卡片：一句话范围、可判定的验收标准、明确不做的事、查证锚点三行。人确认后冻结，后续变更走 `l-hold`。

**2. 两段式查证** — 锁范围**前**先查平台禁区（「能不能做」），锁范围**后**只深查验收标准需要的那部分。终点是一条真实跑通的调用命令，不是一份调研报告。深查被外部依赖卡住时，记录错误原文、不伪造跑通、交验收判定。

**3. env-first** — 环境分三层：库存层（装了什么软件）、接口层（能做什么 / 不能做什么）、体验层（验收处）。**装软件只动库存层**，真正让人和 bot 变快变准的是接口层改动。四条标准压缩成两个结果：准 = Easier + Understandable，快 = Faster + 可触及性。

**4. 抗腐烂** — 只合成不分解就是垃圾堆。所以配了三件事：`corrections.tsv` 记教训并升级成检查（合成代谢）、`l-check rot` 扫过期信号（分解代谢）、`AGENTS.md` 第 5 条授权 Agent 直接删除说不清理由的过期规则（不用逐条问人）。

## 安装

```bash
git clone https://github.com/klxz111/lstack.git
cp -r lstack/.agents/skills "<你的工作区>/.agents/skills/"
```

DSH / Cursor 等工具会扫描 `.agents/skills/`，无需注册。skill frontmatter 只有 `name` + `description` 两个字段。

`AGENTS.md` 是**实例版**（针对某个具体工作区写的），复制到自己项目后需要改两处：标题里的平台名，以及「执行细节看 `~/.xxx/skills/l-*`」指向你实际的 skills 目录。

`l-check` 需要 Python 3，无第三方依赖：

```bash
python .agents/skills/l-check/scripts/l-check.py rot .
```

## 目录

```text
.agents/skills/          17 个 skill（每个是目录，可含 scripts/ 与 plugin/）
AGENTS.md                工作区永久约束（五节：五类白名单 / 注释规则 / DEFERRED 唯一性 / 入口 / 过期授权删除）
Lstack.md                总纲：与 pstack 的对照、机制细节、落地状态
Lstack_设计对照.md        痛点 × pstack 打法逐条对照
Lstack_三条工程纪律.md    早期三原则（内容已拆进 skills，仅作历史留存）
Lstack_lock-scope说明.md  早期范围锁说明（同上）
```

## 状态

**初期验证阶段，结构已冻结。** 只接受两类改动：实战中撞见的具体 bug 修复、同一条纠正第二次出现的升级。想加新机制先写进 `DEFERRED.md`，不进体系。

理由很简单：一次性加太多，就没有「验证」可言，只有堆砌。
