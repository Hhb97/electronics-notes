---
level: 进阶
summary: 把门和触发器拼成系统：控制器与数据通路的分工、时钟与复位怎么设计、总线与握手怎么约定。
tags: [数字系统, 时钟, 复位, 握手]
---

# 数字系统是怎么拼起来的

> [!ABSTRACT]
> - 任何数字系统都能拆成四块：控制器、数据通路、存储、输入输出。
> - 同步设计只有一条铁律：所有状态更新都听同一个时钟。
> - 复位要「异步置位、同步释放」，否则释放时刻不确定会带来亚稳态。
> - 模块之间传递数据，必须有握手或明确的时序约定。

```svg
caption: 一个最小数字系统的四个部分与总线连接
<svg viewBox="-30.1 35.5 560 269.5" width="560" height="269.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="40" y="60" width="88" height="50" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="84" y="89.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">输入输出</text>
<rect x="172" y="60" width="100" height="50" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="222" y="89.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">控制器</text>
<rect x="316" y="60" width="110" height="50" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="371" y="89.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">数据通路</text>
<rect x="316" y="156" width="110" height="46" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="371" y="183.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">存储器</text>
<rect x="172" y="156" width="100" height="46" rx="8" stroke="var(--muted)" fill="var(--surface)"/>
<text x="222" y="183.5" font-size="13" fill="var(--muted)" stroke="none" text-anchor="middle">时钟与复位</text>
<path d="M132 78 L168 78" stroke="currentColor"/>
<path d="M168 78 L162 81.3 L162 74.7 Z" fill="currentColor" stroke="none"/>
<path d="M168 94 L132 94" stroke="currentColor"/>
<path d="M132 94 L138 90.7 L138 97.3 Z" fill="currentColor" stroke="none"/>
<path d="M276 85 L312 85" stroke="currentColor"/>
<path d="M312 85 L306 88.3 L306 81.7 Z" fill="currentColor" stroke="none"/>
<text x="292" y="76" font-size="10.5" fill="var(--muted)" stroke="none">使能</text>
<path d="M371 114 L371 152" stroke="currentColor"/>
<path d="M371 152 L367.7 146 L374.3 146 Z" fill="currentColor" stroke="none"/>
<path d="M357 152 L357 114" stroke="currentColor"/>
<path d="M357 114 L360.3 120 L353.7 120 Z" fill="currentColor" stroke="none"/>
<text x="380" y="140" font-size="10.5" fill="var(--muted)" stroke="none">数据</text>
<path d="M240 152 L240 114" stroke="var(--muted)"/>
<path d="M240 114 L243.3 120 L236.7 120 Z" fill="var(--muted)" stroke="none"/>
<text x="248" y="140" font-size="10.5" fill="var(--muted)" stroke="none">clk/rst</text>
<path d="M84 244 L470 244" stroke="var(--teal)" stroke-dasharray="5 4"/>
<path d="M84 244 L84 236" stroke="var(--teal)" stroke-dasharray="4 4"/>
<path d="M222 244 L222 202" stroke="var(--teal)" stroke-dasharray="4 4"/>
<path d="M371 244 L371 202" stroke="var(--teal)" stroke-dasharray="4 4"/>
<path d="M84 244 L84 112" stroke="var(--teal)"/>
<circle cx="84" cy="244" r="3.4" fill="currentColor" stroke="none"/>
<circle cx="371" cy="244" r="3.4" fill="currentColor" stroke="none"/>
<circle cx="222" cy="244" r="3.4" fill="currentColor" stroke="none"/>
<text x="76" y="260" font-size="11" fill="var(--teal)" stroke="none">总线</text>
<text x="40" y="292" font-size="12" fill="var(--muted)" stroke="none">控制器给使能，数据通路干活，存储放中间结果，全部听同一个时钟</text>
</svg>
```

## 一、四块的分工

```defs
定义 | 控制器 | 状态机，决定「下一步做什么」，输出各种使能信号
定义 | 数据通路 | 加法器、选择器、寄存器组成的流水线，负责「算」
定义 | 存储 | 寄存器堆、RAM、ROM，存放中间结果和配置
定义 | 输入输出 | 按键、显示、串口，负责与外部打交道
方法 | 划分原则 | 把「何时做」放进控制器，把「做什么运算」放进数据通路，两者只通过使能信号耦合
```

```example
title: 一个按键计数器怎么分块
step: 输入输出：按键消抖后给出单脉冲 $key$
step: 控制器：两状态机，空闲与计数，收到 $key$ 进入计数一拍
step: 数据通路：一个加法器把计数值加一，一个寄存器保存结果
step: 存储与显示：寄存器值经译码送到数码管
answer: 四块各司其职；要加「长按清零」，只改控制器，数据通路不动
```

## 二、时钟：同步设计的铁律

```defs
性质 | 单时钟 | 所有触发器用同一个时钟，跨时钟域必须另做同步处理
方法 | 分频 | 用计数器分频得到慢时钟，但分频后的时钟又是一片新时钟域，不宜到处乱用
方法 | 使能代替分频 | 保持同一时钟，用一个使能信号控制「这一拍要不要更新」，比造新时钟安全
注意 | 时钟走线 | 时钟要短、要屏蔽，长走线会引入偏斜和串扰
```

```math
label: 时钟周期与路径延迟
T_{clk}\ge t_{cq}+t_{comb}+t_{su}+t_{skew}
```

```example
title: 1 kHz 的计数节拍怎么来
step: 系统时钟 50 MHz，要 1 kHz 更新
step: 分频比 $50000$，用 16 位计数器数到 49999
step: 计满时产生一拍使能 $tick$，而不是产生一个新时钟
answer: 所有逻辑仍在 50 MHz 时钟下工作，只有寄存器在 $tick$ 为 1 时更新；这样没有跨时钟域问题
```

