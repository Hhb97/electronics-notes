---
level: 进阶
summary: 建立时间、保持时间、时钟偏移与亚稳态，理解时序电路为什么「跑不快」。
tags: [时序分析, 亚稳态, 进阶]
---

# 时序分析与竞争冒险

> [!ABSTRACT]
> - 时序电路能否稳定工作，取决于信号是否满足建立与保持时间。
> - 最长组合逻辑路径决定最高时钟频率。
> - 异步信号跨时钟域需要用同步器降低亚稳态风险。

## 一、建立与保持时间

```svg
caption: 建立时间与保持时间示意
<svg viewBox="0 0 360 170" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
<path d="M40 60 H320" stroke="var(--muted)"/>
<path d="M180 40 V80" stroke="var(--accent)"/>
<text x="180" y="32" text-anchor="middle" font-size="11" fill="var(--accent)">时钟沿</text>
<path d="M120 100 H250" stroke="var(--teal)"/>
<path d="M120 95 V105 M250 95 V105" stroke="var(--teal)"/>
<path d="M120 120 H165" stroke="var(--muted)" stroke-dasharray="4 3"/>
<path d="M195 120 H250" stroke="var(--muted)" stroke-dasharray="4 3"/>
<text x="142" y="140" font-size="11" fill="var(--muted)">建立时间</text>
<text x="205" y="140" font-size="11" fill="var(--muted)">保持时间</text>
</svg>
```

```defs
定义 | 建立时间 $t_{su}$ | 时钟沿前数据必须稳定的最短时间
定义 | 保持时间 $t_h$ | 时钟沿后数据必须保持稳定的最短时间
定义 | 传播延迟 | 信号从输入到输出稳定所需时间
注意 | 违例后果 | 建立或保持时间不满足会导致亚稳态
```

```math
label: 最小时钟周期约束
T_{clk}\ge t_{pcq}+t_{comb}+t_{su}-t_{skew}
```

```example
title: 估算最高时钟频率
step: $t_{pcq}=0.2$ns，$t_{comb}=1.5$ns，$t_{su}=0.3$ns，偏斜忽略
step: 最小周期 $T=0.2+1.5+0.3=2.0$ns
answer: 最高频率约 500 MHz
```

## 二、时钟偏斜与亚稳态

```defs
定义 | 时钟偏斜 | 同一时钟到达不同触发器的时间差
定义 | 亚稳态 | 触发器无法在规定时间内确定输出 0 或 1
方法 | 两级同步器 | 异步输入经过两级触发器再使用
注意 | MTBF | 平均无故障时间随同步级数指数增加
```

```math
label: 同步器降低亚稳态风险
\text{异步信号}\to FF_1\to FF_2\to\text{后续逻辑}
```

```example
title: 按键输入为什么要同步
step: 按键按下时刻相对时钟是随机的
step: 直接送给状态机可能违反建立保持时间
step: 经过两级 D 触发器后，第二级输出已稳定
answer: 大幅降低亚稳态传播概率
```

## 三、竞争冒险

```defs
定义 | 竞争 | 信号经不同路径到达同一门，延迟不同
定义 | 冒险 | 竞争导致输出出现短暂毛刺
方法 | 加冗余项 | 在卡诺图上圈相邻项，消除临界竞争
注意 | 同步设计 | 用寄存器隔离组合逻辑，减少毛刺影响
```

> [!CAUTION] 仿真没毛刺不代表硬件没有
> 仿真常使用理想延迟模型，实际器件的传播延迟差异会产生毛刺。关键路径要做时序分析。

```quiz
choice | 建立时间是指 | 时钟沿后数据保持时间 ;; 时钟沿前数据必须稳定的时间 ;; 时钟周期 ;; 传播延迟 | B | 建立时间约束时钟沿之前的稳定性。
blank | 异步信号跨时钟域常用 | 两级同步器 ;; 同步器 | 降低亚稳态风险。
self | 说出最小时钟周期的组成部分 | 触发器传播延迟 + 组合逻辑延迟 + 建立时间 | 还要减去有利的时钟偏斜。
```
