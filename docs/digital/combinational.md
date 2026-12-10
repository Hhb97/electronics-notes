---
level: 核心
summary: 组合逻辑电路的分析与设计流程，从逻辑图到表达式、真值表再回到电路。
tags: [组合逻辑, 分析设计, 电路图]
---

# 组合逻辑电路分析

> [!ABSTRACT]
> - 组合逻辑的输出只由当前输入决定。
> - 分析流程：逻辑图 → 逐级写表达式 → 化简 → 真值表 → 说明功能。
> - 设计流程反过来：需求 → 真值表 → 表达式 → 化简 → 逻辑图。

## 一、分析流程

```svg
caption: 组合逻辑分析的四步流程
<svg viewBox="4.9 46.9 656.8 128.1" width="656.8" height="128.1" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="20" y="62" width="132" height="58" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="86" y="95.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">逻辑图</text>
<rect x="186" y="62" width="132" height="58" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="252" y="95.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">写表达式</text>
<path d="M158 91 L180 91" stroke="currentColor"/>
<path d="M180 91 L173 94.8 L173 87.2 Z" fill="currentColor" stroke="none"/>
<rect x="352" y="62" width="132" height="58" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="418" y="95.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">化简</text>
<path d="M324 91 L346 91" stroke="currentColor"/>
<path d="M346 91 L339 94.8 L339 87.2 Z" fill="currentColor" stroke="none"/>
<rect x="518" y="62" width="132" height="58" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="584" y="95.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">列真值表</text>
<path d="M490 91 L512 91" stroke="currentColor"/>
<path d="M512 91 L505 94.8 L505 87.2 Z" fill="currentColor" stroke="none"/>
<text x="20" y="162" font-size="12" fill="var(--muted)" stroke="none">从连接关系推到输入与输出的对应关系</text>
</svg>
```

```defs
方法 | 逐级标记 | 在逻辑图每个门的输出端写中间变量
方法 | 代入消元 | 把中间变量逐级代入，得到最终输出的表达式
注意 | 化简目标 | 减少门数和输入端数，便于实际实现
```

```math
label: 分析示例的表达式链
Y_1=\overline{AB},\quad Y_2=\overline{Y_1},\quad Y=Y_2\oplus C
```

```example
title: 分析一个两级电路
step: 第一级是与非门，$Y_1=\overline{AB}$
step: 第二级把 $Y_1$ 接非门，$Y_2=AB$
step: 输出 $Y=Y_2+BC=AB+BC$
answer: 该电路实现 $Y=AB+BC$
```

## 二、设计流程

```defs
方法 | 列真值表 | 根据需求列出所有输入组合和期望输出
方法 | 写最小项 | 输出为 1 的每一行对应一个最小项
方法 | 卡诺图化简 | 用相邻项合并，得到最简与或式
注意 | 无关项 | 不可能出现的输入组合可当作 0 或 1，帮助化简
```

```math
label: 最小项表达式
Y=\sum m_i=\overline A\overline B C+\overline A B\overline C+\cdots
```

```example
title: 设计一个判奇电路
step: 三个输入 A、B、C，输出为 1 当输入中 1 的个数为奇数
step: 真值表中输出为 1 的行为 001、010、100、111
step: 写表达式 $Y=\overline A\overline B C+\overline A B\overline C+A\overline B\overline C+ABC$
answer: 化简后 $Y=A\oplus B\oplus C$
```

## 三、竞争冒险

```defs
定义 | 竞争 | 同一信号经不同路径到达，延迟不同
定义 | 冒险 | 竞争导致输出出现短暂错误毛刺
注意 | 发现方法 | 表达式中出现 $A+\overline A$ 或 $A\cdot\overline A$ 时可能有冒险
注意 | 消除方法 | 加冗余项、加滤波电容或改用同步设计
```

