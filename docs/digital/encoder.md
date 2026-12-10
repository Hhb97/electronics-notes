---
level: 核心
summary: 编码器、译码器与数据选择器的功能、扩展方法和典型应用。
tags: [编码器, 译码器, 数据选择器]
---

# 编码、译码与数据选择

> [!ABSTRACT]
> - 编码器把多个输入状态压缩成少数几位二进制码。
> - 译码器反过来，把二进制码展开成多路输出。
> - 数据选择器按地址从多路数据里选一路输出。

## 一、编码器

```defs
定义 | 编码器 | $2^n$ 个输入中只有一个有效，输出 n 位二进制码
定义 | 优先编码器 | 同时多个输入有效时，按优先级只编码最高者
注意 | 有效电平 | 常见低电平有效，输入端带小圆圈
```

```math
label: 8 线-3 线编码器的输入与输出
2^3=8\text{ 个输入}\ \Rightarrow\ 3\text{ 位输出 }Y_2Y_1Y_0
```

```example
title: 8-3 编码器输出
step: 第 5 个输入线有效（低电平有效）
step: 5 的二进制是 101
answer: 输出 $Y_2Y_1Y_0=101$
```

## 二、译码器

```svg
caption: 3-8 译码器的输入输出关系
<svg viewBox="61.8 41.3 560 225.7" width="560" height="225.7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="255" y="70" width="150" height="156" rx="6" stroke="var(--accent)" fill="var(--surface)"/>
<text x="330" y="140" font-size="15" fill="var(--accent)" stroke="none" text-anchor="middle">3-8</text>
<text x="330" y="160" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">译码器</text>
<path d="M150 104 L251 104" stroke="var(--teal)"/>
<path d="M251 104 L244 107.8 L244 100.2 Z" fill="var(--teal)" stroke="none"/>
<text x="196" y="96" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">A2</text>
<path d="M150 128 L251 128" stroke="var(--teal)"/>
<path d="M251 128 L244 131.8 L244 124.2 Z" fill="var(--teal)" stroke="none"/>
<text x="196" y="120" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">A1</text>
<path d="M150 152 L251 152" stroke="var(--teal)"/>
<path d="M251 152 L244 155.8 L244 148.2 Z" fill="var(--teal)" stroke="none"/>
<text x="196" y="144" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">A0</text>
<path d="M409 88 L520 88" stroke="var(--muted)"/>
<path d="M520 88 L514 91.3 L514 84.7 Z" fill="var(--muted)" stroke="none"/>
<text x="528" y="92" font-size="11" fill="var(--muted)" stroke="none">Y0</text>
<path d="M409 106 L520 106" stroke="var(--muted)"/>
<path d="M520 106 L514 109.3 L514 102.7 Z" fill="var(--muted)" stroke="none"/>
<text x="528" y="110" font-size="11" fill="var(--muted)" stroke="none">Y1</text>
<path d="M409 124 L520 124" stroke="var(--muted)"/>
<path d="M520 124 L514 127.3 L514 120.7 Z" fill="var(--muted)" stroke="none"/>
<text x="528" y="128" font-size="11" fill="var(--muted)" stroke="none">Y2</text>
<path d="M409 142 L520 142" stroke="var(--muted)"/>
<path d="M520 142 L514 145.3 L514 138.7 Z" fill="var(--muted)" stroke="none"/>
<text x="528" y="146" font-size="11" fill="var(--muted)" stroke="none">Y3</text>
<path d="M409 160 L520 160" stroke="var(--muted)"/>
<path d="M520 160 L514 163.3 L514 156.7 Z" fill="var(--muted)" stroke="none"/>
<text x="528" y="164" font-size="11" fill="var(--muted)" stroke="none">Y4</text>
<path d="M409 178 L520 178" stroke="var(--muted)"/>
<path d="M520 178 L514 181.3 L514 174.7 Z" fill="var(--muted)" stroke="none"/>
<text x="528" y="182" font-size="11" fill="var(--muted)" stroke="none">Y5</text>
<path d="M409 196 L520 196" stroke="var(--muted)"/>
<path d="M520 196 L514 199.3 L514 192.7 Z" fill="var(--muted)" stroke="none"/>
<text x="528" y="200" font-size="11" fill="var(--muted)" stroke="none">Y6</text>
<path d="M409 214 L520 214" stroke="var(--muted)"/>
<path d="M520 214 L514 217.3 L514 210.7 Z" fill="var(--muted)" stroke="none"/>
<text x="528" y="218" font-size="11" fill="var(--muted)" stroke="none">Y7</text>
<text x="330" y="254" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">三位地址选中八条输出线中的一条</text>
</svg>
```

```defs
定义 | 译码器 | n 位输入对应 $2^n$ 路输出，每次只有一路有效
注意 | 输出有效电平 | 高电平有效或低电平有效，读符号上的小圆圈
方法 | 级联扩展 | 用使能端把两片 3-8 扩展为 4-16 译码器
```

```math
label: 3-8 译码器的输出逻辑
Y_i=1\quad\text{当且仅当}\quad (A_2A_1A_0)_2=i
```

