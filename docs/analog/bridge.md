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
<svg viewBox="21.5 25.4 603.6 168" width="603.6" height="168" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="40" y="80" width="120" height="64" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="100" y="116.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">传感器</text>
<rect x="190" y="80" width="120" height="64" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="250" y="116.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">放大器</text>
<path d="M160 112 L186 112" stroke="currentColor"/>
<path d="M186 112 L179 115.8 L179 108.2 Z" fill="currentColor" stroke="none"/>
<rect x="340" y="80" width="120" height="64" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="400" y="116.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">滤波器</text>
<path d="M310 112 L336 112" stroke="currentColor"/>
<path d="M336 112 L329 115.8 L329 108.2 Z" fill="currentColor" stroke="none"/>
<rect x="490" y="80" width="120" height="64" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="550" y="116.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">输出</text>
<path d="M460 112 L486 112" stroke="currentColor"/>
<path d="M486 112 L479 115.8 L479 108.2 Z" fill="currentColor" stroke="none"/>
<path d="M100 144 L100 162" stroke="var(--muted)" stroke-dasharray="3 4"/>
<text x="100" y="178" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">弱信号 mV 级</text>
<path d="M250 144 L250 162" stroke="var(--muted)" stroke-dasharray="3 4"/>
<text x="250" y="178" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">提高幅度</text>
<path d="M400 144 L400 162" stroke="var(--muted)" stroke-dasharray="3 4"/>
<text x="400" y="178" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">抑制噪声</text>
<path d="M550 144 L550 162" stroke="var(--muted)" stroke-dasharray="3 4"/>
<text x="550" y="178" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">送 ADC 采样</text>
<text x="40" y="46" font-size="12.5" fill="var(--muted)" stroke="none">模拟信号链：每一级只负责一件事</text>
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

## 三、同一个电路要算三遍

模电题目之所以显得乱，是因为同一张原理图要用三种眼光看三遍。三张图的关键差别只有一句话：**电容当什么**。

```defs
方法 | 直流通路 | 电容开路、电感短路，只留 $V_{CC}$ 与电阻，用来求 $I_C$、$V_{CE}$
方法 | 交流通路 | 电容短路、直流电源接地，换成小信号模型，用来求 $A_v$、$R_i$、$R_o$
方法 | 瞬态过程 | 电容电感都保留，解一阶或二阶微分方程，用来看波形怎么变
```

```math
label: 频率决定该用哪张图
f=0\ \Rightarrow\ \text{直流通路};\qquad f\ \text{中频}\ \Rightarrow\ \text{交流通路};\qquad f\ \text{极低或极高}\ \Rightarrow\ \text{瞬态}
```

> 拿到题先问自己一句：题目问的是「能不能放大」「放大多少」还是「波形怎么变」？答案直接决定画哪张图。

## 四、自测清单

- [ ] 能画出共射电路的直流通路和交流通路，并说出耦合电容在两图中各自当什么
- [ ] 能解释为什么「求最大不失真输出幅度」必须同时用直流通路和交流通路
- [ ] 能说出交流通路里 $V_{CC}$ 为什么画成接地

```quiz
choice | 放大电路输出能量的来源是 | 输入信号 ;; 直流电源 ;; 电阻 ;; 电容 | B | 放大器用电源能量放大信号。
blank | 分析直流通路时，电容视为 | 开路 ;; 断路 | 直流下电容不导通。
self | 说出模电分析中的两条通路 | 直流通路求静态工作点，交流通路求放大倍数 | 分别对应大信号与小信号分析。
```
