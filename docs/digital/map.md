---
level: 核心
summary: 数电题型地图：数制转换、逻辑化简、组合电路、时序电路与时序分析的方法入口。
tags: [题型, 方法, 复习]
---

# 数电题型地图

> [!ABSTRACT]
> - 先判断题型属于组合还是时序，再选分析工具。
> - 组合题靠表达式、真值表与卡诺图；时序题靠状态方程与状态表。
> - 写清每一步的中间变量，比心算更可靠。

```svg
caption: 数电题型决策树
<svg viewBox="23.2 37.5 761.8 209.5" width="761.8" height="209.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="280" y="56" width="200" height="40" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="380" y="81" font-size="13" fill="currentColor" stroke="none" text-anchor="middle" font-weight="600">这道题问什么？</text>
<path d="M380 96 L107 126" stroke="var(--muted)"/>
<path d="M107 126 L112.6 122.1 L113.3 128.6 Z" fill="var(--muted)" stroke="none"/>
<rect x="40" y="130" width="135" height="66" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="107" y="156" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">化简表达式</text>
<text x="107" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">卡诺图 + 无关项</text>
<path d="M380 96 L257 126" stroke="var(--muted)"/>
<path d="M257 126 L262 121.4 L263.6 127.8 Z" fill="var(--muted)" stroke="none"/>
<rect x="190" y="130" width="135" height="66" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="257" y="156" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">分析组合电路</text>
<text x="257" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">从输出往回写</text>
<path d="M380 96 L407 126" stroke="var(--muted)"/>
<path d="M407 126 L400.5 123.7 L405.4 119.3 Z" fill="var(--muted)" stroke="none"/>
<rect x="340" y="130" width="135" height="66" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="407" y="156" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">设计组合电路</text>
<text x="407" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">真值表 → 卡诺图</text>
<path d="M380 96 L557 126" stroke="var(--muted)"/>
<path d="M557 126 L550.5 128.3 L551.6 121.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="490" y="130" width="135" height="66" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="557" y="156" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">分析时序电路</text>
<text x="557" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">驱动 → 状态方程</text>
<path d="M380 96 L707 126" stroke="var(--muted)"/>
<path d="M707 126 L700.7 128.7 L701.3 122.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="640" y="130" width="135" height="66" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="707" y="156" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">容量 / 时序</text>
<text x="707" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">2ⁿ×m，查 T 公式</text>
<text x="400" y="234" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">组合题的坑在「低电平有效」和漏掉输入组合，时序题的坑在漏画无效状态</text>
</svg>
```

## 一、基础与组合逻辑

```defs
方法 | 数制题 | 按权展开或分组对应，注意 BCD 与二进制的区别
方法 | 化简题 | 布尔代数或卡诺图，先找必然项与冗余项
方法 | 组合分析 | 逐级写表达式 → 化简 → 真值表 → 说明功能
注意 | 使能端 | 分析译码器与选择器时先看使能是否有效
```

```math
label: 常用化简工具
A+\overline A B=A+B,\qquad Y=\sum m_i\ \xrightarrow{\text{卡诺图}}\ \text{最简与或式}
```

| 题目特征 | 优先方法 |
| --- | --- |
| 二进制转十进制 | 按权展开 |
| 逻辑式化简 | 卡诺图 |
| 分析门电路 | 逐级标记中间变量 |
| 译码器实现函数 | 输出接或门 |

## 二、时序逻辑

```defs
方法 | 触发器题 | 代入特性方程求次态
方法 | 时序分析 | 驱动方程 → 状态方程 → 状态表 → 状态图
方法 | 计数器题 | 写状态序列，判断模数与自启动
注意 | 异步与同步 | 异步逐级触发有延迟累积，同步共用时钟
```

```example
title: 一道时序题的路线
step: 电路由一个 JK 触发器构成，$J=K=1$
step: 代入特性方程得 $Q^{n+1}=\overline{Q^n}$
step: 状态序列 0→1→0→1
answer: 电路是二分频，mod-2 计数器
```

## 三、时序与存储

```defs
方法 | 时序约束 | 检查 $T\ge t_{pcq}+t_{comb}+t_{su}$
方法 | 存储器题 | 用 $2^n\times m$ 计算容量，先分地址线数据线
注意 | 亚稳态 | 异步输入必须同步，不能直接进状态机
```

