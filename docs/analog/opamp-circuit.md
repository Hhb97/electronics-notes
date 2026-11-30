---
level: 核心
summary: 比例、加减、积分与微分运算电路，用虚短虚断推导传递关系。
tags: [运算电路, 运放, 电路图]
---

# 比例、加减与积分微分电路

> [!ABSTRACT]
> - 反相比例电路增益为 $-R_f/R_1$，同相比例电路增益为 $1+R_f/R_1$。
> - 加减电路在反相端汇总多路输入。
> - 积分和微分电路把电阻换成电容或反过来。

## 一、比例电路

```svg
caption: 反相比例运算电路
<svg viewBox="0 0 340 170" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M30 60 H90" stroke="currentColor"/>
<path d="M90 60 H110" stroke="var(--muted)"/>
<rect x="70" y="50" width="26" height="20" stroke="var(--muted)"/>
<text x="60" y="46" font-size="11" fill="var(--muted)">R1</text>
<path d="M110 30 L110 140 L240 85 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="85" y="66" font-size="12">−</text>
<text x="85" y="126" font-size="12">+</text>
<path d="M110 115 V140 H240" stroke="var(--muted)"/>
<path d="M240 85 H300" stroke="var(--teal)"/>
<path d="M175 85 V40 H240 V85" stroke="var(--teal)"/>
<rect x="196" y="30" width="26" height="20" stroke="var(--teal)"/>
<text x="205" y="26" font-size="11" fill="var(--teal)">Rf</text>
<text x="258" y="75" font-size="11" fill="var(--teal)">vo</text>
<text x="15" y="55" font-size="11">vi</text>
</svg>
```

```defs
定义 | 反相比例 | 输入接反相端，同相端接地，增益为负
定义 | 同相比例 | 输入接同相端，反相端经电阻接地，增益为正
注意 | 虚地 | 反相电路中 $v_-\approx0$，称为虚地
```

```math
label: 比例电路增益
A_v=-\frac{R_f}{R_1}\quad(\text{反相}),\qquad A_v=1+\frac{R_f}{R_1}\quad(\text{同相})
```

```example
title: 推导反相比例增益
step: 虚断：流过 $R_1$ 的电流全部流向 $R_f$
step: 虚短：$v_-=v_+=0$，故 $i_1=v_i/R_1$
step: $v_o-0=-i_1R_f$
answer: $v_o=-\dfrac{R_f}{R_1}v_i$
```

## 二、加减电路

```defs
方法 | 反相加法 | 多路输入分别经电阻接反相端，输出为各输入的加权和取负
方法 | 减法电路 | 一路接同相端、一路接反相端，配合电阻匹配
注意 | 电阻匹配 | 为减小失调，常取平衡电阻
```

```math
label: 反相加法器
v_o=-R_f\left(\frac{v_1}{R_1}+\frac{v_2}{R_2}+\cdots\right)
```

```example
title: 加法器计算
step: $R_1=R_2=R_f=10\,\text{k}\Omega$
step: $v_1=2$V，$v_2=1$V
answer: $v_o=-(2+1)=-3$V
```

## 三、积分与微分

```defs
定义 | 积分电路 | 反馈元件为电容，输出是输入的积分
定义 | 微分电路 | 输入元件为电容，输出是输入的微分
注意 | 初始条件 | 积分电路输出与电容初始电压有关
```

```math
label: 积分与微分关系
v_o(t)=-\frac{1}{RC}\int v_i(t)\,dt,\qquad v_o(t)=-RC\frac{dv_i(t)}{dt}
```

```example
title: 方波变三角波
step: 积分电路输入为方波，正电平时输出线性下降
step: 负电平时输出线性上升
answer: 输出为三角波，斜率为 $-v_i/(RC)$
```

> [!CAUTION] 微分电路对噪声敏感
> 高频噪声会被放大，实际电路常加小电容或电阻做补偿。

```quiz
choice | 反相比例电路增益为 | $R_f/R_1$ ;; $-R_f/R_1$ ;; $1+R_f/R_1$ ;; $-1$ | B | 反相电路增益为负。
blank | 积分电路的反馈元件是 | 电容 ;; capacitor | 输入元件为电阻。
self | 说出虚地在反相电路中的作用 | 反相端电位近似为零，便于直接写电流方程 | 使 $i_1=v_i/R_1$。
```
