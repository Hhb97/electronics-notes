---
level: 衔接
summary: 万用表与示波器怎么用才测得准：测工作点、看波形、接地、探头补偿与常见测量误差。
tags: [实验, 测量, 示波器, 万用表]
---

# 实验与测量

> [!ABSTRACT]
> - 万用表适合量直流工作点，示波器适合看波形与瞬态，两者不能互相替代。
> - 测 Q 点不要直接量集电极电压推电流，先量发射极电压更准。
> - 探头有负载效应：1× 探头电容大、10× 探头带宽高，选错就把波形看小了。
> - 探头的地夹只能接电路地，接错位置等于用示波器把电源短路。

```svg
caption: 用示波器观测放大电路时的正确接线与地回路
<svg viewBox="-17.4 45.9 560 221.1" width="560" height="221.1" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="50" y="92" width="110" height="66" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="105" y="129.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">被测电路</text>
<circle cx="160" cy="112" r="3.4" fill="currentColor" stroke="none"/>
<path d="M160 112 L300 112" stroke="currentColor"/>
<text x="196" y="104" font-size="11" fill="var(--accent)" stroke="none">探头 10×</text>
<rect x="300" y="62" width="176" height="132" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M318 128 L320.3 125.3 L322.6 122.6 L324.9 120 L327.2 117.4 L329.5 115 L331.8 112.7 L334.1 110.6 L336.4 108.7 L338.7 107 L341 105.5 L343.3 104.2 L345.6 103.3 L347.9 102.6 L350.2 102.1 L352.5 102 L354.8 102.1 L357.1 102.6 L359.4 103.3 L361.7 104.2 L364 105.5 L366.3 107 L368.6 108.7 L370.9 110.6 L373.2 112.7 L375.5 115 L377.8 117.4 L380.1 120 L382.4 122.6 L384.7 125.3 L387 128 L389.3 130.7 L391.6 133.4 L393.9 136 L396.2 138.6 L398.5 141 L400.8 143.3 L403.1 145.4 L405.4 147.3 L407.7 149 L410 150.5 L412.3 151.8 L414.6 152.7 L416.9 153.4 L419.2 153.9 L421.5 154 L423.8 153.9 L426.1 153.4 L428.4 152.7 L430.7 151.8 L433 150.5 L435.3 149 L437.6 147.3 L439.9 145.4 L442.2 143.3 L444.5 141 L446.8 138.6 L449.1 136 L451.4 133.4 L453.7 130.7 L456 128" stroke="var(--accent)" stroke-width="2"/>
<text x="312" y="84" font-size="11" fill="var(--accent)" stroke="none">CH1</text>
<text x="392" y="186" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">示波器</text>
<circle cx="160" cy="140" r="3.4" fill="currentColor" stroke="none"/>
<path d="M160 140 L160 214" stroke="var(--teal)" stroke-dasharray="4 4"/>
<path d="M160 214 L300 214" stroke="var(--teal)" stroke-dasharray="4 4"/>
<text x="196" y="206" font-size="11" fill="var(--teal)" stroke="none">地夹</text>
<path d="M300 214 L300 223" stroke="var(--muted)"/>
<path d="M287 223 L313 223" stroke="var(--muted)"/>
<path d="M292 229 L308 229" stroke="var(--muted)"/>
<path d="M297 235 L303 235" stroke="var(--muted)"/>
<text x="50" y="254" font-size="12" fill="var(--muted)" stroke="none">地夹只能接电路的地；测高侧信号要用差分探头</text>
</svg>
```

## 一、用万用表量工作点

```defs
方法 | 先量电源 | 上电第一件事是量 $V_{CC}$ 是否到位，一半的「电路不工作」都是电源问题
方法 | 推电流 | 量发射极电阻上的电压 $V_E$，再用 $I_E=V_E/R_e$ 反推，比直接串联测电流安全
方法 | 判极性 | 二极管档可以直接判断 PN 结方向与好坏，正偏约 0.6～0.7 V，反偏显示溢出
注意 | 电压档内阻 | 普通表 10 MΩ，测高阻节点时会把电位拉偏，读数偏低
```

```math
label: 由电压反推电流
I_E=\frac{V_E}{R_e}\approx I_C,\qquad V_{CE}=V_C-V_E
```

```example
title: 判断这只管子工作在哪个区
step: 测得 $V_E=2.0\ \text{V}$，$R_e=1\ \text{k}\Omega$，所以 $I_E\approx2\ \text{mA}$
step: 测得 $V_C=7.5\ \text{V}$，$V_{CE}=7.5-2.0=5.5\ \text{V}$
step: 电源 12 V、$R_C=2.2\ \text{k}\Omega$，压降 $2\ \text{mA}\times2.2\ \text{k}=4.4\ \text{V}$，与实测吻合
answer: $V_{CE}=5.5\ \text{V}$ 远离饱和与截止，工作在放大区；若 $V_C$ 只有 2 V 左右就是饱和了
```

## 二、用示波器看波形

```defs
方法 | 耦合方式 | 看交流成分用 AC 耦合，看直流电平与工作点用 DC 耦合
方法 | 触发 | 用被测信号本身做边沿触发，波形才稳定；测低频慢变化用滚动模式
方法 | 探头衰减 | 10× 探头输入电容约 10～15 pF、带宽高；1× 探头电容上百 pF，高频信号会被削
注意 | 探头补偿 | 接到示波器校准方波上，调补偿电容直到方波平顶不翘不塌
```

```example
title: 为什么波形幅度比预计小
step: 被测信号 20 MHz、2 V 峰峰值，用 1× 探头测量
step: 1× 探头带宽通常只有 6～10 MHz，输入电容约 100 pF
step: 20 MHz 已超出带宽，幅度被衰减、边沿变圆
answer: 换 10× 探头并做补偿校准；同时确认示波器带宽至少是被测信号最高频率的 3～5 倍
```

