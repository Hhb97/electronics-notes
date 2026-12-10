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
<svg viewBox="-7 57.4 610.9 191.6" width="610.9" height="191.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="70" y="92" width="84" height="86" rx="4" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M70 145.3 L82 153.9" stroke="var(--accent)"/>
<path d="M82 153.9 L70 162.5" stroke="var(--accent)"/>
<text x="116" y="140" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">D FF</text>
<path d="M26 112 L66 112" stroke="var(--teal)"/>
<path d="M66 112 L60 115.3 L60 108.7 Z" fill="var(--teal)" stroke="none"/>
<text x="26" y="100" font-size="11.5" fill="var(--teal)" stroke="none">D0</text>
<path d="M158 112 L192 112" stroke="var(--muted)"/>
<path d="M192 112 L186 115.3 L186 108.7 Z" fill="var(--muted)" stroke="none"/>
<text x="162" y="98" font-size="12.5" fill="var(--muted)" stroke="none">Q0</text>
<rect x="202" y="92" width="84" height="86" rx="4" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M202 145.3 L214 153.9" stroke="var(--accent)"/>
<path d="M214 153.9 L202 162.5" stroke="var(--accent)"/>
<text x="248" y="140" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">D FF</text>
<path d="M158 112 L198 112" stroke="var(--teal)"/>
<path d="M198 112 L192 115.3 L192 108.7 Z" fill="var(--teal)" stroke="none"/>
<text x="158" y="100" font-size="11.5" fill="var(--teal)" stroke="none">D1</text>
<path d="M290 112 L324 112" stroke="var(--muted)"/>
<path d="M324 112 L318 115.3 L318 108.7 Z" fill="var(--muted)" stroke="none"/>
<text x="294" y="98" font-size="12.5" fill="var(--muted)" stroke="none">Q1</text>
<rect x="334" y="92" width="84" height="86" rx="4" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M334 145.3 L346 153.9" stroke="var(--accent)"/>
<path d="M346 153.9 L334 162.5" stroke="var(--accent)"/>
<text x="380" y="140" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">D FF</text>
<path d="M290 112 L330 112" stroke="var(--teal)"/>
<path d="M330 112 L324 115.3 L324 108.7 Z" fill="var(--teal)" stroke="none"/>
<text x="290" y="100" font-size="11.5" fill="var(--teal)" stroke="none">D2</text>
<path d="M422 112 L456 112" stroke="var(--muted)"/>
<path d="M456 112 L450 115.3 L450 108.7 Z" fill="var(--muted)" stroke="none"/>
<text x="426" y="98" font-size="12.5" fill="var(--muted)" stroke="none">Q2</text>
<rect x="466" y="92" width="84" height="86" rx="4" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M466 145.3 L478 153.9" stroke="var(--accent)"/>
<path d="M478 153.9 L466 162.5" stroke="var(--accent)"/>
<text x="512" y="140" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">D FF</text>
<path d="M422 112 L462 112" stroke="var(--teal)"/>
<path d="M462 112 L456 115.3 L456 108.7 Z" fill="var(--teal)" stroke="none"/>
<text x="422" y="100" font-size="11.5" fill="var(--teal)" stroke="none">D3</text>
<path d="M554 112 L588 112" stroke="var(--muted)"/>
<path d="M588 112 L582 115.3 L582 108.7 Z" fill="var(--muted)" stroke="none"/>
<text x="558" y="98" font-size="12.5" fill="var(--muted)" stroke="none">Q3</text>
<path d="M60 210 L540 210" stroke="var(--teal)" stroke-dasharray="4 4"/>
<path d="M76 210 L76 154" stroke="var(--teal)"/>
<path d="M208 210 L208 154" stroke="var(--teal)"/>
<path d="M340 210 L340 154" stroke="var(--teal)"/>
<path d="M472 210 L472 154" stroke="var(--teal)"/>
<text x="60" y="236" font-size="12" fill="var(--teal)" stroke="none">同一时钟沿更新四位数据</text>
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

