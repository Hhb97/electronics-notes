---
level: 进阶
summary: 负反馈的四种组态、反馈深度与对放大电路性能的改善。
tags: [反馈, 负反馈, 电路图]
---

# 反馈放大电路

> [!ABSTRACT]
> - 反馈把输出量的一部分送回输入端，负反馈能稳定增益、改善性能。
> - 四种组态：电压串联、电压并联、电流串联、电流并联。
> - 反馈深度 $1+AF$ 决定性能改善的程度。

## 一、反馈的基本概念

```svg
caption: 负反馈框图
<svg viewBox="-22.4 50 560 183.4" width="560" height="183.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<circle cx="96" cy="110" r="19" stroke="currentColor" fill="var(--surface)"/>
<text x="84" y="105" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">+</text>
<text x="106" y="125" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">−</text>
<path d="M24 110 L74 110" stroke="currentColor"/>
<path d="M74 110 L67 113.8 L67 106.2 Z" fill="currentColor" stroke="none"/>
<text x="24" y="100" font-size="12" fill="var(--muted)" stroke="none">xi</text>
<rect x="152" y="80" width="140" height="60" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="222" y="114.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">基本放大 A</text>
<path d="M115 110 L148 110" stroke="currentColor"/>
<path d="M148 110 L141 113.8 L141 106.2 Z" fill="currentColor" stroke="none"/>
<text x="146" y="74" font-size="11.5" fill="var(--muted)" stroke="none">xi′</text>
<path d="M292 110 L470 110" stroke="var(--teal)"/>
<circle cx="470" cy="110" r="3.4" fill="currentColor" stroke="none"/>
<text x="482" y="104" font-size="12" fill="var(--teal)" stroke="none">xo</text>
<rect x="330" y="168" width="124" height="52" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="392" y="198.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">反馈网络 F</text>
<path d="M470 110 L470 194 L458 194" stroke="var(--teal)"/>
<path d="M330 194 L96 194 L96 129" stroke="var(--teal)"/>
<path d="M96 150 L96 131" stroke="var(--teal)"/>
<path d="M96 131 L99.8 138 L92.2 138 Z" fill="var(--teal)" stroke="none"/>
<text x="246" y="216" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">xf  反馈信号</text>
</svg>
```

```defs
定义 | 反馈 | 把输出量的一部分回送到输入端
定义 | 负反馈 | 反馈信号削弱净输入，使增益稳定
定义 | 反馈系数 | $F=X_f/X_o$
注意 | 深度负反馈 | $AF\gg1$ 时闭环增益近似由反馈网络决定
```

```math
label: 闭环增益
A_f=\frac{A}{1+AF}\approx\frac{1}{F}\quad(AF\gg1)
```

```example
title: 深度负反馈的增益
step: 开环增益 $A=10^5$，反馈系数 $F=0.01$
step: $AF=1000\gg1$
step: $A_f=10^5/(1+1000)\approx100$
answer: 闭环增益约 100，接近 $1/F$，几乎不受开环增益影响
```

## 二、四种组态

```defs
定义 | 电压串联 | 取样输出电压，串联叠加，输入电阻增大、输出电阻减小
定义 | 电压并联 | 取样输出电压，并联叠加，输入与输出电阻都减小
定义 | 电流串联 | 取样输出电流，串联叠加，输入与输出电阻都增大
定义 | 电流并联 | 取样输出电流，并联叠加，输入电阻减小、输出电阻增大
注意 | 判断方法 | 输出短路看反馈是否消失；输入端看反馈与输入串还是并
```

| 组态 | 输入电阻 | 输出电阻 | 稳定对象 |
| --- | --- | --- | --- |
| 电压串联 | 增大 | 减小 | 电压增益 |
| 电压并联 | 减小 | 减小 | 互阻增益 |
| 电流串联 | 增大 | 增大 | 互导增益 |
| 电流并联 | 减小 | 增大 | 电流增益 |

