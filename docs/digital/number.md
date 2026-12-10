---
level: 衔接
summary: 二进制、八进制、十六进制与 BCD 码，掌握数制转换和常用编码。
tags: [数制, 编码, 衔接]
---

# 数制与编码

> [!ABSTRACT]
> - 数字电路内部一律用二进制，书写时常用十六进制缩写。
> - 转换的核心是按权展开与分组对应。
> - BCD 码用四位二进制表示一位十进制数。

## 一、常用数制

```defs
定义 | 二进制 | 基数 2，数码 0 和 1，权为 $2^i$
定义 | 八进制 | 基数 8，数码 0 至 7，三位二进制对应一位八进制
定义 | 十六进制 | 基数 16，数码 0 至 F，四位二进制对应一位十六进制
注意 | 下标标注 | $(101)_2$、$(5)_{8}$、$(A)_{16}$
```

```math
label: 按权展开
(N)_b=\sum_i d_i b^i,\qquad d_i\in\{0,1,\ldots,b-1\}
```

```example
title: 二进制转十进制
step: $(1011)_2$
step: 按权展开：$1\times2^3+0\times2^2+1\times2^1+1\times2^0$
step: $=8+0+2+1$
answer: $(1011)_2=(11)_{10}$
```

## 二、数制转换

```defs
方法 | 十进制转二进制 | 整数部分除 2 取余，小数部分乘 2 取整
方法 | 二转八/十六 | 从小数点向两侧分组，不足补零
注意 | 分组方向 | 整数侧从右向左分组，小数侧从左向右
```

```math
label: 二进制与十六进制的对应
(1110)_2=(E)_{16},\qquad (1010)_2=(A)_{16}
```

```example
title: 二进制转十六进制
step: $(101101)_2$，从右向左每四位一组
step: 不足四位左侧补零：$0010\ 1101$
step: $0010=2$，$1101=D$
answer: $(101101)_2=(2D)_{16}$
```

```svg
caption: 同一个数的四种写法，以及四位一组的分组法
<svg viewBox="26.6 42.6 826.8 214.4" width="826.8" height="214.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="76" font-size="12" fill="var(--muted)" stroke="none">同一个数</text>
<rect x="150" y="56" width="150" height="38" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="225" y="80" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">十进制 45</text>
<rect x="320" y="56" width="180" height="38" rx="6" stroke="var(--accent)" fill="var(--surface)"/>
<text x="410" y="80" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">二进制 101101</text>
<rect x="520" y="56" width="140" height="38" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="590" y="80" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">八进制 55</text>
<rect x="680" y="56" width="160" height="38" rx="6" stroke="var(--teal)" fill="var(--surface)"/>
<text x="760" y="80" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">十六进制 2D</text>
<text x="40" y="146" font-size="12" fill="var(--muted)" stroke="none">分组法</text>
<rect x="150" y="122" width="34" height="40" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="167" y="147" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">0</text>
<rect x="188" y="122" width="34" height="40" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="205" y="147" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">0</text>
<rect x="226" y="122" width="34" height="40" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="243" y="147" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">1</text>
<rect x="264" y="122" width="34" height="40" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="281" y="147" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">0</text>
<rect x="334" y="122" width="34" height="40" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="351" y="147" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">1</text>
<rect x="372" y="122" width="34" height="40" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="389" y="147" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">1</text>
<rect x="410" y="122" width="34" height="40" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="427" y="147" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">0</text>
<rect x="448" y="122" width="34" height="40" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="465" y="147" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">1</text>
<rect x="146" y="118" width="156" height="48" rx="6" fill="none" stroke="var(--muted)" stroke-dasharray="5 4"/>
<rect x="326" y="118" width="156" height="48" rx="6" fill="none" stroke="var(--muted)" stroke-dasharray="5 4"/>
<path d="M224 168 L224 186" stroke="var(--muted)"/>
<path d="M224 186 L220.7 180 L227.3 180 Z" fill="var(--muted)" stroke="none"/>
<text x="224" y="208" font-size="16" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">2</text>
<path d="M404 168 L404 186" stroke="var(--muted)"/>
<path d="M404 186 L400.7 180 L407.3 180 Z" fill="var(--muted)" stroke="none"/>
<text x="404" y="208" font-size="16" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">D</text>
<text x="150" y="106" font-size="11" fill="var(--accent)" stroke="none">左侧补零</text>
<text x="420" y="244" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">整数侧从右往左四位一组，不足补零；八进制同理，只是三位一组</text>
</svg>
```

二进制和十六进制之间之所以能「分组就换算」，是因为 $16=2^4$：四个二进制位恰好对应一个十六进制位，彼此不串位。八进制同理，$8=2^3$，所以是三位一组。

十进制没有这个性质（10 不是 2 的幂），所以十进制和二进制之间只能老老实实做除法取余。

## 三、常用编码

```defs
定义 | BCD 码 | 用四位二进制表示一位十进制数，常用 8421 码
定义 | 余 3 码 | BCD 码加 3，具有自补性
定义 | ASCII 码 | 七位二进制表示字符
注意 | BCD 不是二进制数 | $(12)_{10}$ 的 BCD 是 0001 0010，不是 1100
```

```math
label: 8421 BCD 的权值
8,\ 4,\ 2,\ 1\quad\Rightarrow\quad (9)_{10}=1001_{\text{BCD}}
```

> [!CAUTION] 别把 BCD 与二进制混算
> 两个 BCD 码相加若超过 1001，需要加 6 修正，不能直接按二进制结果使用。

## 四、补码与溢出

数字电路里没有负号，只有位。补码是让加减法共用一套硬件的关键约定，也是判断溢出的唯一依据。

