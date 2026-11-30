---
level: 核心
summary: 二进制计数器、十进制计数器与环形计数器的工作原理和级联方法。
tags: [计数器, 时序逻辑, 电路图]
---

# 计数器

> [!ABSTRACT]
> - 计数器按时钟脉冲累加状态，是最常见的时序电路。
> - 异步计数器逐级触发，简单但有延迟累积。
> - 同步计数器共用时钟，速度快、时序干净。

## 一、异步二进制计数器

```svg
caption: 四级异步二进制计数器示意
<svg viewBox="17.2 129 583.6 152" width="583.6" height="152" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M40 210 L96 210" stroke="currentColor"/>
<path d="M96 210 L89 213.8 L89 206.2 Z" fill="currentColor" stroke="none"/>
<text x="40" y="200" font-size="12" fill="var(--muted)" stroke="none">CLK</text>
<rect x="96" y="150" width="74" height="84" rx="4" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M96 202.1 L108 210.5" stroke="var(--accent)"/>
<path d="M108 210.5 L96 218.9" stroke="var(--accent)"/>
<text x="137" y="197" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">FF0</text>
<rect x="226" y="150" width="74" height="84" rx="4" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M226 202.1 L238 210.5" stroke="var(--teal)"/>
<path d="M238 210.5 L226 218.9" stroke="var(--teal)"/>
<text x="267" y="197" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">FF1</text>
<rect x="356" y="150" width="74" height="84" rx="4" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M356 202.1 L368 210.5" stroke="var(--accent)"/>
<path d="M368 210.5 L356 218.9" stroke="var(--accent)"/>
<text x="397" y="197" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">FF2</text>
<rect x="486" y="150" width="74" height="84" rx="4" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M486 202.1 L498 210.5" stroke="var(--teal)"/>
<path d="M498 210.5 L486 218.9" stroke="var(--teal)"/>
<text x="527" y="197" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">FF3</text>
<path d="M96 210.5 L96 210" stroke="currentColor"/>
<path d="M170 170 L190 170 L190 210.5 L226 210.5" stroke="var(--teal)"/>
<text x="180" y="162" font-size="12" fill="var(--teal)" stroke="none">Q0</text>
<path d="M300 170 L320 170 L320 210.5 L356 210.5" stroke="var(--teal)"/>
<text x="310" y="162" font-size="12" fill="var(--teal)" stroke="none">Q1</text>
<path d="M430 170 L450 170 L450 210.5 L486 210.5" stroke="var(--teal)"/>
<text x="440" y="162" font-size="12" fill="var(--teal)" stroke="none">Q2</text>
<path d="M560 170 L590 170" stroke="var(--teal)"/>
<text x="570" y="162" font-size="12" fill="var(--teal)" stroke="none">Q3</text>
<text x="320" y="268" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">每级二分频，四级共 16 个状态</text>
</svg>
```

```defs
定义 | 异步计数器 | 低位触发器输出作为高位时钟，逐级翻转
定义 | 同步计数器 | 所有触发器共用同一时钟，状态同时更新
注意 | 分频关系 | 每级输出频率是前一级的一半
注意 | 模数 | n 位二进制计数器有 $2^n$ 个状态，称为模 $2^n$
```

```math
label: 计数器模数与分频
M=2^n,\qquad f_{Q_k}=\frac{f_{CLK}}{2^{k+1}}
```

```example
title: 三位计数器的状态序列
step: 初始 000，每个时钟沿加 1
step: 序列 000→001→010→011→100→101→110→111→000
answer: 模 8 计数器，最高位 Q2 是八分频输出
```

## 二、十进制计数器

```defs
定义 | 十进制计数器 | 只计 0 至 9，共 10 个状态
方法 | 反馈清零 | 计到 1010 时异步清零，回到 0000
注意 | 短暂状态 | 异步清零会出现极短的 1010 状态
```

```math
label: 十进制计数器的反馈条件
\text{当 }Q_3Q_2Q_1Q_0=1010\ \text{时产生清零信号}
```

```example
title: 用四位二进制计数器构成十进制
step: 四位计数器可计 0 至 15
step: 检测输出 1010（十进制 10）
step: 立即清零回到 0000
answer: 得到 0 至 9 循环的十进制计数器
```

## 三、特殊计数器

```defs
定义 | 环形计数器 | 一个 1 在触发器链中循环移动
定义 | 扭环形计数器 | 取反反馈，状态数为触发器数的两倍
注意 | 自启动 | 环形计数器需要初始化，否则无效状态无法进入循环
```

> [!CAUTION] 异步计数器不宜直接级联太多级
> 延迟累积会导致译码时出现毛刺。高速场合用同步计数器。

## 四、用集成计数器做任意模值

集成计数器只有 $2^n$ 进制，要得到模 10、模 7，靠的是「提前清零」或「提前置数」。两种做法的差别在同步与异步，直接影响可靠性。

```defs
方法 | 反馈清零法 | 计到第 $N$ 个状态时产生清零信号，电路只经过 $N$ 个状态
方法 | 反馈置数法 | 计到终值后把初值置回，$M=2^n-N_{预置}$
注意 | 同步优于异步 | 异步清零会多出一个极窄的过渡状态，容易引起误动作
```

```math
label: 置数法的初值
N_{预置}=2^{n}-M
```

```example
title: 用 74LS161 做模 10 计数器
step: $2^4=16$，$M=10$，置数初值 $16-10=6$，即 $0110$
step: 计到 $1001$（9）时最高位与最低位同时为 1，用它产生同步置数信号 $\overline{LD}$
step: 下一个时钟回到 $0110$，循环 10 个状态
answer: 若改用异步清零，计到 $1010$ 才清零，$1010$ 会短暂出现，这就是毛刺来源
```

## 五、自测清单

- [ ] 能用置数法算出模 $M$ 计数器的初值
- [ ] 能解释同步清零与异步清零在波形上的差别
- [ ] 能说出为什么模值不必是 2 的幂

```quiz
choice | 四位二进制计数器的模数是 | 4 ;; 8 ;; 16 ;; 10 | C | 模数 $2^4=16$。
blank | 同步计数器的所有触发器共用同一个 | 时钟 ;; CLK | 因此状态同时更新。
self | 说出异步计数器的缺点 | 逐级触发导致延迟累积，译码易出毛刺 | 同步计数器可避免这个问题。
```
