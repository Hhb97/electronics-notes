---
level: 核心
summary: 寄存器与移位寄存器的结构、串并转换和环形/扭环形应用。
tags: [寄存器, 移位寄存器, 电路图]
---

# 寄存器与移位寄存器

> [!ABSTRACT]
> - 寄存器用一组触发器存储多位二进制数据。
> - 移位寄存器每个时钟把数据向相邻触发器移动一位。
> - 可实现串并转换、延迟线和序列发生器。

## 一、寄存器

```svg
caption: 四位并行寄存器
<svg viewBox="0 0 360 150" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M30 45 H90 M30 65 H90 M30 85 H90 M30 105 H90" stroke="var(--teal)"/>
<rect x="90" y="30" width="44" height="28" rx="5" stroke="var(--accent)"/>
<rect x="90" y="60" width="44" height="28" rx="5" stroke="var(--accent)"/>
<rect x="90" y="90" width="44" height="28" rx="5" stroke="var(--accent)"/>
<rect x="90" y="120" width="44" height="28" rx="5" stroke="var(--accent)"/>
<text x="112" y="48" text-anchor="middle" font-size="10">D FF</text>
<text x="112" y="78" text-anchor="middle" font-size="10">D FF</text>
<text x="112" y="108" text-anchor="middle" font-size="10">D FF</text>
<text x="112" y="138" text-anchor="middle" font-size="10">D FF</text>
<path d="M134 44 H200 M134 74 H200 M134 104 H200 M134 134 H200" stroke="var(--muted)"/>
<path d="M200 30 V134" stroke="var(--muted)" stroke-dasharray="4 3"/>
<text x="205" y="90" font-size="11" fill="var(--muted)">共用时钟</text>
</svg>
```

```defs
定义 | 寄存器 | 由若干触发器组成，每个触发器存一位
注意 | 并行存取 | 所有位同时写入、同时读出
注意 | 清零端 | 异步清零可把寄存器整体置零
```

```math
label: 寄存器状态更新
Q_i^{n+1}=D_i\quad(\text{时钟沿到来时})
```

```example
title: 写入一个四位数据
step: 输入 $D_3D_2D_1D_0=1011$
step: 时钟上升沿到来
answer: 寄存器内容变为 1011 并保持到下一次写入
```

## 二、移位寄存器

```defs
定义 | 移位寄存器 | 每个时钟把数据从左向右（或反向）移动一位
方法 | 串入并出 | 串行输入一位，经过 n 个时钟后并行读出 n 位
方法 | 并入串出 | 并行装载后逐位串行输出
注意 | 方向 | 左移、右移或双向移位
```

```math
label: 右移寄存器的状态方程
Q_i^{n+1}=Q_{i+1}^n,\qquad Q_3^{n+1}=D_{in}
```

```example
title: 观察移位过程
step: 初值 0000，串行输入依次为 1、0、1、1
step: 四个时钟后寄存器内容为 1011
answer: 完成了串行到并行的转换
```

## 三、应用

```defs
定义 | 环形计数器 | 移位寄存器末位反馈到首位
定义 | 序列发生器 | 配合组合逻辑产生固定序列
注意 | 延迟线 | 移位寄存器可延迟信号若干时钟周期
```

> [!CAUTION] 移位方向别搞反
> 左移是高位向低位移动，还是相反，取决于教材约定。做题时以状态方程为准。

```quiz
choice | 四位寄存器可以存储多少位二进制 | 1 ;; 4 ;; 8 ;; 16 | B | 每个触发器存一位。
blank | 串入并出需要几个时钟才能装入四位数据 | 4 ;; 四个 | 每个时钟移入一位。
self | 说出移位寄存器的两个典型应用 | 串并转换和延迟线 | 还可用于序列发生器和环形计数。
```
