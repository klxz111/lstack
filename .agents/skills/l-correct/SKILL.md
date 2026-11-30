---
name: l-correct
description: Turn a repeated correction into a deterministic check. Use when you catch yourself correcting the same mistake a second time, or when an agent keeps making the same class of error. Fix at the highest level that works — architecture, then types, then lint/CI, then tests, with docs last — and keep a table pairing each rule with what enforces it.
---

# l-correct

同一条纠正出现第二次，就升级成确定性检查。不再写文字规则。

## 判据：什么算"同一条"

按**症状 + 根因**画指纹，不是字面匹配：

- 同一错误现象，换了文件/模块又出现。
- 不同现象但根因相同（例如都是"没处理空数组"）。
- 你说了同一句"下次注意"，而且说过不止一次。

## 升级阶梯（确定性从高到低）

| 层级 | 落点 | 什么时候用 |
|---|---|---|
| L3 结构 | API 设计、类型、目录边界、删掉危险能力 | 需要分寸感才能用对 → 直接禁掉（见 `principle-ban-nuance-api`） |
| L2 静态 | lint、schema 校验、编译器、单测、CI | 能写出明确判定条件 |
| L1 运行时 | 脚本、验证 skill、自动复现、断言 | 静态看不出来，跑起来才知道 |
| L0 文字 | AGENTS.md、注释、skill 说明 | **仅限**上面都做不到；且必须写清为什么 + 附失败样例 |

## 规则

1. 第二次出现时，**禁止停留在 L0**。
2. 升级后全库扫一遍历史同类问题，一起清掉。
3. 错误信息必须包含：哪里错了、为什么错、正确改法。错误提示是给下一个 Agent 的说明书。
4. 记入工作区根目录 `corrections.tsv`（与 `DEFERRED.md`、`AGENTS.md` 并列的第三个常驻文件）：四列 tab 分隔 `日期 / 症状 / 根因 / 升级落点`，指纹是**症状+根因**。未升级的落点写"待升级"。
5. 注释是候选池：同一坑的注释写第二次 → 升级成 lint，见 `l-annotate`。
6. **与 `rot` 配成一对**：`corrections.tsv` 是合成代谢（教训→结构），`l-check rot` 扫到同指纹出现 ≥2 次且落点仍是"待升级"会报 CORRECT 信号——"该升级没升级"是腐烂。rot 只报告不阻塞，升级与否按本节判据执行。

## 反面提醒

不要为了省事禁一个 API 却不给替代方案——Agent 会绕路实现同样的错误逻辑，你还以为风险消失了。禁令必须配封装。
