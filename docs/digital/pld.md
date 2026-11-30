---
level: 进阶
summary: PLD 可编程逻辑器件的基本结构，以及 Verilog 的组合与时序描述入门。
tags: [PLD, Verilog, 进阶]
---

# PLD 与 Verilog 入门

> [!ABSTRACT]
> - PLD 通过配置内部连接实现任意逻辑功能。
> - Verilog 用代码描述电路，分可综合与仿真两类写法。
> - 组合逻辑用 assign，时序逻辑用 always 块。

## 一、PLD 基础

```svg
caption: PLD 的与阵列、或阵列结构
<svg viewBox="0 0 360 160" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
<path d="M40 40 H120 M40 65 H120 M40 90 H120" stroke="var(--teal)"/>
<text x="70" y="28" font-size="11" fill="var(--teal)">输入</text>
<rect x="120" y="25" width="80" height="95" rx="6" stroke="var(--accent)"/>
<text x="160" y="78" text-anchor="middle" font-size="11" fill="var(--accent)">与阵列</text>
<path d="M200 50 H250 M200 90 H250" stroke="var(--accent)"/>
<rect x="250" y="25" width="70" height="95" rx="6" stroke="var(--teal)"/>
<text x="285" y="78" text-anchor="middle" font-size="11" fill="var(--teal)">或阵列</text>
<path d="M320 70 H350" stroke="var(--muted)"/>
<text x="340" y="60" font-size="11" fill="var(--muted)">输出</text>
</svg>
```

```defs
定义 | PLD | 可编程逻辑器件，内部含可编程的与阵列或或阵列
定义 | PAL | 与阵列可编程、或阵列固定
定义 | PLA | 与阵列和或阵列都可编程
注意 | FPGA | 由大量可编程逻辑单元和互连组成，规模更大
```

```math
label: PLD 实现的逻辑形式
Y=\sum_{k}\left(\prod_{i} x_i^{\alpha_i}\right),\qquad \alpha_i\in\{0,1\}
```

```example
title: 用 PLA 实现函数
step: 函数 $Y=AB+\overline AC$
step: 与阵列产生乘积项 $AB$ 与 $\overline AC$
step: 或阵列把两个乘积项相加
answer: 即得到所需逻辑函数
```

## 二、Verilog 组合描述

```defs
定义 | assign | 连续赋值，用于描述组合逻辑
注意 | 阻塞赋值 | 组合逻辑中可用 `=` 在 always 块内
注意 | 敏感列表 | always @(*) 自动包含所有右端变量
```

```math
label: 组合逻辑的 Verilog 写法
assign Y = (A & B) | (~A & C);
```

```example
title: 描述一个二选一选择器
step: 输入 a、b、sel，输出 y
step: `assign y = sel ? b : a;`
answer: sel 为 1 时选 b，否则选 a
```

## 三、Verilog 时序描述

```defs
定义 | 非阻塞赋值 | `<=`，时序逻辑中推荐使用，避免仿真竞争
注意 | 时钟沿 | `always @(posedge clk)` 描述上升沿触发
注意 | 复位 | 同步复位在时钟沿判断，异步复位写在敏感列表
```

```math
label: D 触发器的 Verilog 写法
always @(posedge clk) q <= d;
```

> [!CAUTION] 组合逻辑别用非阻塞赋值
> 组合逻辑通常用 assign 或 always @(*) 加阻塞赋值 `=`。混用会导致仿真与综合不一致。

```quiz
choice | Verilog 中描述组合逻辑常用 | always @(posedge clk) ;; assign ;; 非阻塞赋值 ;; 状态机 | B | assign 用于连续赋值，描述组合逻辑。
blank | 时序逻辑中推荐使用的赋值符号是 | `<=` ;; 非阻塞赋值 | 避免仿真竞争。
self | 说出阻塞与非阻塞赋值的适用场景 | 组合逻辑用阻塞赋值，时序逻辑用非阻塞赋值 | 混用可能导致仿真与综合不一致。
```
