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
<svg viewBox="0 0 360 190" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M40 30 H180 V60" stroke="var(--muted)"/>
<path d="M90 60 V85 M150 60 V85" stroke="var(--accent)"/>
<path d="M82 100 H98 M142 100 H158" stroke="var(--accent)"/>
<text x="80" y="112" font-size="11" fill="var(--muted)">Rb1</text>
<text x="140" y="112" font-size="11" fill="var(--muted)">Rb2</text>
<path d="M120 105 H180" stroke="var(--accent)"/>
<path d="M180 50 V90" stroke="var(--teal)"/>
<path d="M180 90 L150 110 M180 90 L210 110" stroke="var(--teal)"/>
<path d="M150 110 V160 M210 110 V160" stroke="var(--teal)"/>
<path d="M210 45 V70 M210 70 L235 90 M210 70 L185 90" stroke="var(--muted)"/>
<path d="M235 90 V160" stroke="var(--muted)"/>
<path d="M235 45 H300" stroke="var(--muted)"/>
<text x="150" y="178" text-anchor="middle" font-size="11" fill="var(--muted)">Re</text>
<text x="235" y="178" text-anchor="middle" font-size="11" fill="var(--muted)">Rc</text>
<text x="120" y="24" font-size="11" fill="var(--muted)">Vcc</text>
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

```quiz
choice | Q 点偏低会导致 | 饱和失真 ;; 截止失真 ;; 无失真 ;; 频率失真 | B | Q 点太低时负半周进入截止区。
blank | 分压偏置中射极电阻的作用是 | 引入直流负反馈 ;; 稳定Q点 | 温度升高时抑制集电极电流。
self | 说出分压偏置稳定 Q 点的反馈过程 | 温度升高使 IC 增大，VE 升高，VBE 减小，IB 减小，从而抑制 IC | 这是直流负反馈。
```
