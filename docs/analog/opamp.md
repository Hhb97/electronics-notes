---
level: 核心
summary: 运算放大器的符号、理想模型与虚短虚断两条分析法则。
tags: [运放, 虚短虚断, 电路图]
---

# 运算放大器与理想模型

> [!ABSTRACT]
> - 运放是高增益差分放大器，有两个输入端和一个输出端。
> - 理想运放：开环增益无穷大、输入电阻无穷大、输出电阻为零。
> - 负反馈下用「虚短、虚断」分析，几乎不需要看内部电路。

## 一、运放符号与端口

```svg
caption: 运算放大器符号
<svg viewBox="0 0 340 170" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M110 30 L110 140 L240 85 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<path d="M40 55 H110" stroke="currentColor"/>
<path d="M40 115 H110" stroke="currentColor"/>
<path d="M240 85 H310" stroke="var(--teal)"/>
<text x="90" y="50" font-size="12">−</text>
<text x="90" y="122" font-size="12">+</text>
<text x="150" y="88" font-size="12" fill="var(--accent)">A→∞</text>
<text x="270" y="75" font-size="12" fill="var(--teal)">v_o</text>
<text x="45" y="45" font-size="11" fill="var(--muted)">反相输入</text>
<text x="45" y="138" font-size="11" fill="var(--muted)">同相输入</text>
</svg>
```

```defs
定义 | 同相输入 | 输入电压升高使输出升高，标记为 +
定义 | 反相输入 | 输入电压升高使输出降低，标记为 −
定义 | 差模输入 | $v_d=v_+-v_-$
注意 | 开环增益 | 理想运放 $A_{od}\to\infty$，实际约 $10^5$ 以上
```

```math
label: 运放的基本关系
v_o=A_{od}(v_+-v_-),\qquad A_{od}\to\infty
```

```example
title: 理解开环状态
step: 若 $v_+>v_-$，则 $v_d>0$，输出趋向正饱和
step: 若 $v_+<v_-$，输出趋向负饱和
step: 开环时运放相当于比较器
answer: 线性放大必须引入负反馈
```

## 二、虚短与虚断

```defs
规则 | 虚短 | 负反馈且工作在线性区时，$v_+\approx v_-$
规则 | 虚断 | 输入电阻无穷大，$i_+\approx i_-\approx0$
注意 | 前提条件 | 必须存在负反馈且输出未饱和
注意 | 分析顺序 | 先由虚断列电流方程，再由虚短列电压关系
```

```math
label: 两条黄金法则
v_+=v_-\quad(\text{虚短}),\qquad i_+=i_-=0\quad(\text{虚断})
```

```example
title: 用虚短虚断分析电压跟随器
step: 输出直接接回反相输入，构成负反馈
step: 虚断：同相端不取电流，故 $v_+=v_i$
step: 虚短：$v_-=v_+=v_i$
step: 输出直接连反相端，故 $v_o=v_-$
answer: $v_o=v_i$，电压增益为 1
```

> [!TIP] 虚短不是真的短路
> 两个输入端电位相等，但没有电流流过。这是理想化的推理工具，不是物理连接。

```quiz
choice | 虚短成立的前提是 | 开环 ;; 有负反馈且工作在线性区 ;; 输出饱和 ;; 任意情况 | B | 只有负反馈下才可用虚短。
blank | 虚断是指输入端电流近似为 | 0 ;; 零 | 输入电阻无穷大。
self | 说出虚短与虚断的含义 | 两输入端电位相等、输入电流近似为零 | 分别来自开环增益无穷大和输入电阻无穷大。
```
