---
name: principle-tend-the-garden
description: Steering principle — AI amplifies what it sees, good and bad. Tend the codebase like a garden: clean out temporary patches and anti-patterns so agents copy good writing. Say "apply tend-the-garden" when a workaround starts spreading or before parallelizing agents.
---

# principle-tend-the-garden

AI 是放大器，不是源头。它照抄代码库里看到的东西——干净的抄干净，有补丁的把补丁复制得更快。

## 用来 steer

```
apply tend-the-garden. 这个 workaround 出现在三个文件了，先清根因再继续。
```

说出这个短语时，Agent 必须**在回复里点名它改变了哪个决策**。

## 核心

土豆姐的经典案例：一个遮闪烁的 `setTimeout`，9/9 出现，10/3 被抄进共享模块，10/17 全库 183 个，GC 爆炸。人类留下临时补丁，Agent 把它当祖传规矩。

工程师越来越像园丁：护栏是地基，烂代码是杂草，今天放任两株，明天满院荒芜。

## 三个预警信号

1. 同一个 workaround 出现在三个以上文件。
2. 注释里出现"临时""暂时""先这样"且活过两周。
3. 你第 N 次解释"我们这里不这么写"——说明规矩没写进环境。

## 规则

- 发现一个坑，顺手查全库同根因。
- 修根因不修症状：加重试、加兜底、把值夹住，都是把 bug 藏起来。
- 单 Agent 内循环不可信时不要并行——那是垃圾放大器。
