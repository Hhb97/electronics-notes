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
<svg viewBox="42.5 65.5 560 209.4" width="560" height="209.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="255" y="84" width="140" height="96" rx="6" stroke="var(--accent)" fill="var(--surface)"/>
<text x="325" y="126" font-size="15" fill="var(--accent)" stroke="none" text-anchor="middle">SR</text>
<text x="325" y="146" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">锁存器</text>
<path d="M140 110 L251 110" stroke="var(--teal)"/>
<path d="M251 110 L244 113.8 L244 106.2 Z" fill="var(--teal)" stroke="none"/>
<text x="196" y="102" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">S</text>
<path d="M140 154 L251 154" stroke="var(--teal)"/>
<path d="M251 154 L244 157.8 L244 150.2 Z" fill="var(--teal)" stroke="none"/>
<text x="196" y="146" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">R</text>
<path d="M325 232 L325 184" stroke="var(--muted)"/>
<path d="M325 184 L328.9 191 L321.1 191 Z" fill="var(--muted)" stroke="none"/>
<text x="340" y="214" font-size="12" fill="var(--muted)" stroke="none">EN</text>
<path d="M409 110 L510 110" stroke="var(--muted)"/>
<path d="M510 110 L503 113.8 L503 106.2 Z" fill="var(--muted)" stroke="none"/>
<text x="440" y="102" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">Q</text>
<path d="M409 154 L510 154" stroke="var(--muted)"/>
<path d="M510 154 L503 157.8 L503 150.2 Z" fill="var(--muted)" stroke="none"/>
<text x="440" y="146" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">Q̅</text>
<text x="320" y="262" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">EN = 1 时按 S、R 置位或复位；EN = 0 时保持原状态</text>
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

## 四、触发器之间怎么换

实际设计里常要求「用 JK 触发器实现 D 触发器」这类转换。不用重新推导状态表，只要写激励方程：让目标触发器的次态等于源触发器的次态。

```defs
方法 | 转换三步 | 写出目标次态 $Q^*$ → 查源触发器的激励表 → 解出激励端的表达式
公式 | JK 的激励表 | $Q^*=0$ 时 $J=0$、$K=\times$；$Q^*=1$ 时 $J=\times$、$K=0$
注意 | 转换会多一级延迟 | 激励端由组合逻辑产生，路径变长，最高频率下降
```

```math
label: T 触发器的次态
Q^{*}=T\oplus Q
```

```example
title: JK 改造成 D
step: D 触发器要求 $Q^*=D$，与现态无关
step: 查 JK 激励表：$D=0$ 时置 0（$J=0,K=1$）；$D=1$ 时置 1（$J=1,K=0$）
step: 合并得 $J=D$、$K=\bar D$
answer: 一只非门加在 $K$ 端即可；这也是 7474 内部的实际结构
```

| 源 → 目标 | 激励端接法 |
| --- | --- |
| JK → D | $J=D$，$K=\bar D$ |
| JK → T | $J=K=T$ |
| D → T | $D=T\oplus Q$ |

## 五、自测清单

- [ ] 能写出 JK 与 D 的激励表，并完成 JK→D 的转换
- [ ] 能解释转换后为什么最高工作频率会下降
- [ ] 能用 $D=T\oplus Q$ 把 D 触发器改成 T 触发器

```quiz
choice | 触发器在什么时候改变状态 | 使能有效期间 ;; 时钟边沿 ;; 任意时刻 ;; 复位时 | B | 触发器是边沿敏感的。
blank | JK 触发器当 J=K=1 时输出 | 翻转 ;; 取反 | 计数应用的基础。
self | 说出锁存器与触发器的主要区别 | 锁存器电平敏感，触发器边沿敏感 | 触发器能避免空翻。
```
