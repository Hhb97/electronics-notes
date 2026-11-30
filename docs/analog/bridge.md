---
level: 衔接
summary: 模拟电子研究连续信号的放大与处理。这一页从电路基础出发，建立整门课的信号链地图。
tags: [衔接, 信号, 学习方法]
---

# 从电路基础到模拟电子

> [!ABSTRACT]
> - 电路基础关注「电压电流怎么算」，模电关注「信号怎么被放大和处理」。
> - 核心链条：传感器 → 放大 → 滤波 → 输出。
> - 学会看三件事：器件特性、直流通路、交流通路。

## 一、信号链长什么样

```svg
caption: 一个典型的模拟信号链
<svg viewBox="0 0 360 150" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<rect x="12" y="52" width="66" height="40" rx="8" stroke="var(--teal)"/>
<text x="45" y="76" text-anchor="middle" font-size="12">传感器</text>
<path d="M78 72 H106"/>
<rect x="106" y="52" width="66" height="40" rx="8" stroke="var(--accent)"/>
<text x="139" y="76" text-anchor="middle" font-size="12">放大器</text>
<path d="M172 72 H200"/>
<rect x="200" y="52" width="66" height="40" rx="8" stroke="var(--accent)"/>
<text x="233" y="76" text-anchor="middle" font-size="12">滤波器</text>
<path d="M266 72 H294"/>
<rect x="294" y="52" width="54" height="40" rx="8" stroke="var(--teal)"/>
<text x="321" y="76" text-anchor="middle" font-size="12">输出</text>
<path d="M45 100 V122 M139 100 V122 M233 100 V122 M321 100 V122" stroke="var(--muted)"/>
<text x="45" y="138" text-anchor="middle" font-size="11" fill="var(--muted)">弱信号</text>
<text x="139" y="138" text-anchor="middle" font-size="11" fill="var(--muted)">放大</text>
<text x="233" y="138" text-anchor="middle" font-size="11" fill="var(--muted)">去噪</text>
</svg>
```

```defs
定义 | 模拟信号 | 时间和幅度都连续变化的信号，如声音、温度、光照
定义 | 放大 | 用直流电源提供能量，使小信号变成大信号
注意 | 能量来源 | 放大的能量来自电源，不是凭空产生
注意 | 分析两通路 | 直流通路定静态工作点，交流通路定放大倍数
```

```math
label: 电压放大倍数
A_v=\frac{v_o}{v_i},\qquad P_o=A_v^2\frac{R_L}{R_i}P_i\ \text{（能量来自电源）}
```

```example
title: 从电路题到模电题
step: 电路基础题：给定电阻网络和电压源，求某节点电压
step: 模电题：给定放大电路和输入小信号，求输出波形和放大倍数
step: 共同点：仍用 KCL、KVL 和欧姆定律
step: 不同点：器件是非线性的，要先建立小信号模型
answer: 模电 = 电路基础 + 器件特性 + 小信号线性化
```

> [!TIP] 学习顺序
> 先掌握二极管与三极管的特性曲线，再学放大电路；运放部分可以独立成章，因为理想运放用「虚短虚断」就能分析。

## 二、三个必须养成的习惯

```defs
方法 | 标直流通路 | 电容视为开路，电感视为短路，分析静态工作点
方法 | 标交流通路 | 电容视为短路，直流电源视为接地，分析交流放大
注意 | 符号约定 | 大写表示直流量，小写表示交流瞬时量
```

```math
label: 信号符号约定
V_{CE}\ \text{直流偏置},\qquad v_{ce}\ \text{交流分量},\qquad v_{CE}=V_{CE}+v_{ce}
```

> [!CAUTION] 别把直流和交流混在一起算
> 静态工作点用直流等效电路，放大倍数用交流等效电路。混用会得到完全错误的结果。

```quiz
choice | 放大电路输出能量的来源是 | 输入信号 ;; 直流电源 ;; 电阻 ;; 电容 | B | 放大器用电源能量放大信号。
blank | 分析直流通路时，电容视为 | 开路 ;; 断路 | 直流下电容不导通。
self | 说出模电分析中的两条通路 | 直流通路求静态工作点，交流通路求放大倍数 | 分别对应大信号与小信号分析。
```
