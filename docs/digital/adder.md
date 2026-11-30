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
<svg viewBox="0 0 340 150" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<rect x="120" y="35" width="100" height="80" rx="10" stroke="var(--accent)"/>
<text x="170" y="82" text-anchor="middle" font-size="13" fill="var(--accent)">FA</text>
<path d="M30 50 H120 M30 75 H120 M30 100 H120" stroke="var(--teal)"/>
<text x="90" y="44" font-size="11" fill="var(--teal)">A</text>
<text x="90" y="69" font-size="11" fill="var(--teal)">B</text>
<text x="90" y="94" font-size="11" fill="var(--teal)">Ci</text>
<path d="M220 55 H310 M220 100 H310" stroke="var(--muted)"/>
<text x="270" y="48" font-size="11" fill="var(--muted)">S</text>
<text x="270" y="94" font-size="11" fill="var(--muted)">Co</text>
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
