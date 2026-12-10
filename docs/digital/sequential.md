---
level: 核心
summary: 时序逻辑电路的分析方法：驱动方程、状态方程、状态表与状态图。
tags: [时序逻辑, 状态机, 分析流程]
---

# 时序逻辑电路分析

> [!ABSTRACT]
> - 时序电路的输出取决于当前输入和存储状态。
> - 分析四步：驱动方程 → 状态方程 → 状态表 → 状态图与功能说明。
> - 关键是把触发器当前状态当作变量代入。

## 一、分析流程

```svg
caption: 时序电路分析的四步
<svg viewBox="4.9 46.9 656.8 128.1" width="656.8" height="128.1" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="20" y="62" width="132" height="58" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="86" y="95.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">驱动方程</text>
<rect x="186" y="62" width="132" height="58" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="252" y="95.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">状态方程</text>
<path d="M158 91 L180 91" stroke="currentColor"/>
<path d="M180 91 L173 94.8 L173 87.2 Z" fill="currentColor" stroke="none"/>
<rect x="352" y="62" width="132" height="58" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="418" y="95.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">状态表</text>
<path d="M324 91 L346 91" stroke="currentColor"/>
<path d="M346 91 L339 94.8 L339 87.2 Z" fill="currentColor" stroke="none"/>
<rect x="518" y="62" width="132" height="58" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="584" y="95.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">状态图</text>
<path d="M490 91 L512 91" stroke="currentColor"/>
<path d="M512 91 L505 94.8 L505 87.2 Z" fill="currentColor" stroke="none"/>
<text x="20" y="162" font-size="12" fill="var(--muted)" stroke="none">把触发器输入写成现态的函数</text>
</svg>
```

```defs
定义 | 驱动方程 | 触发器输入端的表达式，如 $J=A\overline Q$
定义 | 状态方程 | 把驱动方程代入触发器特性方程得到的次态表达式
定义 | 状态表 | 列出所有现态与输入组合对应的次态和输出
注意 | Mealy 与 Moore | 输出依赖输入的是 Mealy 型，只依赖状态的是 Moore 型
```

```math
label: 分析的核心代入
Q^{n+1}=J\overline{Q^n}+\overline K Q^n,\quad J=f_1(X,Q),\ K=f_2(X,Q)
```

```example
title: 分析一个 JK 电路
step: 已知 $J=K=1$，触发器为 JK 型
step: 代入特性方程 $Q^{n+1}=\overline{Q^n}$
step: 状态表只有两行：0→1，1→0
answer: 电路是二分频计数器
```

## 二、状态表与状态图

```defs
方法 | 列状态表 | 对每个现态与输入组合计算次态和输出
方法 | 画状态图 | 圆圈表示状态，箭头标注输入/输出
注意 | 自启动 | 无效状态能自动进入有效循环，称电路可自启动
```

```math
label: 状态表的列
X,\ Q^n,\ Q^{n+1},\ Z\quad(\text{输入、现态、次态、输出})
```

```example
title: 根据状态表读功能
step: 状态 00→01→10→11→00 循环
step: 每个时钟沿状态加 1
answer: 这是一个两位二进制加法计数器
```

## 三、设计流程

```defs
方法 | 设计步骤 | 需求 → 状态图 → 状态表 → 状态方程 → 驱动方程 → 逻辑图
注意 | 状态化简 | 等价状态可合并，减少触发器数量
注意 | 状态编码 | 给定状态分配二进制码，影响电路复杂度
```

> [!CAUTION] 别漏画无效状态
> 状态图必须检查所有 $2^n$ 个状态，确认无效状态不会锁死。

## 四、状态化简与状态编码

```svg
caption: 三种状态编码的取舍
<svg viewBox="30 46 700 221" width="700" height="221" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="40" y="56" width="220" height="170" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="150" y="82" font-size="13.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">二进制编码</text>
<text x="150" y="112" font-size="11" fill="currentColor" stroke="none" text-anchor="middle">000 → 001 → 010 → 011</text>
<text x="150" y="144" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">触发器最少（log₂N）</text>
<text x="150" y="170" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">相邻可能同时变多位</text>
<text x="150" y="196" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">译码逻辑最复杂</text>
<rect x="270" y="56" width="220" height="170" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="380" y="82" font-size="13.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">格雷码</text>
<text x="380" y="112" font-size="11" fill="currentColor" stroke="none" text-anchor="middle">000 → 001 → 011 → 010</text>
<text x="380" y="144" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">触发器一样少</text>
<text x="380" y="170" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">相邻只变 1 位</text>
<text x="380" y="196" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">不易产生竞争冒险</text>
<rect x="500" y="56" width="220" height="170" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="610" y="82" font-size="13.5" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">独热码</text>
<text x="610" y="112" font-size="11" fill="currentColor" stroke="none" text-anchor="middle">0001 → 0010 → 0100</text>
<text x="610" y="144" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">触发器 = 状态数</text>
<text x="610" y="170" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">每次变 2 位</text>
<text x="610" y="196" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">译码最简，可直接当输出</text>
<text x="380" y="254" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">本质是拿触发器数量换译码逻辑——FPGA 里触发器便宜，所以常选独热码</text>
</svg>
```

编码方式不影响功能，只影响代价，而且这个代价是**此消彼长**的：二进制编码触发器用得最少（$\lceil\log_2 N\rceil$ 个），但相邻状态可能同时翻转多位，译码逻辑复杂、还容易出冒险；独热码一个状态占一个触发器，但译码几乎不用逻辑，状态位常常可以直接拿来当输出。

格雷码介于两者之间，它的价值在于**相邻状态只变 1 位**，所以在计数器和跨时钟域的场合特别有用——采样采到中间态时，最多只会差一个数。

选哪种看资源哪边紧张：早年触发器贵，所以默认二进制；FPGA 里触发器相对便宜而布线和逻辑级数更要命，所以综合工具常常默认独热。

状态图画出来往往有多余状态。化简能减少触发器数量，编码方式又会影响组合逻辑的复杂度——这两步直接决定电路是「能跑」还是「好用」。

```defs
定义 | 等价状态 | 输出完全相同、且对每个输入都跳到相同的次态，就可以合并成一个
方法 | 状态编码 | 自然二进制用的触发器少，独热码每位一个状态、译码简单、速度快
注意 | 无效状态 | 化简后空出的编码必须能自动回到有效循环，否则上电会卡死
```

```math
label: 需要的触发器数
2^{n-1}<N\le2^{n}\ \Longrightarrow\ n\ \text{个触发器}
```

```example
title: 五状态序列该用几个触发器
step: $N=5$，$2^2<5\le2^3$，需要 3 个触发器，共 8 个编码
step: 多出的 3 个是无效状态，要检查它们的次态是否指回有效状态
step: 若采用独热码，则用 5 个触发器，但每个状态的译码只要一根线
answer: 面积优先选二进制，速度优先选独热码；FPGA 内部触发器富裕，通常选独热码
```

## 五、自测清单

- [ ] 能判断两个状态是否等价并说明合并的条件
- [ ] 能由状态数算出所需触发器个数
- [ ] 能说出二进制编码与独热码各自的取舍

```quiz
choice | 时序电路分析的第二步是 | 画状态图 ;; 求状态方程 ;; 列真值表 ;; 画波形 | B | 先写驱动方程，再代入得状态方程。
blank | 输出只依赖状态的电路称为 | Moore 型 ;; Moore | Mealy 型还依赖输入。
self | 说出时序分析的四步 | 驱动方程、状态方程、状态表、状态图与功能说明 | 核心是代入触发器特性方程。
```
