---
level: 进阶
summary: 从文字描述到状态图、状态表、次态方程，再到触发器和输出，完整的时序设计流程。
tags: [状态机, 时序设计, 独热码, 序列检测]
---

# 状态机设计

> [!ABSTRACT]
> - 状态机的本质是「记住过去」，状态数等于需要记住的历史长度。
> - Moore 输出只看状态，Mealy 输出看状态加输入，后者快一拍但怕毛刺。
> - 设计的四个动作：画状态图、列状态表、选编码、写次态方程。
> - 编码方式直接决定组合逻辑的复杂度：二进制省触发器，独热码省逻辑。

```svg
caption: 检测串行序列 1101 的 Mealy 状态图
<svg viewBox="-12 0.8 560 280.2" width="560" height="280.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<circle cx="80" cy="108" r="30" stroke="var(--accent)" fill="var(--surface)"/>
<text x="80" y="113" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">S0</text>
<circle cx="208" cy="108" r="30" stroke="var(--accent)" fill="var(--surface)"/>
<text x="208" y="113" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">S1</text>
<circle cx="336" cy="108" r="30" stroke="var(--accent)" fill="var(--surface)"/>
<text x="336" y="113" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">S2</text>
<circle cx="456" cy="108" r="30" stroke="var(--accent)" fill="var(--surface)"/>
<text x="456" y="113" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">S3</text>
<path d="M112 108 L174 108" stroke="var(--muted)"/>
<path d="M174 108 L167 111.8 L167 104.2 Z" fill="var(--muted)" stroke="none"/>
<text x="143" y="100" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">1</text>
<path d="M240 108 L302 108" stroke="var(--muted)"/>
<path d="M302 108 L295 111.8 L295 104.2 Z" fill="var(--muted)" stroke="none"/>
<text x="271" y="100" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">1</text>
<path d="M368 108 L422 108" stroke="var(--muted)"/>
<path d="M422 108 L415 111.8 L415 104.2 Z" fill="var(--muted)" stroke="none"/>
<text x="395" y="100" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<path d="M318 80 A 16 16 0 1 1 350 80" stroke="var(--muted)" fill="none"/>
<path d="M350 80 L351 86.8 L344.8 84.5 Z" fill="var(--muted)" stroke="none"/>
<text x="356" y="74" font-size="11.5" fill="var(--muted)" stroke="none">1</text>
<path d="M456 78 L456 32 L208 32 L208 74" stroke="var(--teal)"/>
<path d="M208 74 L204.2 67 L211.8 67 Z" fill="var(--teal)" stroke="none"/>
<text x="330" y="24" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">1 / y = 1</text>
<path d="M208 138 L208 178 L80 178 L80 142" stroke="var(--teal)"/>
<path d="M80 142 L83.8 149 L76.2 149 Z" fill="var(--teal)" stroke="none"/>
<text x="144" y="194" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">0</text>
<path d="M456 138 L456 216 L80 216 L80 142" stroke="var(--muted)"/>
<path d="M80 142 L83.8 149 L76.2 149 Z" fill="var(--muted)" stroke="none"/>
<text x="268" y="232" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<text x="80" y="268" font-size="12" fill="var(--muted)" stroke="none">四个状态记住已收到 110 的哪一段；命中后回 S1 以支持重叠检测</text>
</svg>
```

## 一、先想清楚要记住什么

状态机不是「把电路画复杂」，而是回答一个问题：看到目前为止的输入，我需要记住多少信息才能决定下一步？

```defs
定义 | 状态 | 对历史的压缩表示，同一状态下的所有历史对未来的影响完全相同
定义 | Moore 型 | 输出只由现态决定，输出比输入晚一拍，天然无毛刺
定义 | Mealy 型 | 输出由现态和输入共同决定，响应快一拍，但输入毛刺会直接传出去
方法 | 定状态数 | 找到「最长需要记住的前缀」，前缀有几种就是几个状态
```

```example
title: 为什么要四个状态
step: 要检测 1101，得记住已经连续收到了什么
step: 什么都没收到（S0）、收到 1（S1）、收到 11（S2）、收到 110（S3）
step: S3 上再来一个 1 就命中，输出一个脉冲
answer: 四个状态足够；如果允许重叠检测，命中后回到 S1 而不是 S0，因为末尾那个 1 可能是下一次的开头
```

Moore 和 Mealy 的差别，放到同一条时间轴上看就是一拍：

```svg
caption: 同一个输入，两种输出时序
<svg viewBox="24.9 35.1 579 347.7" width="579" height="347.7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="80" font-size="12" fill="var(--muted)" stroke="none">CLK</text>
<text x="40" y="150" font-size="12" fill="var(--muted)" stroke="none">输入 x</text>
<text x="40" y="220" font-size="12" fill="var(--muted)" stroke="none">Mealy 输出</text>
<text x="40" y="290" font-size="12" fill="var(--muted)" stroke="none">Moore 输出</text>
<path d="M140 56 L180 56 L180 90 L220 90 L220 56 L260 56 L260 90 L300 90 L300 56 L340 56 L340 90 L380 90 L380 56 L420 56 L420 90 L460 90 L460 56 L500 56" stroke="var(--muted)" stroke-width="2"/>
<path d="M140 160 L220 160 L220 126 L300 126 L300 160 L500 160" stroke="currentColor" stroke-width="2"/>
<path d="M140 230 L206 230 L206 196 L212 196 L212 230 L220 230 L220 196 L300 196 L300 230 L500 230" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M140 300 L300 300 L300 266 L380 266 L380 300 L500 300" stroke="var(--accent)" stroke-width="2.2"/>
<text x="209" y="188" font-size="10.5" fill="var(--teal)" stroke="none" text-anchor="middle">毛刺</text>
<path d="M300 46 L300 312" stroke="var(--muted)" stroke-dasharray="3 4"/>
<text x="506" y="214" font-size="11" fill="var(--teal)" stroke="none">快一拍，但怕毛刺</text>
<text x="506" y="284" font-size="11" fill="var(--accent)" stroke="none">晚一拍，天然干净</text>
<text x="300" y="348" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">同一个输入，Mealy 当拍就给结果，Moore 要等到下一个时钟沿</text>
<text x="300" y="370" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">Mealy 的输出是组合逻辑，输入上的毛刺会直接传出去；再打一拍就变成 Moore</text>
</svg>
```