```defs
定义 | 补码 | 正数不变，负数取反加一，即 $[-N]_{补}=2^n-N$
方法 | 溢出判断 | 两个同号数相加得到异号结果，就是溢出，与进位无关
注意 | 符号位扩展 | 位宽变大时高位补符号位，不是补 0
```

```math
label: $n$ 位补码的表示范围与负号
-2^{n-1}\le N\le 2^{n-1}-1,\qquad [-N]_{补}=2^n-N
```

```example
title: 4 位补码里 5+4 为什么会变成负数
step: $5=0101$，$4=0100$，相加得 $1001$
step: 4 位补码范围是 $-8\sim7$，$1001$ 按补码读作 $-7$
step: 两个正数相加得负数，判定溢出
answer: 结果需要 5 位才能表示：$01001=9$。硬件用「进位异或最高位进位」一位就能判出溢出
```

把 4 位补码排成一个环，这件事就一目了然：

```svg
caption: 4 位补码环：加法就是顺时针走
<svg viewBox="20 5.6 560 349.3" width="560" height="349.3" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M300 64 L300 55" stroke="var(--muted)"/>
<text x="300" y="42" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">0</text>
<path d="M336.7 71.3 L340.2 63" stroke="var(--muted)"/>
<text x="346.7" y="51.3" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<path d="M367.9 92.1 L374.2 85.8" stroke="var(--muted)"/>
<text x="386.3" y="77.7" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">2</text>
<path d="M388.7 123.3 L397 119.8" stroke="var(--muted)"/>
<text x="412.7" y="117.3" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">3</text>
<path d="M396 160 L405 160" stroke="var(--muted)"/>
<text x="422" y="164" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">4</text>
<path d="M388.7 196.7 L397 200.2" stroke="var(--muted)"/>
<text x="412.7" y="210.7" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">5</text>
<path d="M367.9 227.9 L374.2 234.2" stroke="var(--muted)"/>
<text x="386.3" y="250.3" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">6</text>
<path d="M336.7 248.7 L340.2 257" stroke="var(--muted)"/>
<text x="346.7" y="276.7" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">7</text>
<path d="M300 256 L300 265" stroke="var(--muted)"/>
<text x="300" y="286" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">-8</text>
<path d="M263.3 248.7 L259.8 257" stroke="var(--muted)"/>
<text x="253.3" y="276.7" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">-7</text>
<path d="M232.1 227.9 L225.8 234.2" stroke="var(--muted)"/>
<text x="213.7" y="250.3" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">-6</text>
<path d="M211.3 196.7 L203 200.2" stroke="var(--muted)"/>
<text x="187.3" y="210.7" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">-5</text>
<path d="M204 160 L195 160" stroke="var(--muted)"/>
<text x="178" y="164" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">-4</text>
<path d="M211.3 123.3 L203 119.8" stroke="var(--muted)"/>
<text x="187.3" y="117.3" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">-3</text>
<path d="M232.1 92.1 L225.8 85.8" stroke="var(--muted)"/>
<text x="213.7" y="77.7" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">-2</text>
<path d="M263.3 71.3 L259.8 63" stroke="var(--muted)"/>
<text x="253.3" y="51.3" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">-1</text>
<circle cx="300" cy="160" r="96" stroke="var(--muted)" fill="none"/>
<text x="300" y="152" font-size="13" fill="currentColor" stroke="none" text-anchor="middle" font-weight="600">4 位补码</text>
<text x="300" y="176" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">−8 ~ +7</text>
<path d="M314.8 234.5 L322.6 273.8" stroke="var(--teal)" stroke-width="3"/>
<path d="M322.6 273.8 L348 288" stroke="var(--teal)"/>
<text x="354" y="292" font-size="11.5" fill="var(--teal)" stroke="none">+7 / −8 接缝</text>
<path d="M364.7 186.8 L361.5 193.4 L357.7 199.6 L353.2 205.5 L348.2 210.8 L342.6 215.5 L336.6 219.7 L330.1 223.2 L323.4 226 L316.3 228.1 L309.1 229.4 L301.8 230 L294.5 229.8 L287.2 228.8 L280.1 227.1 L273.2 224.7" stroke="var(--accent)" stroke-width="2.2"/>
<path d="M273.2 224.7 L282.3 223.6 L279 231.7 Z" fill="var(--accent)" stroke="none"/>
<text x="300" y="318" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">加法就是沿圆周顺时针走：5 + 4 走了四格，落到 −7</text>
<text x="300" y="342" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">溢出看的是有没有跨过这条接缝，和最高位有没有进位是两回事</text>
</svg>
```

补码的本质是**让数轴首尾相接**。加法就是沿环顺时针走若干格，减法就是逆时针走。正因为接上了，加法器不需要知道操作数是正是负，一套硬件就能同时做加和减——这才是补码存在的理由。

代价是环上有一条**接缝**，在 +7 和 −8 之间。走着走着跨过这条缝，结果就从最大正数翻到最小负数，这就是溢出。所以判溢出看的是「有没有跨缝」，和最高位有没有进位完全是两回事：$(-1)+(-1)$ 有进位却不溢出，$5+4$ 没进位却溢出了。

## 五、自测清单

- [ ] 能把一个负数写成指定位宽的补码
- [ ] 能用「同号相加得异号」判断溢出，并说明它和进位标志的区别
- [ ] 能解释符号位扩展为什么补符号位而不是补 0

```quiz
choice | $(1011)_2$ 对应的十进制数是 | 9 ;; 10 ;; 11 ;; 12 | C | 按权展开得 $8+2+1=11$。
blank | 一位十进制数的 8421 BCD 码需要几位二进制 | 4 ;; 四位 | 用四位表示 0 至 9。
self | 说出二进制转十六进制的分组规则 | 从右向左每四位一组，不足补零，再逐组转换 | 小数部分从左向右分组。
```