```svg
caption: 数据一拍走一位
<svg viewBox="25.5 39.2 674.5 305.7" width="674.5" height="305.7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="44" y="84" font-size="12" fill="var(--accent)" stroke="none">串行输入</text>
<path d="M116 80 L168 80" stroke="var(--accent)"/>
<path d="M168 80 L162 83.3 L162 76.7 Z" fill="var(--accent)" stroke="none"/>
<rect x="170" y="56" width="90" height="46" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="215" y="85" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">Q0</text>
<path d="M260 80 L280 80" stroke="var(--muted)"/>
<path d="M280 80 L274 83.3 L274 76.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="280" y="56" width="90" height="46" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="325" y="85" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">Q1</text>
<path d="M370 80 L390 80" stroke="var(--muted)"/>
<path d="M390 80 L384 83.3 L384 76.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="390" y="56" width="90" height="46" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="435" y="85" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">Q2</text>
<path d="M480 80 L500 80" stroke="var(--muted)"/>
<path d="M500 80 L494 83.3 L494 76.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="500" y="56" width="90" height="46" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="545" y="85" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">Q3</text>
<path d="M590 80 L636 80" stroke="var(--teal)"/>
<path d="M636 80 L630 83.3 L630 76.7 Z" fill="var(--teal)" stroke="none"/>
<text x="642" y="84" font-size="12" fill="var(--teal)" stroke="none">串行输出</text>
<text x="60" y="140" font-size="11.5" fill="var(--muted)" stroke="none">输入 1、0、1、1</text>
<text x="60" y="168" font-size="11.5" fill="var(--muted)" stroke="none">初始</text>
<text x="215" y="168" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="325" y="168" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="435" y="168" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="545" y="168" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="60" y="192" font-size="11.5" fill="var(--muted)" stroke="none">CLK 1</text>
<text x="215" y="192" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<text x="325" y="192" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="435" y="192" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="545" y="192" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="60" y="216" font-size="11.5" fill="var(--muted)" stroke="none">CLK 2</text>
<text x="215" y="216" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="325" y="216" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<text x="435" y="216" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="545" y="216" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="60" y="240" font-size="11.5" fill="var(--muted)" stroke="none">CLK 3</text>
<text x="215" y="240" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<text x="325" y="240" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="435" y="240" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<text x="545" y="240" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="60" y="264" font-size="11.5" fill="var(--muted)" stroke="none">CLK 4</text>
<text x="215" y="264" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<text x="325" y="264" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<text x="435" y="264" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="545" y="264" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<text x="360" y="310" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">每来一个时钟，整排右移一位，新数据从左边挤进来</text>
<text x="360" y="332" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">连续四拍之后，串行来的 1011 就并排躺在四个 Q 上——串并转换就是这么做的</text>
</svg>
```

移位寄存器的全部内容就是这一句：**每来一个时钟，整排数据右移一位，新数据从左边挤进来**。图里串行送进 1、0、1、1，四拍之后这四位就并排躺在 Q0~Q3 上了。

串并转换就是这么实现的：串行口一位一位收，收满 n 拍后一次性并行取走。反过来并串转换则是先并行置数，再一拍一拍移出去。UART、SPI 这些串行接口的收发移位寄存器，做的都是这件事。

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

## 四、串并转换与序列检测

移位寄存器最常用的两个身份：把串行数据攒成并行（串并转换），以及把最近几位历史摆在眼前供组合逻辑判断（序列检测）。

```defs
方法 | 串入并出 | 数据逐位进入，$n$ 个时钟后输出端得到 $n$ 位并行数据
方法 | 并入串出 | 一次装入，然后每个时钟移出一位，用于发送
方法 | 序列检测 | 用移位寄存器保存最近 $n$ 位，再用与门比对固定模式
注意 | 时钟数 | 串转并必须等满 $n$ 个时钟才能读，提前读会读到旧数据
```

```example
title: 检测串行序列 1011
step: 数据从 $D_{in}$ 逐位右移进 4 位寄存器 $Q_3Q_2Q_1Q_0$
step: 检测条件写成 $Q_3\bar Q_2Q_1Q_0=1$
step: 用一只四输入与门（$Q_2$ 经非门）输出检测脉冲
answer: 每来一位都比较一次，检测到就出一拍高电平；改变接法即可检测任意 4 位模式
```

## 五、自测清单

- [ ] 能说出串转并需要几个时钟周期，为什么
- [ ] 能用移位寄存器加与门写出检测任意 $n$ 位序列的条件
- [ ] 能区分移位寄存器的「移位」和「计数」两种用法

```quiz
choice | 四位寄存器可以存储多少位二进制 | 1 ;; 4 ;; 8 ;; 16 | B | 每个触发器存一位。
blank | 串入并出需要几个时钟才能装入四位数据 | 4 ;; 四个 | 每个时钟移入一位。
self | 说出移位寄存器的两个典型应用 | 串并转换和延迟线 | 还可用于序列发生器和环形计数。
```
