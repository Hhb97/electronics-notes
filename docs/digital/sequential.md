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
<svg viewBox="0 0 360 140" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<rect x="10" y="45" width="76" height="40" rx="8" stroke="var(--accent)"/>
<text x="48" y="70" text-anchor="middle" font-size="11">驱动方程</text>
<path d="M86 65 H102"/>
<rect x="102" y="45" width="76" height="40" rx="8" stroke="var(--accent)"/>
<text x="140" y="70" text-anchor="middle" font-size="11">状态方程</text>
<path d="M178 65 H194"/>
<rect x="194" y="45" width="76" height="40" rx="8" stroke="var(--teal)"/>
<text x="232" y="70" text-anchor="middle" font-size="11">状态表</text>
<path d="M270 65 H286"/>
<rect x="286" y="45" width="64" height="40" rx="8" stroke="var(--teal)"/>
<text x="318" y="70" text-anchor="middle" font-size="11">状态图</text>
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

```quiz
choice | 时序电路分析的第二步是 | 画状态图 ;; 求状态方程 ;; 列真值表 ;; 画波形 | B | 先写驱动方程，再代入得状态方程。
blank | 输出只依赖状态的电路称为 | Moore 型 ;; Moore | Mealy 型还依赖输入。
self | 说出时序分析的四步 | 驱动方程、状态方程、状态表、状态图与功能说明 | 核心是代入触发器特性方程。
```