```svg
caption: 四种组态：采样方式 × 比较方式
<svg viewBox="30 33.8 710 255.2" width="710" height="255.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="275" y="54" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">串联比较</text>
<text x="585" y="54" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">并联比较</text>
<text x="40" y="114" font-size="12" fill="var(--muted)" stroke="none">电压采样</text>
<text x="40" y="214" font-size="12" fill="var(--muted)" stroke="none">电流采样</text>
<rect x="130" y="70" width="290" height="80" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="275" y="96" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">电压串联</text>
<text x="275" y="118" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">稳定输出电压</text>
<text x="275" y="138" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">输入电阻 ↑，输出电阻 ↓</text>
<rect x="440" y="70" width="290" height="80" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="585" y="96" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">电压并联</text>
<text x="585" y="118" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">稳定输出电压</text>
<text x="585" y="138" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">输入电阻 ↓，输出电阻 ↓</text>
<rect x="130" y="170" width="290" height="80" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="275" y="196" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">电流串联</text>
<text x="275" y="218" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">稳定输出电流</text>
<text x="275" y="238" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">输入电阻 ↑，输出电阻 ↑</text>
<rect x="440" y="170" width="290" height="80" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="585" y="196" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">电流并联</text>
<text x="585" y="218" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">稳定输出电流</text>
<text x="585" y="238" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">输入电阻 ↓，输出电阻 ↑</text>
<text x="430" y="276" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">采样方式决定稳住什么，比较方式决定输入电阻往哪边变</text>
</svg>
```

四种组态不用硬背，它们是两个独立选择的组合：

- **采样什么，就稳住什么**。采样输出电压 → 稳压（输出电阻减小）；采样输出电流 → 稳流（输出电阻增大）。
- **怎么比较，就改变输入电阻**。串联比较 → 输入电阻增大；并联比较 → 输入电阻减小。

判断时也按这两步走：先把输出短路，反馈消失的是电压采样、仍在的是电流采样；再看反馈信号和输入信号是接在**不同节点**（串联）还是**同一节点**（并联）。

## 三、负反馈的收益

```defs
性质 | 稳定增益 | 增益稳定性提高 $1+AF$ 倍
性质 | 减小非线性失真 | 失真被抑制约 $1+AF$ 倍
性质 | 扩展通频带 | 上限频率升高、下限频率降低
注意 | 代价 | 增益下降，且可能引入自激振荡
```

```math
label: 通频带扩展
f_{Hf}\approx(1+AF)f_H,\qquad f_{Lf}\approx\frac{f_L}{1+AF}
```

> [!CAUTION] 正反馈不是负反馈的反面用法
> 正反馈常用于振荡电路，不能用来稳定放大器。混用会导致自激。

## 四、反馈深度与带宽

负反馈的好处不止「增益变稳」，它还按同一比例拓宽频带、减小失真、改变输入输出电阻。这个比例就是反馈深度 $1+AF$。

```defs
定义 | 反馈深度 | $1+AF$，所有「改善量」都用它衡量
性质 | 带宽扩展 | 上限频率被抬高 $1+AF$ 倍，增益带宽积近似不变
注意 | 稳定性 | 反馈太深而附加相移到 180° 时，负反馈变正反馈，电路自激
```

```math
label: 三条同时成立的结论
A_f=\frac{A}{1+AF},\qquad f_{Hf}=f_H(1+AF),\qquad A_f\,f_{Hf}\approx A\,f_H
```

```example
title: 用 1% 的反馈换 100 倍带宽
step: 开环 $A=10^4$、$f_H=100\ \text{Hz}$，取反馈系数 $F=0.01$
step: 反馈深度 $1+AF=1+100=101$
step: 闭环增益 $A_f=10^4/101\approx99$，上限频率 $f_{Hf}=100\times101\approx10\ \text{kHz}$
answer: 增益降到百分之一，带宽升了 100 倍，增益误差也从「随温度乱飘」变成由电阻比例决定
```

> 反馈再深就要看相位裕度了，那一部分在 [频率响应与稳定性](#/analog/freq-response) 里展开。

## 五、自测清单

- [ ] 能写出 $A_f$ 与 $1+AF$，并说明为什么增益精度只取决于反馈网络
- [ ] 能算出反馈后带宽扩展的倍数
- [ ] 能说出负反馈为什么会自激，以及判断依据叫什么

```quiz
choice | 深度负反馈下闭环增益近似等于 | 开环增益 ;; 1/F ;; 1+AF ;; 0 | B | $A_f\approx1/F$。
blank | 电压串联负反馈使输入电阻 | 增大 ;; 变大 | 串联反馈增大输入电阻。
self | 说出判断电压反馈还是电流反馈的方法 | 将输出端交流短路，若反馈信号消失则为电压反馈 | 否则为电流反馈。
```
