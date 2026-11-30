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

```quiz
choice | 深度负反馈下闭环增益近似等于 | 开环增益 ;; 1/F ;; 1+AF ;; 0 | B | $A_f\approx1/F$。
blank | 电压串联负反馈使输入电阻 | 增大 ;; 变大 | 串联反馈增大输入电阻。
self | 说出判断电压反馈还是电流反馈的方法 | 将输出端交流短路，若反馈信号消失则为电压反馈 | 否则为电流反馈。
```
