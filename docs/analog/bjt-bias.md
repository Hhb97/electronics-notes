---
level: 核心
summary: 静态工作点的意义、固定偏置与分压偏置电路，以及温度漂移的抑制方法。
tags: [偏置, 静态工作点, 电路图]
---

# 静态工作点与偏置电路

> [!ABSTRACT]
> - 静态工作点 Q 决定无信号时晶体管的 $I_C$ 与 $V_{CE}$。
> - Q 点太低会截止失真，太高会饱和失真。
> - 分压偏置用负反馈稳定 Q 点，是最常用的偏置电路。

## 一、为什么需要偏置

```defs
定义 | 静态工作点 | 输入信号为零时晶体管的直流电流与电压，记作 Q
注意 | 设置目的 | 让晶体管在信号整个周期内都工作在放大区
注意 | 失真类型 | Q 点偏低产生截止失真，偏高产生饱和失真
```

```math
label: 静态工作点坐标
Q\left(I_{CQ},\ V_{CEQ}\right),\qquad V_{CEQ}=V_{CC}-I_{CQ}R_C
```

```example
title: 计算固定偏置的 Q 点
step: $V_{CC}=12$V，$R_B=300\,\text{k}\Omega$，$R_C=2\,\text{k}\Omega$，$\beta=50$
step: $I_{BQ}=(V_{CC}-V_{BE})/R_B=(12-0.7)/300\text{k}\approx37.7\,\mu\text{A}$
step: $I_{CQ}=\beta I_{BQ}\approx1.89\,\text{mA}$
step: $V_{CEQ}=12-1.89\text{m}\times2\text{k}\approx8.2$V
answer: Q 点为 $(1.89\text{mA},8.2\text{V})$
```

## 二、分压偏置电路

```svg
caption: 分压偏置共射电路
<svg viewBox="59.6 -13.6 560 326.6" width="560" height="326.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M120 40 L430 40" stroke="var(--muted)"/>
<text x="124" y="31" font-size="12" fill="var(--muted)" stroke="none">+Vcc</text>
<path d="M180 40 L180 88" stroke="var(--accent)"/>
<rect x="172" y="88" width="16" height="44" stroke="var(--accent)" fill="var(--surface)"/>
<text x="192" y="116" font-size="12" fill="var(--accent)" stroke="none">Rb1</text>
<path d="M180 132 L180 160" stroke="var(--accent)"/>
<circle cx="180" cy="160" r="3.4" fill="currentColor" stroke="none"/>
<rect x="172" y="196" width="16" height="44" stroke="var(--accent)" fill="var(--surface)"/>
<text x="192" y="224" font-size="12" fill="var(--accent)" stroke="none">Rb2</text>
<path d="M180 240 L180 250" stroke="var(--accent)"/>
<path d="M180 250 L180 259" stroke="var(--muted)"/>
<path d="M167 259 L193 259" stroke="var(--muted)"/>
<path d="M172 265 L188 265" stroke="var(--muted)"/>
<path d="M177 271 L183 271" stroke="var(--muted)"/>
<path d="M180 160 L255 160" stroke="var(--accent)"/>
<circle cx="287" cy="160" r="32" stroke="var(--accent)" fill="none"/>
<path d="M255 160 L281 160" stroke="var(--accent)"/>
<path d="M281 142 L281 178" stroke="var(--accent)" stroke-width="3.6"/>
<path d="M281 151 L302 129" stroke="var(--accent)"/>
<path d="M281 169 L302 191" stroke="var(--accent)"/>
<path d="M302 191 L302 191" stroke="var(--accent)"/>
<path d="M302 191 L302 191 L302 191 Z" fill="var(--accent)" stroke="none"/>
<path d="M297 183.5 L288.8 179.4 L296.1 174.5 Z" fill="var(--accent)" stroke="none"/>
<text x="244" y="146" font-size="12" fill="var(--accent)" stroke="none" text-anchor="end">VT1</text>
<path d="M302 129 L302 132" stroke="var(--teal)"/>
<rect x="294" y="88" width="16" height="44" stroke="var(--teal)" fill="var(--surface)"/>
<text x="316" y="116" font-size="12" fill="var(--teal)" stroke="none">Rc</text>
<path d="M302 88 L302 40" stroke="var(--teal)"/>
<circle cx="302" cy="40" r="3.4" fill="currentColor" stroke="none"/>
<circle cx="302" cy="132" r="3.4" fill="currentColor" stroke="none"/>
<path d="M302 132 L420 132" stroke="var(--teal)"/>
<path d="M436.5 120 L436.5 144" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M445.5 120 L445.5 144" stroke="var(--teal)" stroke-width="2.2"/>
<text x="441" y="108" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">C2</text>
<path d="M450 132 L560 132" stroke="var(--teal)"/>
<text x="566" y="137" font-size="12" fill="var(--teal)" stroke="none">vo</text>
<path d="M302 191 L302 206" stroke="var(--teal)"/>
<rect x="294" y="206" width="16" height="44" stroke="var(--teal)" fill="var(--surface)"/>
<text x="316" y="234" font-size="12" fill="var(--teal)" stroke="none">Re</text>
<path d="M302 250 L302 258" stroke="var(--teal)"/>
<path d="M302 258 L302 267" stroke="var(--muted)"/>
<path d="M289 267 L315 267" stroke="var(--muted)"/>
<path d="M294 273 L310 273" stroke="var(--muted)"/>
<path d="M299 279 L305 279" stroke="var(--muted)"/>
<text x="120" y="300" font-size="12" fill="var(--muted)" stroke="none">Rb1、Rb2 固定基极电位，Re 稳住工作点</text>
</svg>
```

