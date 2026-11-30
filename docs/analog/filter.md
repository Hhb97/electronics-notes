---
level: 进阶
summary: 一阶有源低通与高通滤波电路的传递函数、截止频率与幅频特性。
tags: [滤波器, 有源电路, 电路图]
---

# 有源滤波电路

> [!ABSTRACT]
> - 滤波器让某些频率通过、抑制其他频率。
> - 有源滤波器用运放加 RC 网络，带负载能力强。
> - 一阶低通的截止频率 $f_c=1/(2\pi RC)$。

## 一、一阶低通

```svg
caption: 一阶有源低通滤波器
<svg viewBox="0 0 340 170" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M20 70 H70" stroke="currentColor"/>
<rect x="70" y="60" width="26" height="20" stroke="var(--teal)"/>
<text x="72" y="52" font-size="11" fill="var(--teal)">R</text>
<path d="M96 70 H120" stroke="var(--teal)"/>
<path d="M120 70 V110" stroke="var(--teal)"/>
<path d="M108 110 H132" stroke="var(--teal)"/>
<text x="136" y="115" font-size="11" fill="var(--teal)">C</text>
<path d="M110 30 L110 140 L240 85 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="85" y="60" font-size="12">−</text>
<text x="85" y="125" font-size="12">+</text>
<path d="M110 110 H240" stroke="var(--muted)"/>
<path d="M240 85 H300" stroke="var(--accent)"/>
<path d="M175 85 V40 H240 V85" stroke="var(--muted)"/>
<text x="20" y="60" font-size="11">vi</text>
<text x="268" y="75" font-size="11" fill="var(--accent)">vo</text>
</svg>
```

```defs
定义 | 低通滤波 | 低于截止频率的信号通过，高频被衰减
定义 | 截止频率 | 输出幅度降到输入的 $1/\sqrt2$ 时的频率
注意 | 一阶斜率 | 阻带衰减为 -20 dB/十倍频
```

```math
label: 一阶低通传递函数
H(s)=\frac{1}{1+sRC},\qquad f_c=\frac{1}{2\pi RC}
```

```example
title: 计算截止频率
step: $R=10\,\text{k}\Omega$，$C=0.01\,\mu\text{F}$
step: $RC=10^4\times10^{-8}=10^{-4}$s
answer: $f_c=1/(2\pi\times10^{-4})\approx1.59$kHz
```

## 二、高通与带通

```defs
定义 | 高通滤波 | 高频通过，低频被衰减
定义 | 带通滤波 | 只允许某一段频率通过，可由低通与高通级联
注意 | 高通传递函数 | $H(s)=sRC/(1+sRC)$
```

```math
label: 一阶高通传递函数
H(s)=\frac{sRC}{1+sRC},\qquad f_c=\frac{1}{2\pi RC}
```

```example
title: 判断滤波器类型
step: 某电路 $H(s)=\dfrac{sRC}{1+sRC}$
step: $s\to0$ 时 $H\to0$，直流被阻断
step: $s\to\infty$ 时 $H\to1$，高频通过
answer: 这是一阶高通滤波器
```

## 三、幅频特性

```defs
性质 | 通带 | 频率低于 $f_c$（低通）时增益接近 1
性质 | 阻带 | 频率远高于 $f_c$ 时增益随频率下降
注意 | 运放带宽 | 有源滤波器的上限还受运放本身带宽限制
```

```math
label: 低通的幅频特性
|H(j\omega)|=\frac{1}{\sqrt{1+(\omega RC)^2}}
```

> [!CAUTION] 别把 $f_c$ 当成完全阻断的分界
> 在截止频率处增益是 0.707，不是 0。滤波器是逐渐衰减的。

```quiz
choice | 一阶低通的截止频率为 | $RC$ ;; $1/(2\\pi RC)$ ;; $2\\pi RC$ ;; $1/RC$ | B | 截止角频率 $\\omega_c=1/RC$。
blank | 一阶滤波器阻带衰减斜率为 | -20 dB/十倍频 ;; 每十倍频下降20dB | 一阶 RC 的斜率。
self | 说出低通与高通在直流处的增益差异 | 低通直流增益接近 1，高通直流增益为 0 | 电容在直流下开路。
```
