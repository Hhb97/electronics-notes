---
level: 衔接
summary: 基本逻辑门符号、真值表与布尔代数定律，用代数方法化简逻辑表达式。
tags: [逻辑门, 布尔代数, 电路图]
---

# 逻辑门与布尔代数

> [!ABSTRACT]
> - 与、或、非是三种基本逻辑，其余门都由它们组合。
> - 真值表列出所有输入组合对应的输出。
> - 布尔代数用于化简逻辑式，减少实际门电路数量。

## 一、基本逻辑门

```svg
caption: 与门、或门、非门符号
<svg viewBox="0 0 360 180" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<text x="70" y="20" text-anchor="middle" font-size="12" fill="var(--accent)">与门 &amp;</text>
<path d="M20 50 H45 Q75 50 75 80 Q75 110 45 110 H20 Z" stroke="var(--accent)"/>
<path d="M20 60 H40 M20 100 H40" stroke="var(--accent)"/>
<path d="M75 80 H110" stroke="var(--accent)"/>
<text x="180" y="20" text-anchor="middle" font-size="12" fill="var(--teal)">或门 ≥1</text>
<path d="M130 50 Q160 50 175 80 Q160 110 130 110 Q150 80 130 50 Z" stroke="var(--teal)"/>
<path d="M130 60 H150 M130 100 H150" stroke="var(--teal)"/>
<path d="M175 80 H210" stroke="var(--teal)"/>
<text x="290" y="20" text-anchor="middle" font-size="12">非门</text>
<path d="M250 50 L250 110 L290 80 Z" stroke="currentColor"/>
<circle cx="298" cy="80" r="6" stroke="currentColor"/>
<path d="M304 80 H335" stroke="currentColor"/>
<path d="M225 80 H250" stroke="currentColor"/>
</svg>
```

```defs
定义 | 与 | 所有输入为 1 时输出才为 1，$Y=A\cdot B$
定义 | 或 | 任一输入为 1 时输出就为 1，$Y=A+B$
定义 | 非 | 输出与输入相反，$Y=\overline A$
定义 | 异或 | 输入不同时输出 1，$Y=A\oplus B$
```

```math
label: 基本逻辑表达式
Y_{AND}=AB,\qquad Y_{OR}=A+B,\qquad Y_{NOT}=\overline A,\qquad Y_{XOR}=\overline AB+A\overline B
```

```example
title: 列与门真值表
step: 两个输入 A、B，共有四种组合
step: 逐行计算 $Y=AB$
step: 00→0，01→0，10→0，11→1
answer: 只有两输入都为 1 时输出为 1
```

## 二、布尔代数定律

```defs
定律 | 交换律 | $A+B=B+A$，$AB=BA$
定律 | 结合律 | $(A+B)+C=A+(B+C)$
定律 | 分配律 | $A(B+C)=AB+AC$
定律 | 吸收律 | $A+AB=A$
定律 | 德摩根律 | $\overline{A+B}=\overline A\cdot\overline B$
```

```math
label: 两个最常用的化简式
A+\overline A B=A+B,\qquad \overline{A+B}=\overline A\overline B
```

```example
title: 化简逻辑式
step: $Y=A+AB+\overline A B$
step: $A+AB=A$（吸收律）
step: 剩下 $A+\overline AB=A+B$
answer: $Y=A+B$，门电路数量显著减少
```

## 三、与非门与或非门

```defs
定义 | 与非门 | 先与后非，是通用门，可构造任意逻辑
定义 | 或非门 | 先或后非，同样是通用门
注意 | 通用性 | 只用与非门就能实现与、或、非三种基本运算
```

> [!CAUTION] 别把 $A+\overline A$ 写成 $A$
> $A+\overline A=1$，不是 $A$。互补相加恒为 1，这是最容易写错的一条。

```quiz
choice | 异或门在两输入相同时输出 | 0 ;; 1 ;; 不确定 ;; 高阻 | A | 相同输入异或结果为 0。
blank | 德摩根律 $\\overline{A+B}=$ | $\\overline A\\cdot\\overline B$ ;; 非A乘非B | 或的非等于非的与。
self | 说出与非门被称为通用门的原因 | 仅用与非门就能实现与、或、非等任意逻辑功能 | 可通过连接输入端构造反相器和组合逻辑。
```