## 三、接地：最容易出事的一步

```defs
注意 | 地夹位置 | 示波器探头的地夹与机壳、保护地相连，只能接电路的地，不能接在电位不为零的节点上
注意 | 单点接地 | 模拟地与数字地分开走，最后只在一点相连，避免数字回流污染模拟参考
方法 | 差分测量 | 测浮地或高压侧信号要用差分探头，或两只探头做 A−B 运算
注意 | 地线长度 | 地夹引线越长，引入的电感越大，高频测量会出现振铃假象
```

> [!CAUTION] 「用示波器测电源纹波，一接就跳闸」
> 把地夹夹在开关管的源极或高侧节点上，等于通过示波器把该点对地短路。测高侧信号必须用差分探头，或者先确认该点确实是地。

## 四、测量误差从哪来

```svg
caption: 探头本身就是电路的一部分
<svg viewBox="21 64.5 649 290.4" width="649" height="290.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="114" font-size="11.5" fill="var(--muted)" stroke="none">被测节点</text>
<path d="M116 110 L145 110" stroke="currentColor"/>
<rect x="145" y="101" width="50" height="18" stroke="currentColor" fill="var(--surface)"/>
<text x="170" y="92" font-size="11" fill="currentColor" stroke="none" text-anchor="middle">Rs</text>
<path d="M195 110 L300 110" stroke="currentColor"/>
<circle cx="260" cy="110" r="3.4" fill="currentColor" stroke="none"/>
<path d="M260 110 L260 128" stroke="var(--teal)"/>
<path d="M248 131.5 L272 131.5" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M248 140.5 L272 140.5" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M260 145 L260 162" stroke="var(--teal)"/>
<path d="M260 162 L260 171" stroke="var(--muted)"/>
<path d="M247 171 L273 171" stroke="var(--muted)"/>
<path d="M252 177 L268 177" stroke="var(--muted)"/>
<path d="M257 183 L263 183" stroke="var(--muted)"/>
<text x="276" y="142" font-size="11" fill="var(--teal)" stroke="none">探头 Cp</text>
<text x="306" y="114" font-size="11.5" fill="var(--muted)" stroke="none">示波器</text>
<rect x="60" y="200" width="280" height="92" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="200" y="228" font-size="13" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">×1 探头</text>
<text x="200" y="254" font-size="11.5" fill="currentColor" stroke="none" text-anchor="middle">1 MΩ // 约 100 pF</text>
<text x="200" y="278" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">不衰减，但带宽低、负载重</text>
<rect x="380" y="200" width="280" height="92" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="520" y="228" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">×10 探头</text>
<text x="520" y="254" font-size="11.5" fill="currentColor" stroke="none" text-anchor="middle">10 MΩ // 约 15 pF</text>
<text x="520" y="278" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">衰减 10 倍，带宽高、负载轻</text>
<text x="360" y="320" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">高阻节点、高频信号一律用 ×10——×1 的那 100 pF 足以把波形本身改掉</text>
<text x="360" y="342" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">上手前先补偿探头：方波出现过冲或塌陷，就是补偿电容没调好</text>
</svg>
```

最容易被忽略的误差来源是**探头自己**。探头的输入电容和被测节点并联，和源阻抗一起构成一个低通：源阻抗 10 kΩ 配上 ×1 探头的 100 pF，截止频率只有约 160 kHz，再快的信号到了屏幕上都已经被磨圆了。

×10 探头把输入电容降到十几 pF，代价是幅度衰减十倍（示波器会自动折算）。所以**高阻节点和高频信号一律用 ×10**。另外每次换探头都要先做补偿：对着校准方波调到波形平直，过冲或塌陷都说明补偿电容没调好，这时候量什么都不准。

| 误差来源 | 表现 | 对策 |
| --- | --- | --- |
| 表的内阻 | 高阻节点读数偏低 | 换高输入阻抗表，或改用示波器 |
| 探头电容 | 高频幅度变小、边沿变缓 | 用 10× 探头，缩短地线 |
| 带宽不足 | 快速边沿被抹圆 | 带宽取信号最高频率的 3～5 倍 |
| 共地干扰 | 波形上叠加开关噪声 | 单点接地、缩短回流路径 |
| 采样率不足 | 波形出现不存在的低频包络 | 提高采样率或加抗混叠滤波 |

## 五、自测清单

- [ ] 能用发射极电压反推 $I_E$ 并判断管子工作区
- [ ] 能说出 1× 与 10× 探头的差别，以及什么时候该用哪个
- [ ] 能解释探头地夹为什么不能接在任意节点
- [ ] 能列举至少三种测量误差来源与对应处理

```quiz
choice | 判断三极管工作区最方便的做法是 | 直接量基极电流 ;; 量 $V_E$ 与 $V_C$ 算出 $I_C$ 与 $V_{CE}$ ;; 量电源电流 ;; 用示波器看波形 | B | 电压法最安全，且能同时得到两个判据。
blank | 观测 20 MHz 信号应优先选用的探头衰减档是 | 10× ;; 10x ;; 10 倍 | 1× 探头带宽与输入电容都不够。
choice | 示波器探头地夹的正确接法是 | 接任意节点 ;; 接电路的地 ;; 接电源正极 ;; 悬空 | B | 地夹与保护地相连，接错会短路。
self | 说明为什么测高阻节点电压时读数会偏低 | 万用表电压档内阻有限（约 10 MΩ），与被测节点形成分压，节点等效电阻越大偏差越明显 | 分压是关键。
```
