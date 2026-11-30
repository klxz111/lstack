---
name: principle-ban-nuance-api
description: Steering principle — ban APIs that only work correctly with expert nuance. Say "apply ban-nuance-api" when an API keeps being misused, before reaching for more documentation or warnings. Prefer deleting the capability over explaining it; every ban must ship with a safe wrapper or replacement.
---

# principle-ban-nuance-api

需要"分寸感"才能用对的 API，直接禁掉。用能力边界换确定性。

## 用来 steer

```
apply ban-nuance-api. useEffect 在这里老出问题，产品代码里禁掉，只留框架内部。
```

说出这个短语时，Agent 必须**在回复里点名它改变了哪个决策**。

## 判据

问自己：**这个 API 是不是需要资深工程师的经验和当下语境才能用对？**

如果是，Agent 一定会用错——不是因为它笨，而是分寸感恰恰藏在"看起来合理但这里不该用"的地方。土豆姐原话："凡是需要高度技巧和分寸感才能用好的 API，AI 几乎一定会用烂。"

## 三层收口

| 手法 | 适用 |
|---|---|
| lint 禁用 + 写明替代方案 | 误用多、正当用法也多，不宜一刀切 |
| 目录 / 依赖边界焊死 | 架构边界类问题，连类型都不许跨 |
| 收进框架内部，业务侧只暴露安全 API | 高危复杂能力（Dune 就是这么来的） |

## 规则

1. 土豆姐禁 `useEffect`、禁 99% 注释——她们项目的处理，不是普适建议。判断权在你：误用代价 >> 失去正当用法的代价时才禁。
2. **禁令必须配封装。** 只禁不给替代方案，Agent 会用更复杂的绕路写法实现同样的错误逻辑。
3. 如果禁掉一个 API 导致绕路，说明该做的是改进 API 设计，不是加更多禁令。
