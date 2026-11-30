---
name: principle-encode-twice
description: Steering principle — the second time you correct the same mistake, encode it as a lint rule, check, type, or script instead of writing another line of prose. Say "apply encode-twice" to redirect work. A principle citation with no changed decision behind it does not count as applied.
---

# principle-encode-twice

同一条纠正出现第二次，就把它编码成确定性检查，不再写文字。

## 用来 steer

```
apply encode-twice. 这个错第二次了，做成 lint 规则，别再加一行 AGENTS.md。
```

说出这个短语时，Agent 必须**在回复里点名它改变了哪个决策**——只报名字不算应用。

## 核心

人的精力该投向确定性最高的层：代码库结构 → 静态检查 → 验证 → 最后才是文字。AGENTS.md 越写越厚、约束力越来越弱，是因为文字规则会被跳过且挤占上下文。

盐匙比喻：墙上贴"少放盐"没用，发一把定量盐匙谁都不会咸。

## 落点

见 `l-correct` 的完整升级阶梯（L3 结构 → L2 静态 → L1 运行时 → L0 文字）。本 principle 是它的触发口号。
