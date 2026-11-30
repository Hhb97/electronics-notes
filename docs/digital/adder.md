---
level: 核心
summary: 半加器、全加器、串行进位与超前进位加法器的原理和进位链。
tags: [加法器, 算术电路, 电路图]
---

# 加法器与算术电路

> [!ABSTRACT]
> - 半加器处理两个一位数相加，全加器还要考虑低位进位。
> - 多个全加器串起来构成多位加法器。
> - 串行进位简单但慢，超前进位用并行计算进位提高速度。

## 一、半加器与全加器

```svg
caption: 全加器的输入与输出
<svg viewBox="37.5 51.5 560 211.7" width="560" height="211.7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="250" y="70" width="140" height="120" rx="6" stroke="var(--accent)" fill="var(--surface)"/>
<text x="320" y="124" font-size="20" fill="var(--accent)" stroke="none" text-anchor="middle">FA</text>
<text x="320" y="146" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">全加器</text>
<path d="M140 100 L246 100" stroke="var(--teal)"/>
<path d="M246 100 L239 103.8 L239 96.2 Z" fill="var(--teal)" stroke="none"/>
<text x="200" y="92" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">A</text>
<path d="M140 128 L246 128" stroke="var(--teal)"/>
<path d="M246 128 L239 131.8 L239 124.2 Z" fill="var(--teal)" stroke="none"/>
<text x="200" y="120" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">B</text>
<path d="M140 156 L246 156" stroke="var(--teal)"/>
<path d="M246 156 L239 159.8 L239 152.2 Z" fill="var(--teal)" stroke="none"/>
<text x="200" y="148" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">Ci</text>
<path d="M394 100 L500 100" stroke="var(--muted)"/>
<path d="M500 100 L493 103.8 L493 96.2 Z" fill="var(--muted)" stroke="none"/>
<text x="430" y="92" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">S 本位和</text>
<path d="M394 156 L500 156" stroke="var(--muted)"/>
<path d="M500 156 L493 159.8 L493 152.2 Z" fill="var(--muted)" stroke="none"/>
<text x="430" y="148" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">C_o 进位</text>
<text x="320" y="226" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">S = A ⊕ B ⊕ Ci</text>
<text x="320" y="250" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">Co = AB + (A ⊕ B)·Ci</text>
</svg>
```

```defs
定义 | 半加器 | 两个输入 A、B，输出和 S 与进位 C
定义 | 全加器 | 三个输入 A、B、低位进位 $C_i$，输出 S 与进位 $C_o$
注意 | 和的逻辑 | S 是三个输入的异或
注意 | 进位逻辑 | 至少两个输入为 1 时产生进位
```

```math
label: 全加器逻辑表达式
S=A\oplus B\oplus C_i,\qquad C_o=AB+(A\oplus B)C_i
```

```example
title: 计算一位全加
step: $A=1$，$B=1$，$C_i=1$
step: $S=1\oplus1\oplus1=1$
step: $C_o=1\cdot1+(1\oplus1)\cdot1=1$
answer: 本位和为 1，向高位进位 1（结果为 3，即二进制 11）
```

## 二、多位加法器

```defs
定义 | 串行进位加法器 | 低位进位逐级传到高位，结构简单但延迟累积
定义 | 超前进位 | 用进位产生函数和传递函数并行算出各级进位
注意 | 延迟 | 串行进位延迟与位数成正比
```

```math
label: 进位产生与传递
G_i=A_iB_i,\qquad P_i=A_i\oplus B_i,\qquad C_{i+1}=G_i+P_iC_i
```

```example
title: 超前进位的递推
step: $C_1=G_0+P_0C_0$
step: $C_2=G_1+P_1G_0+P_1P_0C_0$
step: 高位进位直接用输入表示，不必等低位算完
answer: 速度显著快于串行进位
```

## 三、减法与溢出

```defs
定义 | 补码 | 负数用补码表示，减法可化为加法
方法 | 二进制减法 | $A-B=A+(-B)_{\text{补}}$
注意 | 溢出判断 | 同号相加结果变号说明溢出
```

```math
label: n 位补码的范围
-2^{n-1}\ \le\ N\ \le\ 2^{n-1}-1
```

> [!CAUTION] 符号位要单独看
> 判断溢出看最高位进位与次高位进位是否不同，不能只看最高位有没有进位。

```quiz
choice | 全加器的和 S 等于 | $A+B$ ;; $A\\oplus B\\oplus C_i$ ;; $AB$ ;; $A+C_i$ | B | 和是三个输入的异或。
blank | 串行进位加法器的缺点是 | 延迟随位数累积 ;; 速度慢 | 进位要逐级传递。
self | 说出超前进位的基本思想 | 用产生函数和传递函数并行计算各级进位 | 避免逐级等待。
```
