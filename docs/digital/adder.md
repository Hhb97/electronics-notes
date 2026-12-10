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

```svg
caption: 行波进位的延迟累加，与超前进位的对比
<svg viewBox="21.5 53.2 726.2 235.8" width="726.2" height="235.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="102" font-size="12" fill="var(--muted)" stroke="none">行波进位</text>
<path d="M100 98 L140 98" stroke="var(--muted)"/>
<path d="M140 98 L134 101.3 L134 94.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="140" y="70" width="110" height="56" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="195" y="102" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">FA0</text>
<text x="195" y="152" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">2Δ</text>
<path d="M250 98 L290 98" stroke="var(--muted)"/>
<path d="M290 98 L284 101.3 L284 94.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="290" y="70" width="110" height="56" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="345" y="102" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">FA1</text>
<text x="345" y="152" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">4Δ</text>
<path d="M400 98 L440 98" stroke="var(--muted)"/>
<path d="M440 98 L434 101.3 L434 94.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="440" y="70" width="110" height="56" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="495" y="102" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">FA2</text>
<text x="495" y="152" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">6Δ</text>
<path d="M550 98 L590 98" stroke="var(--muted)"/>
<path d="M590 98 L584 101.3 L584 94.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="590" y="70" width="110" height="56" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="645" y="102" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">FA3</text>
<text x="645" y="152" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">8Δ</text>
<path d="M700 98 L736 98" stroke="var(--muted)"/>
<path d="M736 98 L730 101.3 L730 94.7 Z" fill="var(--muted)" stroke="none"/>
<text x="420" y="182" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">进位要一级一级往上传：4 位要 8Δ，32 位就是 64Δ</text>
<text x="40" y="222" font-size="12" fill="var(--muted)" stroke="none">超前进位</text>
<rect x="140" y="198" width="560" height="46" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="420" y="226" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">由 A、B 并行算出所有进位，4 位只要 3Δ</text>
<text x="420" y="276" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">行波进位的延迟随位数线性增长，超前进位用更多的门换来几乎恒定的延迟</text>
</svg>
```

行波进位的问题在图上一目了然：**每一级都要等上一级的进位**，延迟一级级往上累加，4 位要 8Δ，32 位就是 64Δ。位数越多，加法器越慢，而且是线性变慢。

超前进位换了个思路：既然 $C_{i+1}=G_i+P_iC_i$ 可以一路展开成只含 $A$、$B$ 和 $C_0$ 的式子，那就**并行把所有进位一次算出来**，不必排队。代价是展开后的逻辑表达式随位数迅速膨胀，门数和扇入都压不住，所以实际芯片通常分组做——组内超前、组间行波，在速度和面积之间折中。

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

## 四、BCD 加法与 ALU 雏形

二进制加法器加上修正逻辑就是十进制加法器；再加一组选择器选运算类型，就是 ALU。这也是「组合逻辑如何长成运算部件」的最小例子。

```defs
公式 | BCD 修正条件 | 本位和大于 9，或产生进位，就要再加 6
方法 | 修正电路 | 用「和的高两位有 1，或 $C_4=1$」产生修正信号，驱动第二级加法器
注意 | 进位延迟 | 行波进位每级要等前一级，位数一多就成了速度瓶颈
```

```math
label: 修正的判据
S>9\ \text{或}\ C_4=1\ \Longrightarrow\ S\leftarrow S+6
```

```example
title: 用 4 位二进制加法器算 8+7
step: $1000+0111=1111$，本位和 15，大于 9
step: 修正：$1111+0110=1\,0101$，产生进位 1，低四位 $0101=5$
answer: 结果「进位 1、本位 5」，即十进制的 15，正确
```

> [!TIP] 为什么加 6
> 4 位二进制有 16 个码，十进制只用 10 个，多出的 6 个码要靠加 6 跳过去。这也是为什么 BCD 加法比二进制加法多一级延迟。

## 五、自测清单

- [ ] 能写出 BCD 加法的修正条件并解释「加 6」的来历
- [ ] 能完成一次两位 BCD 数相加的完整修正过程
- [ ] 能说出超前进位相对行波进位改善的是什么

```quiz
choice | 全加器的和 S 等于 | $A+B$ ;; $A\\oplus B\\oplus C_i$ ;; $AB$ ;; $A+C_i$ | B | 和是三个输入的异或。
blank | 串行进位加法器的缺点是 | 延迟随位数累积 ;; 速度慢 | 进位要逐级传递。
self | 说出超前进位的基本思想 | 用产生函数和传递函数并行计算各级进位 | 避免逐级等待。
```
