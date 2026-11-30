---
level: 进阶
summary: 正弦波振荡的巴克豪森条件、RC 桥式振荡与 LC 振荡的起振原理。
tags: [振荡器, 正反馈, 电路图]
---

# 正弦波振荡电路

> [!ABSTRACT]
> - 振荡器不需要外部输入，靠正反馈自我维持。
> - 巴克豪森条件：环路增益幅值为 1、相移为 $2n\pi$。
> - RC 桥式适合低频，LC 谐振适合高频。

## 一、振荡条件

```svg
caption: 正反馈振荡环路
<svg viewBox="0 0 360 140" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<rect x="120" y="42" width="110" height="44" rx="8" stroke="var(--accent)"/>
<text x="175" y="69" text-anchor="middle" font-size="12">放大器 A</text>
<path d="M230 64 H300 V112 H60 V64 H120" stroke="var(--teal)"/>
<rect x="150" y="98" width="80" height="28" rx="6" stroke="var(--teal)"/>
<text x="190" y="117" text-anchor="middle" font-size="11">反馈网络 F</text>
<text x="255" y="58" font-size="11" fill="var(--muted)">输出</text>
</svg>
```

```defs
定义 | 巴克豪森条件 | $|AF|=1$ 且 $\varphi_A+\varphi_F=2n\pi$
注意 | 起振条件 | 起振时要求 $|AF|>1$，稳定后降到 1
注意 | 正反馈 | 振荡必须正反馈，负反馈用于稳定放大器
```

```math
label: 振荡条件
|AF|=1,\qquad \varphi_A+\varphi_F=2n\pi\ (n=0,1,2,\ldots)
```

```example
title: 判断能否振荡
step: 某电路放大倍数 $A=3$，反馈网络在 $f_0$ 处 $\beta=1/3$
step: 环路增益 $A\beta=1$
step: 若该频率下相移为 0
answer: 满足巴克豪森条件，可以振荡
```

## 二、RC 桥式振荡

```defs
定义 | 文氏桥 | RC 串并联选频网络，在 $f_0$ 处相移为零、反馈系数最大为 1/3
注意 | 增益要求 | 放大器增益略大于 3 才能起振
注意 | 稳幅 | 常用热敏电阻或二极管自动稳幅
```

```math
label: 文氏桥振荡频率
f_0=\frac{1}{2\pi RC},\qquad \beta(f_0)=\frac13
```

```example
title: 计算 RC 振荡频率
step: $R=10\,\text{k}\Omega$，$C=0.1\,\mu\text{F}$
step: $f_0=1/(2\pi\times10^4\times10^{-7})\approx159$Hz
answer: 振荡频率约 159 Hz
```

## 三、LC 振荡

```defs
定义 | LC 谐振 | 电感与电容交换能量，谐振频率由 $LC$ 决定
定义 | 三点式振荡 | 电容三点式与电感三点式，靠反馈绕组或电容分压
注意 | 适用频段 | LC 适合高频，RC 适合低频
```

```math
label: LC 谐振频率
f_0=\frac{1}{2\pi\sqrt{LC}}
```

> [!CAUTION] 起振与稳幅是两回事
> $|AF|>1$ 保证起振，但幅度会一直增长直到器件非线性限幅。实际电路需要稳幅环节避免严重失真。

```quiz
choice | 文氏桥反馈网络在振荡频率处反馈系数为 | 1 ;; 1/3 ;; 3 ;; 0 | B | 文氏桥在 $f_0$ 处 $\beta=1/3$。
blank | LC 振荡频率公式 $f_0=$ | $1/(2\\pi\\sqrt{LC})$ ;; 1/(2π√LC) | 由谐振条件得到。
self | 说出巴克豪森条件 | 环路增益幅值为 1，总相移为 $2n\\pi$ | 起振时幅值需略大于 1。
```
