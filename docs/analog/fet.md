---
level: 进阶
summary: 场效应管的结构与转移特性，共源放大电路的分析，以及它与 BJT 的区别。
tags: [FET, 场效应管, 放大电路]
---

# 场效应管与放大电路

> [!ABSTRACT]
> - FET 是电压控制电流器件，栅极几乎不取电流。
> - 分结型与绝缘栅型（MOSFET），增强型 MOSFET 最常用。
> - 共源电路类似 BJT 的共射电路，电压放大且反相。

## 一、FET 基础

```svg
caption: N 沟道增强型 MOSFET 符号
<svg viewBox="31.8 80.9 560 190.1" width="560" height="190.1" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M254 150 L284 150" stroke="var(--teal)"/>
<path d="M284 118 L284 182" stroke="var(--teal)" stroke-width="2.6"/>
<path d="M300 118 L300 138" stroke="var(--teal)" stroke-width="3"/>
<path d="M300 144 L300 156" stroke="var(--teal)" stroke-width="3"/>
<path d="M300 162 L300 182" stroke="var(--teal)" stroke-width="3"/>
<path d="M300 128 L330 128" stroke="var(--teal)"/>
<path d="M330 128 L330 96" stroke="var(--teal)"/>
<path d="M300 172 L330 172" stroke="var(--teal)"/>
<path d="M330 172 L330 204" stroke="var(--teal)"/>
<path d="M300 150 L330 150" stroke="var(--teal)"/>
<path d="M330 150 L330 172" stroke="var(--teal)"/>
<path d="M303 150 L310 146.2 L310 153.8 Z" fill="var(--teal)" stroke="none"/>
<text x="250" y="156" font-size="13" fill="currentColor" stroke="none" text-anchor="end">G 栅极</text>
<text x="342" y="104" font-size="13" fill="var(--teal)" stroke="none">D 漏极</text>
<text x="342" y="208" font-size="13" fill="var(--teal)" stroke="none">S 源极</text>
<text x="250" y="106" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">绝缘层</text>
<text x="320" y="258" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">栅极加正压，感应出 N 沟道后导通</text>
</svg>
```

```defs
定义 | FET | 电场控制沟道导电能力的三端器件，栅极电流近似为零
定义 | 增强型 MOSFET | $V_{GS}=0$ 时无沟道，超过阈值电压才导通
定义 | 耗尽型 | $V_{GS}=0$ 时已有沟道
注意 | 与 BJT 区别 | FET 是电压控制，BJT 是电流控制；FET 输入电阻极高
```

```math
label: 增强型 MOSFET 的转移特性（饱和区）
I_D=\frac12 k_n (V_{GS}-V_{TH})^2,\qquad V_{GS}>V_{TH}
```

```example
title: 计算漏极电流
step: $k_n=0.5\,\text{mA/V}^2$，$V_{TH}=1$V，$V_{GS}=3$V
step: $I_D=\frac12\times0.5\times(3-1)^2=1$mA
answer: 漏极电流为 1 mA
```

## 二、共源放大电路

```defs
方法 | 电压增益 | $A_v=-g_m(R_D\parallel R_L)$
注意 | 跨导 | $g_m=2\sqrt{k_nI_D}$，由静态电流决定
注意 | 输入电阻 | 栅极近似不取电流，输入电阻极高
```

```math
label: 共源电路的电压增益
A_v=-g_m(R_D\parallel R_L),\qquad g_m=\frac{2I_D}{V_{GS}-V_{TH}}
```

```example
title: 计算共源增益
step: $I_D=1$mA，$V_{GS}-V_{TH}=2$V
step: $g_m=2\times1\text{mA}/2\text{V}=1$mS
step: $R_D\parallel R_L=5\,\text{k}\Omega$
answer: $A_v=-1\text{mS}\times5\text{k}\Omega=-5$
```

## 三、与 BJT 的对比

| 特性 | BJT | FET |
| --- | --- | --- |
| 控制方式 | 电流控制 | 电压控制 |
| 输入电阻 | 中 | 很高 |
| 主要载流子 | 多子与少子 | 多数载流子 |
| 温度稳定性 | 较差 | 较好 |

> [!CAUTION] MOSFET 栅极怕静电
> 绝缘栅极非常薄，静电可能击穿。实际操作中要接地手腕带，教学模型里不用过分纠结。

```quiz
choice | FET 属于哪种控制器件 | 电流控制 ;; 电压控制 ;; 电阻控制 ;; 功率控制 | B | 栅极电压控制漏极电流。
blank | 共源电路电压增益公式为 | $-g_m(R_D\\parallel R_L)$ ;; -gm(RD//RL) | 与共射电路形式类似。
self | 说出 FET 相对 BJT 的两个优势 | 输入电阻高、温度稳定性好 | 另外功耗也较低。
```
