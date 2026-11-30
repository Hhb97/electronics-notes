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
<svg viewBox="64.4 45.8 560 191.2" width="560" height="191.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="200" y="66" width="120" height="120" rx="6" stroke="var(--accent)" fill="var(--surface)"/>
<text x="260" y="132" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">与阵列</text>
<rect x="380" y="66" width="120" height="120" rx="6" stroke="var(--teal)" fill="var(--surface)"/>
<text x="440" y="132" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">或阵列</text>
<path d="M110 92 L196 92" stroke="var(--teal)"/>
<path d="M196 92 L189 95.8 L189 88.2 Z" fill="var(--teal)" stroke="none"/>
<path d="M110 112 L196 112" stroke="var(--teal)"/>
<path d="M196 112 L189 115.8 L189 108.2 Z" fill="var(--teal)" stroke="none"/>
<path d="M110 132 L196 132" stroke="var(--teal)"/>
<path d="M196 132 L189 135.8 L189 128.2 Z" fill="var(--teal)" stroke="none"/>
<text x="110" y="78" font-size="11.5" fill="var(--teal)" stroke="none">输入</text>
<path d="M320 92 L376 92" stroke="var(--accent)"/>
<path d="M376 92 L369 95.8 L369 88.2 Z" fill="var(--accent)" stroke="none"/>
<path d="M320 124 L376 124" stroke="var(--accent)"/>
<path d="M376 124 L369 127.8 L369 120.2 Z" fill="var(--accent)" stroke="none"/>
<path d="M500 124 L560 124" stroke="var(--muted)"/>
<path d="M560 124 L553 127.8 L553 120.2 Z" fill="var(--muted)" stroke="none"/>
<text x="566" y="129" font-size="11.5" fill="var(--muted)" stroke="none">输出</text>
<text x="320" y="224" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">与阵列出乘积项，或阵列求和</text>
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

## 四、状态机的三段式写法

用 HDL 写状态机，最容易出问题的是「一个 always 块里既写次态又写输出」。三段式把状态寄存、次态逻辑、输出逻辑拆开，可读性和可综合性都最好。

```verilog
// 第一段：状态寄存器（时序）
always @(posedge clk or negedge rst_n)
  if (!rst_n) state <= S0; else state <= next;

// 第二段：次态逻辑（组合）
always @(*) begin
  next = state;                      // 默认保持，避免锁存器
  case (state)
    S0: next = start ? S1 : S0;
    S1: next = done  ? S2 : S1;
    S2: next = S0;
    default: next = S0;
  endcase
end

// 第三段：输出逻辑（组合或时序）
assign busy = (state == S1);
```

```defs
方法 | 三段式 | 状态寄存器 + 次态组合 + 输出逻辑，各写一个 always
注意 | 组合块必须给默认值 | 否则综合出锁存器，仿真与硬件不一致
注意 | 输出最好寄存一拍 | 组合输出带毛刺，跨模块传递会误触发
```

> [!TIP] 先画状态图再写代码
> 状态图的每条箭头对应 case 里的一个分支。图画不全，代码一定漏分支；`default` 分支就是给漏掉的状态兜底。

## 五、自测清单

- [ ] 能说出三段式各段分别描述什么，为什么不能合并成一段
- [ ] 能解释组合逻辑块不给默认值会综合出什么
- [ ] 能说明状态机输出寄存一拍的好处

```quiz
choice | Verilog 中描述组合逻辑常用 | always @(posedge clk) ;; assign ;; 非阻塞赋值 ;; 状态机 | B | assign 用于连续赋值，描述组合逻辑。
blank | 时序逻辑中推荐使用的赋值符号是 | `<=` ;; 非阻塞赋值 | 避免仿真竞争。
self | 说出阻塞与非阻塞赋值的适用场景 | 组合逻辑用阻塞赋值，时序逻辑用非阻塞赋值 | 混用可能导致仿真与综合不一致。
```
