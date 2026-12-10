---
level: 衔接
summary: PN 结的形成、单向导电性与二极管的伏安特性，理解所有半导体器件的基础。
tags: [半导体, PN结, 二极管]
---

# 半导体与 PN 结

> [!ABSTRACT]
> - 本征半导体中电子与空穴成对出现；掺杂后形成 N 型或 P 型半导体。
> - PN 结的核心是耗尽层与内建电场，决定单向导电性。
> - 二极管就是 PN 结加封装和引线。

## 一、半导体基础

```defs
定义 | 本征半导体 | 纯净的硅或锗，电子-空穴对由热激发产生
定义 | N 型半导体 | 掺入五价元素，多数载流子是电子
定义 | P 型半导体 | 掺入三价元素，多数载流子是空穴
注意 | 多子与少子 | N 型多子为电子，P 型多子为空穴
```

```math
label: 载流子浓度关系（热平衡）
np=n_i^2,\qquad n_i\ \text{为本征载流子浓度}
```

```example
title: 判断导电类型
step: 硅中掺入磷（五价元素）
step: 每个磷原子多出一个电子，成为自由电子
answer: 形成 N 型半导体，多子是电子
```

## 二、PN 结

```svg
caption: PN 结与耗尽层示意
<svg viewBox="30 34 560 225" width="560" height="225" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="50" y="70" width="200" height="100" stroke="var(--accent)" fill="var(--accent-soft)"/>
<rect x="370" y="70" width="200" height="100" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="150" y="58" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">P 型（多子：空穴）</text>
<text x="470" y="58" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">N 型（多子：电子）</text>
<rect x="250" y="70" width="120" height="100" fill="none" stroke="var(--muted)" stroke-dasharray="5 4"/>
<text x="310" y="190" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">耗尽层</text>
<text x="310" y="208" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">内建电场阻止进一步扩散</text>
<path d="M70 120 L200 120" stroke="var(--accent)"/>
<path d="M200 120 L193 123.8 L193 116.2 Z" fill="var(--accent)" stroke="none"/>
<text x="70" y="110" font-size="12" fill="var(--accent)" stroke="none">空穴 →</text>
<path d="M540 120 L410 120" stroke="var(--teal)"/>
<path d="M410 120 L417 116.2 L417 123.8 Z" fill="var(--teal)" stroke="none"/>
<text x="474" y="110" font-size="12" fill="var(--teal)" stroke="none">← 电子</text>
<circle cx="276" cy="96" r="4" fill="var(--accent)" stroke="none"/>
<text x="276" y="88" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">+</text>
<circle cx="344" cy="146" r="4" fill="var(--teal)" stroke="none"/>
<text x="344" y="162" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">−</text>
<text x="310" y="246" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">正偏导通，反偏截止</text>
</svg>
```

```defs
定义 | 耗尽层 | P 与 N 交界面处多子扩散复合后留下的空间电荷区
定义 | 内建电场 | 由空间电荷区产生，方向从 N 指向 P
性质 | 单向导电 | 正偏时势垒降低导通，反偏时势垒升高截止
注意 | 正偏 | P 端电位高于 N 端，称为正向偏置
```

```math
label: 二极管伏安特性（肖克莱方程）
I=I_S\left(e^{V_D/(\eta V_T)}-1\right),\qquad V_T\approx26\,\text{mV}\ (\text{室温})
```

```example
title: 判断偏置状态
step: 二极管阳极接 +3V，阴极接 +1V
step: 阳极电位高于阴极，差值为 2V
answer: 正向偏置，硅二极管导通后压降约 0.7V
```

> [!TIP] 硅管与锗管
> 硅二极管导通压降约 0.7V，锗管约 0.3V。题目没特别说明时按硅管处理。

## 三、二极管主要参数

```defs
定义 | 最大整流电流 | 长期工作时允许通过的最大正向平均电流
定义 | 反向击穿电压 | 反向电压超过此值会击穿
注意 | 反向饱和电流 | 反偏时仍有很小的电流，随温度升高明显增大
```

把这些参数画到一条曲线上，三个工作区的关系就清楚了：