```defs
定义 | 分压偏置 | 用两个电阻分压固定基极电位，发射极串电阻形成负反馈
注意 | 稳定条件 | $I_2\gg I_B$ 且 $V_B\gg V_{BE}$ 时，Q 点近似不受 $\beta$ 影响
注意 | 射极电阻 | $R_E$ 提供直流负反馈，温度升高时自动抑制 $I_C$
```

```math
label: 分压偏置的近似计算
V_B\approx V_{CC}\frac{R_{b2}}{R_{b1}+R_{b2}},\quad I_E\approx\frac{V_B-0.7}{R_E},\quad I_C\approx I_E
```

```example
title: 计算分压偏置 Q 点
step: $V_{CC}=12$V，$R_{b1}=20\,\text{k}$，$R_{b2}=10\,\text{k}$，$R_E=1\,\text{k}\Omega$
step: $V_B\approx12\times10/(20+10)=4$V
step: $I_E\approx(4-0.7)/1\text{k}=3.3$mA，$I_C\approx3.3$mA
answer: Q 点电流约 3.3 mA
```

> [!TIP] 为什么分压偏置稳定
> 温度升高使 $I_C$ 增大 → $V_E=I_ER_E$ 升高 → $V_{BE}=V_B-V_E$ 减小 → $I_B$ 减小 → 抑制 $I_C$ 继续增大。这就是直流负反馈。

## 三、分压偏置的工程取值

分压偏置不是「画个分压器就行」，两个电阻和一个发射极电阻的取值都有经验区间。记住这套取值，你就能在没给参数时自己设计一个能工作的偏置。

```defs
方法 | 十倍法则 | 分压电流 $I_2$ 取 $(5\sim10)I_B$，让基极电流几乎不影响分压结果
方法 | $V_B$ 的取值 | 取 $(3\sim5)V_{BE}$，即 2～3.5 V，留出足够的发射极压降给负反馈
方法 | 旁路电容 | $C_E$ 使 $R_e$ 在交流上短路，否则增益被 $R_e$ 压得很低
```

```math
label: 从目标 $I_C$ 反推电阻
V_B=\frac{R_{b2}}{R_{b1}+R_{b2}}V_{CC},\qquad I_E=\frac{V_B-V_{BE}}{R_e}\approx I_C
```

```example
title: 设计一个 $I_C\approx2\ \text{mA}$ 的偏置
step: 取 $V_{CC}=12\ \text{V}$，假设 $\beta=100$，则 $I_B=I_C/\beta=20\ \mu\text{A}$
step: 取 $I_2=10I_B=0.2\ \text{mA}$，$V_B=4\ \text{V}$，得 $R_{b2}=4/0.2=20\ \text{k}\Omega$
step: $R_{b1}=(12-4)/(0.2+0.02)\approx36\ \text{k}\Omega$，取标称 36 k
step: $R_e=(4-0.7)/2\ \text{mA}=1.65\ \text{k}\Omega$，取 1.6 k
answer: 实算 $V_B=4.3\ \text{V}$、$I_C\approx2.2\ \text{mA}$，再微调 $R_e$ 到 1.8 k 即可落到 2 mA
```

> [!TIP] 为什么这样取就稳
> $I_2$ 远大于 $I_B$，意味着 $V_B$ 基本由两个电阻决定，与 $\beta$ 无关；$R_e$ 又把 $I_C$ 的变化转成 $V_E$ 的变化反向抵消。两条加起来，$\beta$ 变一倍，$I_C$ 只变百分之几。

## 四、自测清单

- [ ] 能说出十倍法则的作用，并解释它为什么能削弱 β 的影响
- [ ] 能从目标 $I_C$ 反推 $R_{b1}$、$R_{b2}$、$R_e$ 的取值
- [ ] 能解释 $C_E$ 去掉后增益为什么会下降

```quiz
choice | Q 点偏低会导致 | 饱和失真 ;; 截止失真 ;; 无失真 ;; 频率失真 | B | Q 点太低时负半周进入截止区。
blank | 分压偏置中射极电阻的作用是 | 引入直流负反馈 ;; 稳定Q点 | 温度升高时抑制集电极电流。
self | 说出分压偏置稳定 Q 点的反馈过程 | 温度升高使 IC 增大，VE 升高，VBE 减小，IB 减小，从而抑制 IC | 这是直流负反馈。
```
