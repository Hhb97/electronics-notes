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

```svg
caption: 只用与非门搭出非、与、或
<svg viewBox="-2.9 21.3 560 321.7" width="560" height="321.7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="76" font-size="12" fill="var(--muted)" stroke="none">① 非门</text>
<path d="M130 72 L170 72" stroke="var(--accent)"/>
<circle cx="170" cy="72" r="3.4" fill="var(--accent)" stroke="none"/>
<path d="M170 72 L180 58" stroke="var(--accent)"/>
<path d="M170 72 L180 86" stroke="var(--accent)"/>
<text x="126" y="76" font-size="12" fill="var(--accent)" stroke="none" text-anchor="end">A</text>
<path d="M180 50 H202 A22 22 0 0 1 202 94 H180 Z" stroke="currentColor" fill="var(--surface)"/>
<circle cx="230" cy="72" r="6" stroke="currentColor" fill="var(--surface)"/>
<path d="M236 72 L286 72" stroke="var(--teal)"/>
<text x="292" y="76" font-size="12" fill="var(--teal)" stroke="none">= 非 A</text>
<text x="40" y="164" font-size="12" fill="var(--muted)" stroke="none">② 与门</text>
<path d="M130 148 L180 148" stroke="var(--accent)"/>
<path d="M130 172 L180 172" stroke="var(--accent)"/>
<text x="126" y="152" font-size="12" fill="var(--accent)" stroke="none" text-anchor="end">A</text>
<text x="126" y="176" font-size="12" fill="var(--accent)" stroke="none" text-anchor="end">B</text>
<path d="M180 138 H202 A22 22 0 0 1 202 182 H180 Z" stroke="currentColor" fill="var(--surface)"/>
<circle cx="230" cy="160" r="6" stroke="currentColor" fill="var(--surface)"/>
<path d="M236 160 L256 160" stroke="currentColor"/>
<circle cx="256" cy="160" r="3.4" fill="currentColor" stroke="none"/>
<path d="M256 160 L266 146" stroke="currentColor"/>
<path d="M256 160 L266 174" stroke="currentColor"/>
<path d="M266 138 H288 A22 22 0 0 1 288 182 H266 Z" stroke="currentColor" fill="var(--surface)"/>
<circle cx="316" cy="160" r="6" stroke="currentColor" fill="var(--surface)"/>
<path d="M322 160 L372 160" stroke="var(--teal)"/>
<text x="378" y="164" font-size="12" fill="var(--teal)" stroke="none">= A · B</text>
<text x="40" y="254" font-size="12" fill="var(--muted)" stroke="none">③ 或门</text>
<path d="M130 228 L152 228" stroke="var(--accent)"/>
<circle cx="152" cy="228" r="3.4" fill="var(--accent)" stroke="none"/>
<path d="M152 228 L162 218" stroke="var(--accent)"/>
<path d="M152 228 L162 238" stroke="var(--accent)"/>
<text x="126" y="232" font-size="12" fill="var(--accent)" stroke="none" text-anchor="end">A</text>
<path d="M162 211 H184 A17 17 0 0 1 184 245 H162 Z" stroke="currentColor" fill="var(--surface)"/>
<circle cx="207" cy="228" r="6" stroke="currentColor" fill="var(--surface)"/>
<path d="M213 228 L250 228" stroke="currentColor"/>
<path d="M130 278 L152 278" stroke="var(--accent)"/>
<circle cx="152" cy="278" r="3.4" fill="var(--accent)" stroke="none"/>
<path d="M152 278 L162 268" stroke="var(--accent)"/>
<path d="M152 278 L162 288" stroke="var(--accent)"/>
<text x="126" y="282" font-size="12" fill="var(--accent)" stroke="none" text-anchor="end">B</text>
<path d="M162 261 H184 A17 17 0 0 1 184 295 H162 Z" stroke="currentColor" fill="var(--surface)"/>
<circle cx="207" cy="278" r="6" stroke="currentColor" fill="var(--surface)"/>
<path d="M213 278 L250 278" stroke="currentColor"/>
<path d="M250 223 H272 A30 30 0 0 1 272 283 H250 Z" stroke="currentColor" fill="var(--surface)"/>
<circle cx="308" cy="253" r="6" stroke="currentColor" fill="var(--surface)"/>
<path d="M314 253 L364 253" stroke="var(--teal)"/>
<text x="370" y="257" font-size="12" fill="var(--teal)" stroke="none">= A + B</text>
<text x="330" y="330" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">与非门是完备集：只靠它就能搭出全部逻辑，这也是 74 系列大量用它的原因</text>
</svg>
```

三个搭法都很直接：两个输入接在一起就是**非门**；与非之后再取一次非就是**与门**；两个输入各自先取非、再做与非，按德摩根定律 $\overline{\bar A \cdot \bar B}=A+B$，得到的就是**或门**。

既然非、与、或都能搭出来，任意逻辑函数自然也能——与非门因此被称为**完备集**（或「通用门」）。这不只是理论上的性质：集成电路里只做一种门，版图、工艺和测试都更省，这正是 74 系列里与非门型号最多的原因。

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