**Mealy 的输出是组合逻辑**，输入一到、状态对得上，输出当拍就跳；**Moore 的输出只看现态**，要等时钟沿把状态更新了才体现出来。

快一拍不总是好事。Mealy 的输出直接挂在输入上，输入端的毛刺会原样传到输出；Moore 的输出来自寄存器，天然是干净的。工程上常用的折中是**把 Mealy 输出再打一拍**，等价于变成 Moore——拿一拍延迟换一个干净的输出。

## 二、状态表与编码

把状态图的每条箭头抄成表格，这一步不能跳。表格画全了，方程就是机械翻译。

| 现态 | 输入 0 | 输入 1 | 输出（Mealy） |
| --- | --- | --- | --- |
| S0 | S0 | S1 | 0 |
| S1 | S0 | S2 | 0 |
| S2 | S3 | S2 | 0 |
| S3 | S0 | S1 | 1 |

```defs
方法 | 二进制编码 | 四状态用两位，$S0=00$、$S1=01$、$S2=10$、$S3=11$，触发器最省
方法 | 独热码 | 每个状态一位，四状态用四个触发器，次态方程几乎是「或」的组合
注意 | 无效状态 | 二进制编码有 $2^n-N$ 个空编码，必须检查它们能否回到有效循环
```

```math
label: 触发器数量的下限
2^{n-1}<N\le2^n\ \Longrightarrow\ n\ \text{个触发器}
```

## 三、写次态方程

用 D 触发器时最省事：$D_i=Q_i^{*}$，次态是什么，激励端就接什么。

```defs
方法 | 逐位求 | 对每个状态位，在状态表里圈出次态为 1 的格子，写出与或式
方法 | 独热码捷径 | $D_i$ 等于所有「指向该状态的转移」之或，不需要化简
注意 | 默认分支 | 无效状态必须显式指向复位状态，否则上电可能锁死
```

```example
title: 独热码下的一行方程
step: 四状态独热码：$Q_0Q_1Q_2Q_3$ 分别代表 S0～S3
step: 进入 S3 的唯一路径是「S2 且输入为 0」
step: 所以 $D_3=Q_2\bar x$
answer: 每条方程只有一个与项，四个触发器换来几乎没有组合逻辑；FPGA 里触发器富裕，这就是首选写法
```

> [!TIP] 状态图与代码的对应关系
> 状态图的每条箭头 = 代码里 case 的一个分支 = 方程里的一个与项。三者数量必须一致，少一个就是漏了转移。

## 四、输出与自启动

```defs
方法 | 输出寄存 | 把 Mealy 输出再打一拍变 Moore，消掉组合毛刺，代价是延迟一拍
方法 | 自启动检查 | 把每个无效状态代入次态方程，看结果是否落在有效状态集合内
注意 | 输出与状态同位 | 独热码可以拿状态位直接当输出，省一级译码，但输出会带状态跳变的过渡
```

```math
label: 输出方程（示例）
y=Q_3x\quad(\text{Moore 写法：}y=Q_4)
```

```example
title: 检查无效状态
step: 二进制编码下 $N=4$，$2^2=4$，没有无效状态，天然自启动
step: 若设计成 5 状态用 3 位，则有 3 个空编码
step: 把空编码代入方程，若得到自身则形成死循环
answer: 出现死循环时，在次态逻辑里加一项「非有效状态则回 S0」，或直接用独热码避免空编码
```

## 五、自测清单

- [ ] 能由文字描述确定状态数，并说出每个状态代表记住什么
- [ ] 能把状态图完整抄成状态表，一条箭头不漏
- [ ] 能用独热码写出 $D_i=Q_j\bar x$ 形式的次态方程
- [ ] 能检查无效状态是否自启动

```quiz
choice | Mealy 型状态机相对 Moore 型的特点是 | 输出只与现态有关 ;; 输出与现态和输入都有关 ;; 不需要触发器 ;; 一定自启动 | B | 输出组合依赖输入，响应快一拍但可能带毛刺。
blank | 5 个状态用二进制编码至少需要几个触发器 | 3 ;; 三个 ;; 3个 | $2^2<5\le2^3$。
choice | 独热码的主要优点是 | 触发器最少 ;; 次态方程最简单 ;; 一定没有无效状态 ;; 功耗最低 | B | 每个状态的进入条件就是一个与项。
self | 说明序列检测为什么命中后常回到 S1 而不是 S0 | 允许重叠检测时，末尾的 1 可能同时是下一个序列的开头，回到 S0 会漏检 1101101 这类输入 | 重叠检测是关键词。
```