```example
title: 用译码器实现逻辑函数
step: 要实现 $Y=\sum m(1,3,7)$
step: 把 A、B、C 接到 3-8 译码器地址端
step: 把输出 Y1、Y3、Y7 接到或门
answer: 或门输出即为所求函数
```

## 三、数据选择器

```defs
定义 | 数据选择器 MUX | 按地址选择一路数据输出，$2^n$ 路输入、n 位地址
注意 | 与译码器区别 | 译码器是「一对多」，选择器是「多对一」
方法 | 实现逻辑函数 | 把变量接地址端，剩余变量按函数值接数据端
```

```math
label: 4 选 1 数据选择器
Y=\overline{A_1A_0}D_0+\overline{A_1}A_0D_1+A_1\overline{A_0}D_2+A_1A_0D_3
```

```svg
caption: 4 选 1 数据选择器
<svg viewBox="34.5 59.2 560 293.7" width="560" height="293.7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M200 76 L200 224 L286 196 L286 104 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="243" y="154" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">4 选 1</text>
<path d="M130 106 L200 106" stroke="currentColor"/>
<text x="126" y="110" font-size="11.5" fill="currentColor" stroke="none" text-anchor="end">D0</text>
<path d="M130 136 L200 136" stroke="currentColor"/>
<text x="126" y="140" font-size="11.5" fill="currentColor" stroke="none" text-anchor="end">D1</text>
<path d="M130 166 L200 166" stroke="currentColor"/>
<text x="126" y="170" font-size="11.5" fill="currentColor" stroke="none" text-anchor="end">D2</text>
<path d="M130 196 L200 196" stroke="currentColor"/>
<text x="126" y="200" font-size="11.5" fill="currentColor" stroke="none" text-anchor="end">D3</text>
<path d="M286 150 L350 150" stroke="var(--teal)"/>
<text x="356" y="154" font-size="12.5" fill="var(--teal)" stroke="none">Y</text>
<path d="M222 224 L222 258" stroke="var(--accent)"/>
<text x="222" y="276" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">S1</text>
<path d="M258 224 L258 258" stroke="var(--accent)"/>
<text x="258" y="276" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">S0</text>
<text x="400" y="110" font-size="11.5" fill="var(--muted)" stroke="none">S1S0 = 00 → Y = D0</text>
<text x="400" y="134" font-size="11.5" fill="var(--muted)" stroke="none">S1S0 = 01 → Y = D1</text>
<text x="400" y="158" font-size="11.5" fill="var(--muted)" stroke="none">S1S0 = 10 → Y = D2</text>
<text x="400" y="182" font-size="11.5" fill="var(--muted)" stroke="none">S1S0 = 11 → Y = D3</text>
<text x="320" y="318" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">选择端有 n 位就能选 2ⁿ 路，它本质上是一个受控的多路开关</text>
<text x="320" y="340" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">把 D 端直接接 0 或 1，一个选择器就能实现任意 n 变量逻辑函数</text>
</svg>
```

选择器可以看成一个**受控的多路开关**：$n$ 位地址能从 $2^n$ 路里挑一路接到输出。它和译码器正好是一对——译码器把地址展开成多根独占的输出线，选择器把多路输入收敛成一根。

> [!TIP] 选择器做逻辑函数的技巧
> 把 n 个变量接地址端，剩余一个变量接数据端（接 0、1、原变量或反变量），能省掉很多门。

## 四、用译码器或选择器实现逻辑函数

译码器的每条输出就是一个最小项，选择器的每个输入就是一个数据通道。理解了这一点，任意组合逻辑都能用一片标准芯片加一个门实现。

```defs
方法 | 译码器法 | $n$ 线译码器输出全部 $2^n$ 个最小项，把需要的输出「或」起来即得函数
注意 | 低电平有效 | 74LS138 输出是反相的，多个最小项相或要换成与非门
方法 | 选择器法 | 把函数变量接到地址端，数据端接 0 / 1 / 变量，一片即可实现
```

```example
title: 用 74LS138 实现 $Y=\sum m(1,3,5,7)$
step: 把 $A_2A_1A_0$ 接到译码器地址端，输出 $\bar Y_0\sim\bar Y_7$ 分别对应各最小项的反
step: 需要 $m_1,m_3,m_5,m_7$，即 $\bar Y_1,\bar Y_3,\bar Y_5,\bar Y_7$
step: $\sum m_i=\overline{\bar Y_1\bar Y_3\bar Y_5\bar Y_7}$，用一只四输入与非门
answer: 一片 138 + 一只与非门，实现任意四最小项函数；只需改接线，不用改电路结构
```

## 五、自测清单

- [ ] 能说出译码器输出与最小项之间的对应关系
- [ ] 能解释为什么低电平有效的译码器要接与非门而不是或门
- [ ] 能用 8 选 1 选择器实现一个三变量函数

```quiz
choice | 3-8 译码器有几路输出 | 3 ;; 8 ;; 2 ;; 6 | B | n 位输入对应 $2^n$ 路输出。
blank | 数据选择器实现的是 | 多对一 ;; 多路选一路 | 按地址选一路输出。
self | 说出译码器与数据选择器的区别 | 译码器一对多展开，数据选择器多对一选择 | 两者在逻辑设计中常配合使用。
```
