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
<svg viewBox="-31.6 30.6 560 214.4" width="560" height="214.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M24 120 L56 120" stroke="currentColor"/>
<path d="M56 120 L49 123.8 L49 116.2 Z" fill="currentColor" stroke="none"/>
<text x="24" y="110" font-size="12" fill="var(--muted)" stroke="none">vi</text>
<rect x="60" y="112" width="40" height="16" stroke="var(--accent)" fill="var(--surface)"/>
<text x="80" y="106" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">R</text>
<path d="M100 120 L130 120" stroke="var(--accent)"/>
<circle cx="130" cy="120" r="3.4" fill="currentColor" stroke="none"/>
<path d="M130 120 L130 148" stroke="var(--teal)"/>
<path d="M118 151.5 L142 151.5" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M118 160.5 L142 160.5" stroke="var(--teal)" stroke-width="2.2"/>
<text x="146" y="162" font-size="12" fill="var(--teal)" stroke="none">C</text>
<path d="M130 165 L130 186" stroke="var(--teal)"/>
<path d="M130 186 L130 195" stroke="var(--muted)"/>
<path d="M117 195 L143 195" stroke="var(--muted)"/>
<path d="M122 201 L138 201" stroke="var(--muted)"/>
<path d="M127 207 L133 207" stroke="var(--muted)"/>
<path d="M200 62 L200 158 L292 110 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="212" y="91" font-size="15" fill="var(--accent)" stroke="none">−</text>
<text x="212" y="139" font-size="15" fill="var(--accent)" stroke="none">+</text>
<path d="M130 120 L170 120 L170 134 L200 134" stroke="var(--teal)"/>
<path d="M200 86 L170 86" stroke="var(--accent)"/>
<path d="M292 110 L302 110" stroke="var(--accent)"/>
<circle cx="302" cy="110" r="3.4" fill="currentColor" stroke="none"/>
<path d="M302 110 L302 44" stroke="var(--accent)"/>
<path d="M302 44 L170 44" stroke="var(--accent)"/>
<path d="M170 44 L170 86" stroke="var(--accent)"/>
<path d="M302 110 L470 110" stroke="var(--teal)"/>
<text x="476" y="104" font-size="12" fill="var(--teal)" stroke="none">vo</text>
<text x="300" y="232" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">R、C 决定截止频率，运放隔离负载</text>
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

## 四、二阶有源滤波怎么定参数

一阶滤波的阻带衰减只有 20 dB/十倍频，要更陡就得用二阶。二阶的难点在于不只看截止频率，还要看 $Q$ 值决定通带形状。

```defs
方法 | Sallen-Key 结构 | 一只运放 + 两阻两容，同相输入，正反馈补偿让 $Q$ 可调
定义 | $Q$ 值 | $Q=0.707$ 最平坦（巴特沃斯），$Q>0.707$ 通带隆起，$Q<0.707$ 过早衰减
注意 | 元件误差 | 二阶滤波对两电容比值敏感，$C_1$ 与 $C_2$ 不要用同一批次的低精度电容
```

```math
label: 二阶低通的中心频率与品质因数
f_0=\frac{1}{2\pi\sqrt{R_1R_2C_1C_2}},\qquad
Q=\frac{\sqrt{R_1R_2C_1C_2}}{C_2(R_1+R_2)}
```

```example
title: 设计 1.1 kHz 巴特沃斯低通
step: 取 $R_1=R_2=10\ \text{k}\Omega$，$C_2=10\ \text{nF}$，令 $C_1=2C_2=20\ \text{nF}$
step: $f_0=1/(2\pi\times10^4\times\sqrt{2}\times10^{-8})\approx1.13\ \text{kHz}$
step: $Q=\sqrt2/2=0.707$，正好是最平坦响应
answer: 该组合即标准巴特沃斯二阶低通；把 $C_1$ 改大，$Q$ 下降变平滑，改小则通带出现隆起
```

## 五、自测清单

- [ ] 能由 $R$、$C$ 算出二阶滤波的 $f_0$ 与 $Q$
- [ ] 能说出 $Q=0.707$ 对应什么响应形状
- [ ] 能解释为什么二阶滤波对元件误差更敏感

```quiz
choice | 一阶低通的截止频率为 | $RC$ ;; $1/(2\\pi RC)$ ;; $2\\pi RC$ ;; $1/RC$ | B | 截止角频率 $\\omega_c=1/RC$。
blank | 一阶滤波器阻带衰减斜率为 | -20 dB/十倍频 ;; 每十倍频下降20dB | 一阶 RC 的斜率。
self | 说出低通与高通在直流处的增益差异 | 低通直流增益接近 1，高通直流增益为 0 | 电容在直流下开路。
```
