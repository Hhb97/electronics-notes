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
<svg viewBox="0 0 360 150" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<rect x="40" y="50" width="80" height="40" rx="8" stroke="var(--accent)"/>
<text x="80" y="75" text-anchor="middle" font-size="12">基本放大 A</text>
<rect x="170" y="50" width="80" height="40" rx="8" stroke="var(--teal)"/>
<text x="210" y="75" text-anchor="middle" font-size="12">反馈网络 F</text>
<path d="M120 70 H170"/>
<path d="M250 70 H320 V120 H80 V90" stroke="var(--muted)"/>
<path d="M40 70 H10 V120" stroke="var(--muted)"/>
<text x="150" y="60" font-size="11" fill="var(--muted)">净输入</text>
<text x="300" y="62" font-size="11" fill="var(--muted)">输出</text>
<text x="180" y="140" font-size="11" fill="var(--muted)">反馈信号与输入相减</text>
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
