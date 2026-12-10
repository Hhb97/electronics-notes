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
<svg viewBox="35 15.1 560 283.9" width="560" height="283.9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="240" y="52" width="60" height="140" fill="var(--accent-soft)" stroke="none"/>
<rect x="300" y="52" width="50" height="140" fill="var(--teal-soft)" stroke="none"/>
<text x="70" y="102" font-size="12" fill="var(--muted)" stroke="none">CLK</text>
<text x="70" y="176" font-size="12" fill="var(--muted)" stroke="none">D</text>
<path d="M120 100 L300 100 L300 56 L560 56" stroke="currentColor" stroke-width="2"/>
<path d="M300 56 L300 236" stroke="var(--muted)" stroke-dasharray="4 4"/>
<path d="M120 172 L188 172 L234 132 L560 132" stroke="var(--teal)" stroke-width="2"/>
<text x="300" y="40" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">时钟沿</text>
<text x="184" y="116" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">数据变化</text>
<path d="M186 120 L196 130" stroke="var(--muted)"/>
<path d="M196 130 L190.5 128.4 L194.4 124.5 Z" fill="var(--muted)" stroke="none"/>
<path d="M240 240 L300 240" stroke="var(--accent)"/>
<path d="M300 240 L294 243.3 L294 236.7 Z" fill="var(--accent)" stroke="none"/>
<path d="M300 240 L350 240" stroke="var(--teal)"/>
<path d="M350 240 L344 243.3 L344 236.7 Z" fill="var(--teal)" stroke="none"/>
<text x="268" y="232" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">t_su</text>
<text x="327" y="232" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">t_h</text>
<text x="120" y="286" font-size="12" fill="var(--muted)" stroke="none">t_su 建立时间，t_h 保持时间：这段时间里数据必须已经稳定</text>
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

## 四、最高时钟频率怎么估

时序分析最终都落到一个不等式上：时钟周期必须大于信号从上一级触发器出发、穿过组合逻辑、到达下一级触发器并稳定下来所需的全部时间。

```defs
公式 | 建立时间约束 | $T_{clk}\ge t_{cq}+t_{comb}+t_{su}+t_{skew}$
公式 | 保持时间约束 | $t_{cq}+t_{comb,\min}\ge t_h+t_{skew}$，与频率无关，改时钟救不了
方法 | 流水线 | 把长组合路径切两段，用寄存器换频率
```

```math
label: 建立时间约束
T_{clk}\ge t_{cq}+t_{comb}+t_{su}+t_{skew}
```

```example
title: 估算一个同步电路的最高频率
step: $t_{cq}=5\ \text{ns}$，$t_{comb}=12\ \text{ns}$，$t_{su}=2\ \text{ns}$，$t_{skew}=1\ \text{ns}$
step: $T_{clk}\ge5+12+2+1=20\ \text{ns}$
step: $f_{\max}=1/20\ \text{ns}=50\ \text{MHz}$
answer: 若把组合逻辑切成两段各 6 ns，则 $T_{clk}\ge14\ \text{ns}$，频率提到约 71 MHz
```

```svg
caption: 一个时钟周期的时间预算
<svg viewBox="95 33.8 560 231.1" width="560" height="231.1" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="130" y="90" width="70" height="40" rx="4" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="165" y="115" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">Tcq</text>
<rect x="200" y="90" width="230" height="40" rx="4" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="315" y="115" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">T 组合逻辑</text>
<rect x="430" y="90" width="60" height="40" rx="4" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="460" y="115" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">Tsetup</text>
<rect x="490" y="90" width="50" height="40" rx="4" stroke="var(--muted)" fill="var(--surface)"/>
<text x="515" y="115" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">Tskew</text>
<rect x="540" y="90" width="80" height="40" rx="4" fill="none" stroke="var(--muted)" stroke-dasharray="5 4"/>
<text x="580" y="115" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">余量</text>
<path d="M130 66 L620 66" stroke="var(--muted)"/>
<path d="M130 60 L130 72" stroke="var(--muted)"/>
<path d="M620 60 L620 72" stroke="var(--muted)"/>
<text x="375" y="54" font-size="12" fill="currentColor" stroke="none" text-anchor="middle">Tclk = 1 / fmax</text>
<text x="375" y="172" font-size="14" fill="var(--accent)" stroke="none" text-anchor="middle">Tclk ≥ Tcq + T组合 + Tsetup + Tskew</text>
<text x="375" y="204" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">想提速只有三条路：缩短组合路径（打拍或简化逻辑）、换更快的器件、压低 skew</text>
<text x="375" y="228" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">余量变成负数就是建立时间违例——后果不是变慢，是直接采到错的数据</text>
<text x="375" y="252" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">保持时间违例则与频率无关，降频也救不了，只能去改路径延迟</text>
</svg>
```

把一个时钟周期摊开看，它要装下四段固定开销：触发器把数据送出来的 $t_{cq}$、组合逻辑的传播延迟、下一级触发器要求的 $t_{su}$，再加上时钟到达两级的偏差 $t_{skew}$。剩下的才是余量。

这张图也直接给出了提速的三条路：**缩短组合路径**（切成两段打一拍，或者简化逻辑）、**换更快的器件**（减小 $t_{cq}$ 和 $t_{su}$）、**压低 skew**（时钟树布局）。其中第一条效果最明显，也是流水线存在的理由。

> [!CAUTION] 保持时间违例不能靠降频解决
> 建立时间违例降频就消失，保持时间违例在更低的频率下更严重。看到「降频后反而出错」，先怀疑保持时间。

## 五、自测清单

- [ ] 能写出建立时间约束的四个组成项，并指出哪一项可以靠改设计减小
- [ ] 能说明为什么保持时间违例与时钟频率无关
- [ ] 能估算流水线切分后的频率提升

```quiz
choice | 建立时间是指 | 时钟沿后数据保持时间 ;; 时钟沿前数据必须稳定的时间 ;; 时钟周期 ;; 传播延迟 | B | 建立时间约束时钟沿之前的稳定性。
blank | 异步信号跨时钟域常用 | 两级同步器 ;; 同步器 | 降低亚稳态风险。
self | 说出最小时钟周期的组成部分 | 触发器传播延迟 + 组合逻辑延迟 + 建立时间 | 还要减去有利的时钟偏斜。
```
