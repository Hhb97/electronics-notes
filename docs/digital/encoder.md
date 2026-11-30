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
<svg viewBox="0 0 360 160" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
<rect x="120" y="40" width="120" height="80" rx="10" stroke="var(--accent)"/>
<text x="180" y="88" text-anchor="middle" font-size="13" fill="var(--accent)">3-8 译码器</text>
<path d="M40 55 H120 M40 80 H120 M40 105 H120" stroke="var(--teal)"/>
<text x="85" y="48" font-size="11" fill="var(--teal)">A2</text>
<text x="85" y="73" font-size="11" fill="var(--teal)">A1</text>
<text x="85" y="98" font-size="11" fill="var(--teal)">A0</text>
<path d="M240 55 H320 M240 70 H320 M240 85 H320 M240 100 H320 M240 115 H320" stroke="var(--muted)"/>
<text x="326" y="59" font-size="10" fill="var(--muted)">Y0</text>
<text x="326" y="74" font-size="10" fill="var(--muted)">Y1</text>
<text x="326" y="89" font-size="10" fill="var(--muted)">Y2</text>
<text x="326" y="104" font-size="10" fill="var(--muted)">…</text>
<text x="326" y="119" font-size="10" fill="var(--muted)">Y7</text>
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

> [!TIP] 选择器做逻辑函数的技巧
> 把 n 个变量接地址端，剩余一个变量接数据端（接 0、1、原变量或反变量），能省掉很多门。

```quiz
choice | 3-8 译码器有几路输出 | 3 ;; 8 ;; 2 ;; 6 | B | n 位输入对应 $2^n$ 路输出。
blank | 数据选择器实现的是 | 多对一 ;; 多路选一路 | 按地址选一路输出。
self | 说出译码器与数据选择器的区别 | 译码器一对多展开，数据选择器多对一选择 | 两者在逻辑设计中常配合使用。
```