## 三、复位与上电

```defs
方法 | 异步置位 | 复位信号直接接触发器的异步复位端，立即生效
方法 | 同步释放 | 复位撤销时先经过两级触发器打拍，让所有触发器在同一时钟沿退出复位
注意 | 复位也要有时序 | 异步复位撤销时刻若靠近时钟沿，会触发亚稳态
```

```example
title: 复位电路的两级同步
step: 复位按键按下时 $rst\_n=0$，所有触发器立刻清零
step: 松开时 $rst\_n$ 上升，先经两级 D 触发器（时钟域内）采样
step: 第二级输出作为内部复位
answer: 这样释放沿与时钟对齐，避免「有的触发器先退出、有的后退出」造成状态错乱
```

## 四、模块之间怎么传数据

| 方式 | 适用 | 关键约定 |
| --- | --- | --- |
| 直接连线 | 同一时钟域、组合逻辑 | 必须满足建立保持时间 |
| 使能脉冲 | 同域、速率不同 | 脉冲宽度至少一个时钟 |
| 握手 | 跨域、速率差异大 | 请求与应答必须成对，不能只发不等 |
| 异步 FIFO | 跨域、连续数据流 | 读写指针要格雷码编码 |

```defs
方法 | 两级同步器 | 单比特跨时钟域信号用两级触发器打拍，降低亚稳态概率
方法 | 格雷码 | 多比特计数器跨域时用格雷码，每次只有一位变化，避免采样到中间值
注意 | 不要直接跨域采多比特 | 各比特到达时间不同，会采到从未出现过的组合
```

```svg
caption: 单比特跨时钟域的两级同步器
<svg viewBox="21.5 28.6 587.8 264.2" width="587.8" height="264.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="104" font-size="12" fill="var(--muted)" stroke="none">单比特</text>
<rect x="120" y="76" width="90" height="48" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="165" y="104" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">A 域</text>
<path d="M210 100 L258 100" stroke="var(--muted)"/>
<path d="M258 100 L252 103.3 L252 96.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="260" y="76" width="80" height="48" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="300" y="104" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">FF1</text>
<rect x="380" y="76" width="80" height="48" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="420" y="104" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">FF2</text>
<path d="M340 100 L378 100" stroke="var(--muted)"/>
<path d="M378 100 L372 103.3 L372 96.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M460 100 L508 100" stroke="var(--teal)"/>
<path d="M508 100 L502 103.3 L502 96.7 Z" fill="var(--teal)" stroke="none"/>
<text x="514" y="104" font-size="11.5" fill="var(--teal)" stroke="none">B 域可安全使用</text>
<path d="M300 124 L300 146" stroke="var(--muted)"/>
<path d="M420 124 L420 146" stroke="var(--muted)"/>
<path d="M300 146 L420 146" stroke="var(--muted)"/>
<text x="360" y="164" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">clk B</text>
<path d="M236 56 L236 184" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="236" y="48" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">时钟域边界</text>
<text x="360" y="196" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">两级打拍，把亚稳态传下去的概率压到可忽略</text>
<text x="360" y="234" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">但这一招只对单比特有效</text>
<text x="360" y="258" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">多比特信号各位到达时刻不同，会采到一个从未出现过的组合</text>
<text x="360" y="280" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">所以多比特跨域要用格雷码（每次只变一位），或者走握手 / 异步 FIFO</text>
</svg>
```

两级触发器并不能「消除」亚稳态，它做的是**给亚稳态留出一拍的时间自行衰减**：第一级可能采到中间电平，但在下一个时钟沿到来前它大概率已经稳定，第二级再采就是干净的。概率压到多低，由时钟周期和器件的 MTBF 特性决定。

关键是这招**只对单比特有效**。多比特信号的各位走不同的路径、到达时刻有差异，采样瞬间可能拼出一个从未真实出现过的组合——所以多比特跨域必须用格雷码（相邻值只变一位，最坏也只差一个数），或者干脆走握手和异步 FIFO。

> [!CAUTION] 「仿真通过」不等于「时序满足」
> 功能仿真不检查延迟，跨时钟域问题在仿真里常常完全看不出来。上板前必须跑时序分析，跨域路径要单独约束。

## 五、自测清单

- [ ] 能把一个需求拆成控制器、数据通路、存储、输入输出四块
- [ ] 能解释为什么用使能信号比用分频时钟更安全
- [ ] 能说出异步复位同步释放的两步各自解决什么问题
- [ ] 能判断某两个模块之间该用直接连线还是握手

```quiz
choice | 同步数字系统中推荐用使能信号而不是分频时钟，主要原因是 | 使能信号更省电 ;; 避免产生新的时钟域 ;; 分频器占面积 ;; 使能信号频率更高 | B | 新时钟域会带来跨域同步问题。
blank | 单比特信号跨时钟域常用几级触发器打拍 | 2 ;; 两 ;; 二级 ;; 两级 | 两级可把亚稳态概率降到可接受水平。
choice | 异步复位、同步释放解决的核心问题是 | 复位太慢 ;; 复位撤销时刻不确定导致亚稳态 ;; 复位功耗 ;; 复位信号抖动 | B | 释放沿与时钟对齐后，各触发器同时退出复位。
self | 说明为什么多比特计数器跨时钟域要用格雷码 | 多比特同时变化时，采样瞬间可能取到各位的新旧混合值，出现从未有过的编码；格雷码每次只有一位变化，最多采到相邻的旧值或新值 | 一位变化是关键。
```
