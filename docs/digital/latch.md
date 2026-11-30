---
level: 核心
summary: SR 锁存器、D 锁存器与 JK、D、T 触发器的特性方程和时序参数。
tags: [锁存器, 触发器, 电路图]
---

# 锁存器与触发器

> [!ABSTRACT]
> - 锁存器电平敏感，触发器边沿敏感。
> - JK 触发器功能最全，D 触发器最常用，T 触发器适合计数。
> - 分析时序电路先看触发器的特性方程。

## 一、锁存器

```svg
caption: 门控 SR 锁存器
<svg viewBox="0 0 340 150" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M40 50 H90 M40 100 H90" stroke="var(--teal)"/>
<text x="70" y="44" font-size="11" fill="var(--teal)">S</text>
<text x="70" y="94" font-size="11" fill="var(--teal)">R</text>
<path d="M90 35 V115 H180 V35 Z" stroke="var(--accent)"/>
<text x="135" y="80" text-anchor="middle" font-size="11" fill="var(--accent)">门控</text>
<path d="M180 55 H250 M180 95 H250" stroke="var(--muted)"/>
<text x="255" y="59" font-size="11">Q</text>
<text x="255" y="99" font-size="11">Q̄</text>
<path d="M115 130 V115" stroke="var(--muted)"/>
<text x="125" y="143" font-size="11" fill="var(--muted)">EN</text>
</svg>
```

```defs
定义 | SR 锁存器 | S 置 1，R 清 0，二者同时有效时状态不定
定义 | D 锁存器 | 只有一个数据输入 D，使状态跟随 D
注意 | 电平敏感 | 使能有效期间输出一直跟随输入，容易空翻
```

```math
label: SR 锁存器的特性表
S=0,R=0:\ Q\text{ 保持};\quad S=1,R=0:\ Q=1;\quad S=0,R=1:\ Q=0
```

```example
title: D 锁存器的行为
step: EN=1 时，Q 随 D 变化
step: EN=0 时，Q 保持 EN 变 0 前的值
answer: 这就是电平敏感的含义
```

## 二、触发器

```defs
定义 | 触发器 | 只在时钟边沿改变状态，克服锁存器空翻
定义 | JK 触发器 | J=K=1 时翻转，功能最完整
定义 | D 触发器 | 时钟沿到来时 Q=D
定义 | T 触发器 | T=1 时翻转，T=0 时保持
```

```math
label: 三种触发器的特性方程
Q^{n+1}=D\quad(\text{D}),\qquad Q^{n+1}=J\overline{Q^n}+\overline K Q^n\quad(\text{JK})
Q^{n+1}=T\oplus Q^n\quad(\text{T})
```

```example
title: JK 触发器状态计算
step: 当前 $Q^n=0$，$J=1$，$K=1$
step: $Q^{n+1}=1\cdot\overline0+\overline1\cdot0=1$
answer: 输出翻转到 1
```

## 三、时序参数

```defs
定义 | 建立时间 | 时钟沿前输入必须稳定的最短时间
定义 | 保持时间 | 时钟沿后输入必须保持稳定的最短时间
注意 | 违例后果 | 可能导致亚稳态，输出不确定
```

> [!CAUTION] 锁存器与触发器别混称
> 锁存器电平触发，触发器边沿触发。考试里「空翻」一般指锁存器在使能有效期间多次变化。

```quiz
choice | 触发器在什么时候改变状态 | 使能有效期间 ;; 时钟边沿 ;; 任意时刻 ;; 复位时 | B | 触发器是边沿敏感的。
blank | JK 触发器当 J=K=1 时输出 | 翻转 ;; 取反 | 计数应用的基础。
self | 说出锁存器与触发器的主要区别 | 锁存器电平敏感，触发器边沿敏感 | 触发器能避免空翻。
```