```svg
caption: 两条路径延迟不同，交界处冒出毛刺
<svg viewBox="-13 41.8 560 289" width="560" height="289" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="80" font-size="12" fill="var(--muted)" stroke="none">A</text>
<text x="40" y="160" font-size="12" fill="var(--muted)" stroke="none">非 A</text>
<text x="40" y="240" font-size="12" fill="var(--muted)" stroke="none">F = A · 非 A</text>
<path d="M130 96 L250 96 L250 56 L490 56" stroke="var(--accent)" stroke-width="2.2"/>
<path d="M130 136 L280 136 L280 176 L490 176" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M130 256 L250 256 L250 216 L280 216 L280 256 L490 256" stroke="var(--muted)" stroke-width="2.2"/>
<path d="M250 196 L280 196" stroke="var(--teal)"/>
<text x="265" y="192" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">门延迟</text>
<text x="292" y="222" font-size="11" fill="var(--teal)" stroke="none">毛刺</text>
<text x="300" y="296" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">理论上 A · 非A 恒等于 0，但两条路径延迟不同，交界处会冒出一个毛刺</text>
<text x="300" y="318" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">消除办法：补冗余项、加滤波，或者改用同步时序让毛刺落在采样时刻之外</text>
</svg>
```

毛刺的来源就是这张图：同一个 A 走「直通」和「经过非门」两条路，后者慢了一个门延迟。在这段时间差里，A 和非 A **同时为高**，于是 $F=A\cdot\bar A$ 短暂地等于 1，尽管按真值表它应该恒为 0。

> [!CAUTION] 真值表正确不代表实际电路无毛刺
> 组合逻辑的稳态输出对，但切换瞬间可能有窄脉冲。时序电路要特别小心。

要不要管它，取决于下游怎么用：接到纯组合逻辑后面通常无所谓，稳定后结果就对了；但接到触发器的时钟端或异步清零端，一个毛刺就足以让状态机跳到错误状态。这也是为什么**时钟信号绝不能由组合逻辑产生**。

## 四、卡诺图与无关项

真值表能写对，但不一定最简。卡诺图把「相邻最小项只差一位」画成几何相邻，一眼就能看出哪两项能合并。无关项则是设计者送的礼物：取 0 取 1 都行，哪种让圈更大就取哪种。

```defs
方法 | 圈的规则 | 只能圈 $1$、$2$、$4$、$8$ 个格，圈越大项越少，可重复覆盖
方法 | 无关项 | 输入组合不会出现时标 $\times$，可以当 1 用，用来凑大圈
注意 | 每个 1 都要被圈到 | 无关项可以不用，但真实的 1 不能漏
```

```example
title: 带无关项的化简
step: $Y=\sum m(0,2,4,5,6)$，无关项 $d(1,3)$
step: 圈 $B=0$ 的四个格（0、1、4、5），其中 1 是无关项，得到 $\bar B$
step: 圈 $C=0$ 的四个格（0、2、4、6），得到 $\bar C$
step: 五项全被覆盖，多余项消掉
answer: $Y=\bar B+\bar C=\overline{BC}$，一个与非门就够了
```

> [!TIP] 化简完先反算
> 把化简结果代回几个最小项验证一遍，尤其是被无关项「借」过的那些格，防止圈错方向。

## 五、自测清单

- [ ] 能画出三变量卡诺图并圈出 $B=0$ 这样的整行
- [ ] 能说明无关项什么时候可以当 1 用、什么时候不能
- [ ] 能把化简结果代回最小项做一次自检

```quiz
choice | 组合逻辑电路分析的第一步是 | 列真值表 ;; 从逻辑图逐级写表达式 ;; 画波形 ;; 化简 | B | 先写表达式，再化简成真值表。
blank | 三个输入判奇电路的表达式为 | $A\\oplus B\\oplus C$ ;; A⊕B⊕C | 奇数个 1 时输出 1。
self | 说出组合逻辑设计与分析的流程差异 | 分析从电路到表达式到功能；设计从功能到真值表到电路 | 两者互为逆过程。
```
