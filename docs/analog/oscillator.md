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
<svg viewBox="-10.6 64.9 560 196.1" width="560" height="196.1" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M40 110 L128 110" stroke="currentColor"/>
<path d="M128 110 L121 113.8 L121 106.2 Z" fill="currentColor" stroke="none"/>
<text x="40" y="100" font-size="11" fill="var(--muted)" stroke="none">起振</text>
<rect x="132" y="80" width="140" height="60" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="202" y="114.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">放大器 A</text>
<circle cx="100" cy="110" r="3.4" fill="currentColor" stroke="none"/>
<path d="M100 110 L100 200" stroke="var(--teal)"/>
<path d="M272 110 L470 110" stroke="var(--teal)"/>
<circle cx="470" cy="110" r="3.4" fill="currentColor" stroke="none"/>
<text x="482" y="104" font-size="12" fill="var(--teal)" stroke="none">u_o</text>
<rect x="300" y="174" width="124" height="52" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="362" y="204.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">反馈网络 F</text>
<path d="M470 110 L470 200 L424 200" stroke="var(--teal)"/>
<path d="M300 200 L100 200" stroke="var(--teal)"/>
<path d="M100 178 L100 132" stroke="var(--teal)"/>
<path d="M100 132 L103.8 139 L96.2 139 Z" fill="var(--teal)" stroke="none"/>
<text x="250" y="248" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">反馈与原输入同相相加</text>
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

## 四、频率稳定度与晶体

振荡器真正的难点不是「振起来」，而是「振在什么频率、能稳多久」。RC 振荡器的频率随温度和元件精度漂移，要做到 ppm 级只能用晶体。

```defs
定义 | 石英晶体 | 利用压电效应的高 $Q$ 谐振器，$Q$ 可达 $10^4\sim10^6$，频率稳定度约 $10^{-5}$
方法 | 起振与稳幅 | 起振时环路增益略大于 1，振幅变大后由非线性环节把增益压回 1
注意 | 晶体两个谐振点 | 串联谐振与并联谐振频率极近，接在电路不同位置表现不同
```

```math
label: 两种常见振荡器的频率
f_0=\frac{1}{2\pi RC}\ (\text{文氏桥}),\qquad
f_0=\frac{1}{2\pi\sqrt{LC}}\ (\text{LC 振荡})
```

```example
title: 文氏桥的 1 kHz 怎么配
step: 文氏桥正反馈网络要求 $R$、$C$ 构成串联与并联两臂，$f_0=1/(2\pi RC)$
step: 取 $C=10\ \text{nF}$，则 $R=1/(2\pi\times10^3\times10^{-8})\approx15.9\ \text{k}\Omega$
step: 同相增益需为 3，取 $R_1=10\ \text{k}\Omega$、$R_f=20\ \text{k}\Omega$
answer: 取 16 k + 10 nF 得 995 Hz；实际用 1% 金属膜电阻，误差主要来自电容
```

## 五、自测清单

- [ ] 能说出巴克豪森条件的两条内容，并区分「起振」与「稳幅」
- [ ] 能用 $R$、$C$ 算出文氏桥的振荡频率
- [ ] 能解释晶体振荡器为什么频率稳定度高

```quiz
choice | 文氏桥反馈网络在振荡频率处反馈系数为 | 1 ;; 1/3 ;; 3 ;; 0 | B | 文氏桥在 $f_0$ 处 $\beta=1/3$。
blank | LC 振荡频率公式 $f_0=$ | $1/(2\\pi\\sqrt{LC})$ ;; 1/(2π√LC) | 由谐振条件得到。
self | 说出巴克豪森条件 | 环路增益幅值为 1，总相移为 $2n\\pi$ | 起振时幅值需略大于 1。
```
