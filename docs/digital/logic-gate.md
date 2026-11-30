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
<svg viewBox="-10.2 13.9 599.9 199.1" width="599.9" height="199.1" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="73" y="46" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">与门  Y = A·B</text>
<path d="M14 94 L46 94" stroke="var(--accent)"/>
<path d="M14 126 L46 126" stroke="var(--accent)"/>
<text x="10" y="88" font-size="11.5" fill="var(--muted)" stroke="none">A</text>
<text x="10" y="140" font-size="11.5" fill="var(--muted)" stroke="none">B</text>
<path d="M46 78 H68 A32 32 0 0 1 68 142 H46 Z" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M104 110 L148 110" stroke="var(--accent)"/>
<path d="M148 110 L142 113.3 L142 106.7 Z" fill="var(--accent)" stroke="none"/>
<text x="300" y="46" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">或门  Y = A + B</text>
<path d="M236 94 L272 94" stroke="var(--teal)"/>
<path d="M236 126 L272 126" stroke="var(--teal)"/>
<text x="232" y="88" font-size="11.5" fill="var(--muted)" stroke="none">A</text>
<text x="232" y="140" font-size="11.5" fill="var(--muted)" stroke="none">B</text>
<path d="M268 78 C298.6 82.8 322.4 95.6 336 110 C322.4 124.4 298.6 137.2 268 142 C288.4 122.2 288.4 97.8 268 78 Z" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M340 110 L382 110" stroke="var(--teal)"/>
<path d="M382 110 L376 113.3 L376 106.7 Z" fill="var(--teal)" stroke="none"/>
<text x="517" y="46" font-size="12" fill="currentColor" stroke="none" text-anchor="middle">非门  Y = A̅</text>
<path d="M458 110 L490 110" stroke="currentColor"/>
<text x="454" y="100" font-size="11.5" fill="var(--muted)" stroke="none">A</text>
<path d="M490 78 L490 142 L530 110 Z" stroke="currentColor" fill="var(--surface)"/>
<circle cx="537" cy="110" r="7" stroke="currentColor" fill="var(--surface)"/>
<path d="M545 110 L578 110" stroke="currentColor"/>
<path d="M578 110 L572 113.3 L572 106.7 Z" fill="currentColor" stroke="none"/>
<text x="294" y="200" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">同一逻辑功能可以用不同门实现</text>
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

## 四、用与非门实现任意逻辑

实际芯片里与非门最便宜，所以「化简到与非形式」是标准收尾动作。方法只有一条：表达式两次取反，再用德摩根把外面的反号压到每一项上。

```defs
定理 | 与非门完备性 | 只用与非门可以搭出与、或、非，因此能搭出任何组合逻辑
方法 | 两次取反 | $Y=\overline{\overline{Y}}$，把内层反号用德摩根展开成与非
定理 | 德摩根 | 反号进括号，与或互换
```

```math
label: 德摩根两条
\overline{A+B}=\bar A\cdot\bar B,\qquad \overline{A\cdot B}=\bar A+\bar B
```

```example
title: 把 $Y=AB+\bar C$ 变成与非门电路
step: 两次取反：$Y=\overline{\overline{AB+\bar C}}=\overline{\overline{AB}\cdot\overline{\bar C}}$
step: $\overline{AB}$ 是一个与非门输出；$\overline{\bar C}$ 把 $C$ 同时接两个输入即可
step: 最后一级再把两者与非
answer: 共 3 个与非门；若用与或式实现，需要 1 个非门 + 2 个与门 + 1 个或门，共 4 个
```

## 五、自测清单

- [ ] 能把一个与或式改写成纯与非形式，并数出门的数量
- [ ] 能默写德摩根两条并说明「反号进括号」的规则
- [ ] 能解释为什么只用与非门就能实现任意逻辑

```quiz
choice | 异或门在两输入相同时输出 | 0 ;; 1 ;; 不确定 ;; 高阻 | A | 相同输入异或结果为 0。
blank | 德摩根律 $\\overline{A+B}=$ | $\\overline A\\cdot\\overline B$ ;; 非A乘非B | 或的非等于非的与。
self | 说出与非门被称为通用门的原因 | 仅用与非门就能实现与、或、非等任意逻辑功能 | 可通过连接输入端构造反相器和组合逻辑。
```
