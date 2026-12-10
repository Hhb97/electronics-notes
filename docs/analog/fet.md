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

## 四、MOS 的两个常用身份

场效应管不只是「另一种三极管」。在实际电路里它更常以两种身份出现：开关和恒流源。这两个用法几乎覆盖了 MOS 的全部工程场景。

这两个身份其实对应输出特性上的两个区：

```svg
caption: 两个工作区，对应 MOS 的两种用法
<svg viewBox="20.7 20.4 560 270.6" width="560" height="270.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M110 220 L480 220" stroke="var(--muted)"/>
<path d="M480 220 L474 223.3 L474 216.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M110 220 L110 42" stroke="var(--muted)"/>
<path d="M110 42 L113.3 48 L106.7 48 Z" fill="var(--muted)" stroke="none"/>
<text x="486" y="225" font-size="12" fill="var(--muted)" stroke="none">VDS</text>
<text x="118" y="44" font-size="12" fill="var(--muted)" stroke="none">ID</text>
<path d="M110 220 L128 212 L140 208 L148 206 L240 205 L350 204 L450 203" stroke="var(--teal)"/>
<text x="456" y="207" font-size="11" fill="var(--teal)" stroke="none">VGS 小</text>
<path d="M110 220 L136 196 L158 180 L176 174 L260 172 L360 170 L450 168" stroke="var(--teal)"/>
<text x="456" y="172" font-size="11" fill="var(--teal)" stroke="none">VGS ↑</text>
<path d="M110 220 L146 186 L178 150 L212 130 L300 127 L380 124 L450 121" stroke="var(--teal)"/>
<text x="456" y="125" font-size="11" fill="var(--teal)" stroke="none">VGS 大</text>
<path d="M110 220 L148 207 L176 175 L212 131 L236 94 L248 72" stroke="var(--muted)" stroke-dasharray="5 4"/>
<text x="150" y="250" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">可变电阻区 → 当开关</text>
<text x="360" y="250" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">饱和区 → 当恒流源</text>
<text x="290" y="278" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">同一只 MOS，落在哪个区决定了它扮演什么角色</text>
</svg>
```

**作开关时走左边的可变电阻区。** 栅压拉满，管子落在靠近原点的陡峭段，$V_{DS}$ 很小、等效电阻只有几十毫欧，功耗 $I_D^2R_{DS(on)}$ 也就很低。开关管的数据手册主推 $R_{DS(on)}$ 就是这个道理。

**作恒流源时走右边的饱和区。** 曲线在这里近似水平，$I_D$ 几乎只由 $V_{GS}$ 决定而与 $V_{DS}$ 无关，所以能当偏置电流源或有源负载用。

最怕的是落在两个区中间：开关没完全导通，$V_{DS}$ 和 $I_D$ 同时都不小，功耗瞬间上去——这就是开关管栅极驱动不足时会发烫甚至烧毁的原因。

```defs
方法 | 作开关 | 栅压足够高时 $R_{DS(on)}$ 只有几十毫欧，等效为一根导线；栅压为 0 时等效为断开
方法 | 作恒流源 | 栅极电压固定、源极串电阻，$I_D$ 由 $V_{GS}$ 决定而与负载无关，可做偏置电流或有源负载
方法 | 电流镜 | 两只管子栅源并联，输出电流按 $W/L$ 比例复制参考电流
```

```math
label: 饱和区电流（恒流源的工作区）
I_D=\frac{1}{2}k_n(V_{GS}-V_{TH})^2(1+\lambda V_{DS})
```

```example
title: 用 NMOS 驱动一只 LED
step: $V_{DD}=5\ \text{V}$，LED 正向压降 2 V、额定 10 mA，MOS 导通压降约 0.2 V
step: 限流电阻 $R=(5-2-0.2)/10\ \text{mA}=280\ \Omega$
step: 栅极加 3.3 V 逻辑高电平，$V_{TH}=1.5\ \text{V}$，$V_{GS}-V_{TH}=1.8\ \text{V}$ 足以完全导通
answer: 取 $R=270\ \Omega$；若用 BJT 驱动则要额外串基极电阻，MOS 只要电压、几乎不取电流
```

## 五、自测清单

- [ ] 能说出 MOS 作开关和作恒流源时分别工作在哪个区
- [ ] 能计算驱动 LED 时的限流电阻
- [ ] 能解释为什么 MCU 的 IO 口直接驱动 MOS 栅极几乎不消耗电流

```quiz
choice | FET 属于哪种控制器件 | 电流控制 ;; 电压控制 ;; 电阻控制 ;; 功率控制 | B | 栅极电压控制漏极电流。
blank | 共源电路电压增益公式为 | $-g_m(R_D\\parallel R_L)$ ;; -gm(RD//RL) | 与共射电路形式类似。
self | 说出 FET 相对 BJT 的两个优势 | 输入电阻高、温度稳定性好 | 另外功耗也较低。
```
