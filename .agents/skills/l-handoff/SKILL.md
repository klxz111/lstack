---
name: l-handoff
description: One-shot state transfer between rounds. Use when switching tasks, resuming after a context break, or when l-hold triages a direction change — write the current state so the next round can pick up without re-explaining. Handoff is disposable: read it once, then it expires.
---

# l-handoff

一轮到下一轮的状态传递。补上"切任务前清上下文"的缺口——不是靠记忆，是写下来。

## 定位

- 属于 `l-docs` 五类白名单中的 **handoff** 类。
- **一次性**：下一轮读完即作废，不是永久文档。
- 替代"重新交代上下文"——Agent 读 handoff 就知道从哪接。

## 格式

```markdown
## Handoff · <轮次> · <日期>

**做到哪**
<当前状态，一句话>

**已确认的决定**
- <决定 + 为什么>

**未过项 / 遗留**
- <事项 + 下一步>

**证据位置**
<路径 / 输出 / 截图>

**下一轮范围锁**
<建议的下一轮目标，供 l-lock 参考>
```

## 触发

1. 切换任务前。
2. 会话中断、上下文要重置时。
3. `l-hold` 分诊为"想换方向"时——显式暂停当前轮，写 handoff，新轮重新走 `l-recon` → `l-lock`。

## 规则

- 改方向有成本，handoff 让成本**可见**——你会发现很多"觉得更好"在写 handoff 那一瞬间就自己消失了。
- 不写 handoff 就直接改道 = 绕过防线，禁止。
