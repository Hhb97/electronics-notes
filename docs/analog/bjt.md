---
level: 核心
summary: 双极型晶体管的结构、电流放大原理与三种组态，理解 β 与工作区域。
tags: [BJT, 晶体管, 放大]
---

# BJT 晶体管与放大原理

> [!ABSTRACT]
> - BJT 是电流控制电流器件，基极小电流控制集电极大电流。
> - 放大区满足发射结正偏、集电结反偏。
> - 三种组态：共射、共集、共基，特点各不相同。

## 一、结构与电流关系

```svg
caption: NPN 三极管符号与电流方向
<svg viewBox="0 0 340 160" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
<path d="M120 30 V62 M120 62 L80 92 M120 62 L160 92" stroke="var(--accent)"/>
<path d="M80 92 V130 M160 92 V130" stroke="var(--teal)"/>
<path d="M92 100 L80 92 L80 108" fill="var(--teal-soft)" stroke="var(--teal)"/>
<text x="62" y="140" font-size="12">发射极 E</text>
<text x="150" y="140" font-size="12">集电极 C</text>
<text x="132" y="28" font-size="12">基极 B</text>
<path d="M124 40 H210" stroke="var(--muted)" stroke-dasharray="4 3"/>
<text x="216" y="44" font-size="12" fill="var(--muted)">I_B 控制 I_C</text>
</svg>
```

```defs
定义 | BJT | 由两个 PN 结组成，分 NPN 与 PNP 两类
定义 | 电流放大系数 | $\beta=I_C/I_B$，典型值几十到几百
注意 | 放大区条件 | 发射结正偏、集电结反偏
注意 | 电流关系 | $I_E=I_C+I_B\approx I_C$
```

```math
label: BJT 电流关系
I_C=\beta I_B,\qquad I_E=(1+\beta)I_B\approx I_C
```

```example
title: 由基极电流求集电极电流
step: 某 NPN 管 $\beta=100$，基极电流 $I_B=20\,\mu\text{A}$
step: 假设工作在放大区
step: $I_C=\beta I_B=100\times20\,\mu\text{A}=2\,\text{mA}$
answer: 集电极电流约 2 mA，发射极电流约 2.02 mA
```

## 二、三种工作区域

```defs
定义 | 截止区 | 发射结反偏，$I_B\approx0$，管子相当于开路
定义 | 放大区 | 发射结正偏、集电结反偏，$I_C=\beta I_B$
定义 | 饱和区 | 两个结都正偏，$I_C$ 不再随 $I_B$ 增加
注意 | 开关应用 | 数字电路中 BJT 工作在截止与饱和，分别对应 0 和 1
```

```math
label: 工作区域判断（硅管）
V_{BE}\approx0.7\text{ V 且 }V_{CE}>V_{CE(sat)}\Rightarrow\text{放大区}
```

```example
title: 判断工作区域
step: 测得 $V_{BE}=0.7$V，$V_{CE}=0.2$V
step: 发射结正偏，说明已导通
step: $V_{CE}$ 很小，接近饱和压降 $V_{CE(sat)}\approx0.3$V
answer: 管子工作在饱和区
```

## 三、三种组态

```defs
定义 | 共射 | 发射极交流接地，电压与电流都放大，输出反相
定义 | 共集 | 集电极交流接地，电压增益接近 1，输入电阻高
定义 | 共基 | 基极交流接地，电流增益接近 1，高频特性好
```

| 组态 | 电压增益 | 电流增益 | 输入电阻 | 相位 |
| --- | --- | --- | --- | --- |
| 共射 | 大 | 大 | 中 | 反相 |
| 共集 | ≈1 | 大 | 高 | 同相 |
| 共基 | 大 | ≈1 | 低 | 同相 |

> [!TIP] 记住共集电极的用途
> 共集电路也叫射极输出器，电压增益接近 1 但带负载能力强，常用作缓冲级。

```quiz
choice | BJT 工作在放大区的条件是 | 两结都正偏 ;; 发射结正偏、集电结反偏 ;; 两结都反偏 ;; 发射结反偏 | B | 这是放大区的偏置条件。
blank | 电流放大系数 $\beta=$ | $I_C/I_B$ ;; Ic/Ib | 集电极电流与基极电流之比。
self | 说出共集电极电路的主要特点 | 电压增益接近 1、输入电阻高、输出电阻低、同相 | 常用作缓冲级。
```