> [!CAUTION] 别把真值表当成时序图
> 组合逻辑用真值表，时序逻辑要画状态随时钟变化的波形或状态图。

## 四、数电题型速查

```svg
caption: 出口检查：三道「有没有漏」闸门
<svg viewBox="8.1 54.1 861.9 176.9" width="861.9" height="176.9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="30" y="76" width="110" height="52" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="85" y="107" font-size="12" fill="currentColor" stroke="none" text-anchor="middle">算完答案</text>
<path d="M140 102 L168 102" stroke="var(--muted)"/>
<path d="M168 102 L162 105.3 L162 98.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="170" y="76" width="170" height="52" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="255" y="98" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">真值表写全了吗</text>
<text x="255" y="118" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">2ⁿ 行，一行都不能少</text>
<path d="M340 102 L368 102" stroke="var(--muted)"/>
<path d="M368 102 L362 105.3 L362 98.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M255 128 L255 154" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M255 154 L251.7 148 L258.3 148 Z" fill="var(--muted)" stroke="none"/>
<rect x="370" y="76" width="170" height="52" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="455" y="98" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">有效电平看清了吗</text>
<text x="455" y="118" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">低电平有效极其常见</text>
<path d="M540 102 L568 102" stroke="var(--muted)"/>
<path d="M568 102 L562 105.3 L562 98.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M455 128 L455 154" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M455 154 L451.7 148 L458.3 148 Z" fill="var(--muted)" stroke="none"/>
<rect x="570" y="76" width="170" height="52" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="655" y="98" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">无效状态管了吗</text>
<text x="655" y="118" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">代进方程看能否自启动</text>
<path d="M740 102 L768 102" stroke="var(--muted)"/>
<path d="M768 102 L762 105.3 L762 98.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M655 128 L655 154" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M655 154 L651.7 148 L658.3 148 Z" fill="var(--muted)" stroke="none"/>
<rect x="770" y="76" width="90" height="52" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="815" y="107" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">可信</text>
<rect x="170" y="156" width="570" height="34" rx="6" fill="none" stroke="var(--muted)" stroke-dasharray="5 4"/>
<text x="455" y="178" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">任何一项不过关，就回到对应那一步重算</text>
<text x="455" y="218" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">数电的错大多不在计算，而在漏情况——检查的就是「有没有漏」</text>
</svg>
```

数电和模电的错法不一样：模电多是量级和符号错，数电多是**漏情况**——真值表少写一行、没注意低电平有效、无效状态忘了代进去。所以出口检查问的都是「有没有漏」。

数电题目看着杂，其实只有五类：化简、分析、设计、计数、时序。每一类的入口动作都很固定。

| 题型 | 入口动作 | 关键工具 | 常见坑 |
| --- | --- | --- | --- |
| 化简表达式 | 列真值表或卡诺图 | 德摩根、无关项 | 圈了不相邻的格 |
| 分析组合电路 | 从输出往回写表达式 | 逐级代入化简 | 忘了低电平有效 |
| 设计组合电路 | 定输入输出、列真值表 | 卡诺图 + 与非实现 | 漏掉不会出现的输入 |
| 分析时序电路 | 写驱动方程再推状态方程 | 状态表、状态图 | 漏画无效状态 |
| 设计计数器 | 定模值、选清零或置数 | $M=2^n-N$ | 异步清零的过渡态 |
| 时序参数 | 找最长组合路径 | $T\ge t_{cq}+t_{comb}+t_{su}$ | 把保持时间当成频率问题 |

> [!TIP] 一条通用自检
> 分析题最后一定回到「状态表 + 波形」；设计题最后一定回到「电路图 + 自启动检查」。少了这一步，答案通常不完整。

## 五、自测清单

- [ ] 能说出五类题型各自的入口动作
- [ ] 能指出自己最容易漏的那一步，并写出对应的自检动作
- [ ] 能解释为什么时序设计必须做自启动检查

```quiz
choice | 分析时序逻辑电路的核心工具是 | 真值表 ;; 状态方程与状态表 ;; 卡诺图 ;; 波特图 | B | 时序电路要按时序四步分析。
blank | 存储器容量公式是 | $2^n\\times m$ ;; 2的n次方乘m | n 为地址线数，m 为数据线数。
self | 说出组合逻辑与时序逻辑分析方法的区别 | 组合写表达式与真值表，时序写驱动方程与状态方程 | 时序分析要多考虑时钟与状态。
```
