---
name: l-check
description: Mechanical checker for Lstack constraints. Use at the checkpoints that require proof — l-recon end (anchor), l-verify (deferred + rot), new instruction (gate), fast-lane claim (fast). Runs scripts/l-check.py. Does not judge semantics; only checks that the constraint was actually followed. A FAIL blocks the next step; rot is the exception — it reports decay signals without blocking.
---

# l-check

Lstack 的机械检查器。**不给提示词装牙齿，提示词就只是建议。**

职责边界：
- 提示词负责**判断**（这属于三类里的哪一种、这个坑值不值得记）。
- 脚本负责**检查**（判定行输出了没、格式对不对、状态干不干净）。
- 脚本不读语义，只用正则和 git diff 查可判定事实。

## 五个子命令

```bash
python <skill目录>/scripts/l-check.py anchor   <范围锁卡片路径>
python <skill目录>/scripts/l-check.py deferred <DEFERRED.md 路径>
python <skill目录>/scripts/l-check.py gate     <对话文本路径|->      # - 表示 stdin
python <skill目录>/scripts/l-check.py fast     <repo 路径> [基准ref]
python <skill目录>/scripts/l-check.py rot      <工作区路径>           # 只报告不阻塞
```

退出码：`0 = PASS`，`1 = FAIL`。FAIL 时打印具体缺失项。
例外：`rot` 永远 `exit 0`——它是**报告**不是闸门。腐烂是程度问题，发现就 FAIL 会让验收永远过不了，最后必然变成闭眼放过。

| 子命令 | 调用时机 | 检查什么 |
|---|---|---|
| `anchor` | `l-recon` 结束、写进卡片后 | 有"查证锚点"字段、三行齐、第一行是可执行命令 |
| `deferred` | `l-verify` 时 | 每条有 `[D]/[P]/[E]` 裁决、无"待处理"、P 最多一条、文件清空 |
| `gate` | 收到新指令、输出判定行后 | 判定行存在且类别合法（事实错误/偏好/换方向） |
| `fast` | 宣称走快车道时 | 单文件 ≤30 行、不涉架构/依赖文件 |
| `rot` | `l-verify` 时顺手跑（寄生，不单独开任务） | 注释 date 超 90 天 / index 断链 / AGENTS.md 段落无 date / corrections 同指纹重复未升级 |

## rot：房子层的感官

房子不会喊疼。住客层腐烂是可感的（猜、重查、问人），房子层腐烂是沉默的——规则过期了你照着做，做错还以为是自己笨。`rot` 是房子层唯一的感官。

- **只报机械可判定的四类**：注释过期、index 断链、规则无 date、corrections 同指纹（症状+根因）出现 ≥2 次且落点仍是"待升级"。语义判断（lint 该不该留、规则对不对）交给 `l-reflect`，脚本不碰。
- **与 `l-correct` 配成一对**：`corrections.tsv` 是合成代谢（教训→结构），`rot` 的 CORRECT 信号是分解代谢的仪表盘——"该升级没升级"本身就是腐烂。
- **带日期输出**：报告头有 `ROT REPORT YYYY-MM-DD`，本身即维护痕迹，对抗"复核打勾无痕迹"。
- **寄生在 `l-verify`**：不新增流程，验收时顺手跑一次。报告里的信号按 AGENTS.md 第 5 节授权处理——说不清 why 就删，能说清就更新 date。
- **误报可接受、漏报不可接受**：宁可多报一条让人确认，不要放过真腐烂。

## 硬规则

1. **对应节点必须先跑检查，拿到 PASS 才能往下走。** FAIL 就是没做完，不许"应该没问题"放过。
2. 检查失败时按输出的具体缺失项补齐，然后重跑——不是绕过。
3. `gate` 的硬拦需要 DSH 的 tool-use hook 才能真正阻止编辑；没有 hook 时，至少在输出判定行后自跑一次，FAIL 则停。

## 检查器本身的可信度

脚本只做机械判定，误报可接受、漏报不可接受。如果某条检查用正则猜不出语义，宁可判 FAIL 让人确认，不要判 PASS 放过。

## 硬拦插件（plugin/l-gate.ts）

`gate` 脚本是软检查——靠 Agent 记得跑。真正的硬拦需要 DSH 插件：

- `plugin/l-gate.ts` 用 `tools/pre-execute` waterfall + `fs/edit-intent` gate，在编辑工具执行前检查判定行，没有就否决。
- 安装步骤见 `plugin/README.md`，需要航宇在本机终端注册到 cordis.patch.yml。
- 未安装时，`gate` 脚本仍是第二道防线。