```svg
caption: 二极管伏安特性：导通、截止、击穿三段
<svg viewBox="24.5 19.5 560 271.5" width="560" height="271.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M70 150 L530 150" stroke="var(--muted)"/>
<path d="M530 150 L524 153.3 L524 146.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M330 252 L330 42" stroke="var(--muted)"/>
<path d="M330 42 L333.3 48 L326.7 48 Z" fill="var(--muted)" stroke="none"/>
<text x="536" y="155" font-size="12.5" fill="var(--muted)" stroke="none">V</text>
<text x="338" y="44" font-size="12.5" fill="var(--muted)" stroke="none">I</text>
<path d="M330 150 L356 149 L374 146 L386 138 L394 124 L400 104 L405 80 L409 56 L412 44" stroke="var(--accent)" stroke-width="2.2"/>
<path d="M330 150 L262 152 L196 153 L136 154 L122 156 L116 170 L112 200 L110 232" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M392 150 L392 128" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="398" y="166" font-size="11.5" fill="var(--accent)" stroke="none">0.7 V</text>
<path d="M116 150 L116 180" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="108" y="142" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="end">击穿电压</text>
<text x="440" y="100" font-size="12" fill="var(--accent)" stroke="none">正向导通</text>
<text x="222" y="186" font-size="11.5" fill="var(--muted)" stroke="none">反向截止：漏电流只有 μA 级</text>
<text x="104" y="248" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">反向击穿</text>
<text x="330" y="278" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">稳压管正是工作在击穿区；普通整流管进到这里就烧了</text>
</svg>
```

注意横轴正负两侧的尺度完全不同：正向几百毫伏就能过几十毫安，反向几十伏也只漏几微安。**所谓「单向导电」，是这个量级差异的通俗说法，而不是反向真的一点不通。**

曲线最左边那段陡降是击穿。普通整流管进到这里就烧了，而稳压管恰恰被设计成长期工作在击穿区——同一段曲线，一个是故障，一个是用法。

> [!CAUTION] 理想模型 vs 恒压降模型
> 粗略分析可用理想模型（导通压降为 0）；精确一点用恒压降模型（硅管 0.7V）。考试要看题目指定哪种。

## 四、温度会让参数漂移

PN 结的方程里藏着一个温度：$I_S$ 随温度指数增长，$V_{BE}$ 随温度线性下降。这两条决定了后面所有「工作点为什么跑掉」的题目。

```defs
定义 | 温度系数 | 硅管 $V_{BE}$ 约 $-2.2\ \text{mV}/^\circ\text{C}$，即温度每升 1 ℃，导通压降降 2.2 mV
性质 | 反向饱和电流 | 温度每升高 10 ℃，$I_S$ 约翻一倍，反向漏电明显变大
注意 | 稳压管的温度系数 | 低于 5 V 的稳压管为负温度系数，高于 6 V 为正，5 V 左右最稳
```

```math
label: 导通压降的温度修正
V_{BE}(T)\approx V_{BE}(25^\circ\text{C})-2.2\,\text{mV}\times(T-25)
```

```example
title: 温度升高后导通压降怎么变
step: 已知 25 ℃ 时 $V_{BE}=0.70\ \text{V}$，求 75 ℃ 时的值
step: 温差 $\Delta T=50\ ^\circ\text{C}$，压降变化 $-2.2\ \text{mV}\times50=-110\ \text{mV}$
answer: $V_{BE}(75\ ^\circ\text{C})\approx 0.70-0.11=0.59\ \text{V}$
```

温度升高时 $V_{BE}$ 变小，同样的基极电压下 $I_B$ 变大，$I_C$ 跟着变大——这就是后面「Q 点上移、容易饱和」的源头。

## 五、自测清单

- [ ] 能说出温度升高时 $V_{BE}$、$I_S$、$I_C$ 各自往哪个方向变
- [ ] 能估算 25 ℃ 到 75 ℃ 之间的 $V_{BE}$ 变化量
- [ ] 能解释为什么 5 V 左右的稳压管温度稳定性最好

```quiz
choice | PN 结正偏时 | 势垒升高 ;; 势垒降低导通 ;; 耗尽层变宽 ;; 无电流 | B | 正偏使内建电场被削弱，势垒降低。
blank | 室温下热电压 $V_T$ 约为 | 26 mV ;; 26毫伏 | 由 $kT/q$ 得到。
self | 说出硅管和锗管的典型导通压降 | 硅约 0.7V，锗约 0.3V | 常温下的经验值。
```
