---
level: 衔接
summary: 电路不工作时按四级顺序排查：电源、静态工作点、信号通路、负载，每一步都有明确的判据。
tags: [调试, 排错, 故障诊断]
---

# 调试与排错

> [!ABSTRACT]
> - 排错最忌「凭感觉换元件」，正确做法是按信号流与供电顺序分四级检查。
> - 每一级都要有一个明确的判据，判据不过就停在这一级，不要跳步。
> - 示波器看波形、万用表看电平、信号源注入激励，三件工具配合使用。
> - 排查记录比结论更值钱，同一个坑踩第二次才是真正的浪费。

```svg
caption: 四级排查流程：任一级不通过就停在该级定位
<svg viewBox="-11.7 24.6 560 294.4" width="560" height="294.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="150" y="50" width="150" height="46" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="225" y="77.5" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">一级 电源</text>
<text x="140" y="78" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">V_CC 到位？</text>
<path d="M302 73 L360 73" stroke="var(--muted)" stroke-dasharray="4 3"/>
<path d="M360 73 L355 75.8 L355 70.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="150" y="112" width="150" height="46" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="225" y="139.5" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">二级 静态</text>
<text x="140" y="140" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">Q 点在放大区？</text>
<path d="M225 96 L225 110" stroke="currentColor"/>
<path d="M225 110 L221.7 104 L228.3 104 Z" fill="currentColor" stroke="none"/>
<path d="M302 135 L360 135" stroke="var(--muted)" stroke-dasharray="4 3"/>
<path d="M360 135 L355 137.8 L355 132.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="150" y="174" width="150" height="46" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="225" y="201.5" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">三级 动态</text>
<text x="140" y="202" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">逐级波形对吗？</text>
<path d="M225 158 L225 172" stroke="currentColor"/>
<path d="M225 172 L221.7 166 L228.3 166 Z" fill="currentColor" stroke="none"/>
<path d="M302 197 L360 197" stroke="var(--muted)" stroke-dasharray="4 3"/>
<path d="M360 197 L355 199.8 L355 194.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="150" y="236" width="150" height="46" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="225" y="263.5" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">四级 负载</text>
<text x="140" y="264" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">接载后还正常？</text>
<path d="M225 220 L225 234" stroke="currentColor"/>
<path d="M225 234 L221.7 228 L228.3 228 Z" fill="currentColor" stroke="none"/>
<path d="M302 259 L360 259" stroke="var(--muted)" stroke-dasharray="4 3"/>
<path d="M360 259 L355 261.8 L355 256.2 Z" fill="var(--muted)" stroke="none"/>
<path d="M368 50 L368 268" stroke="var(--muted)" stroke-dasharray="4 3"/>
<text x="376" y="44" font-size="11" fill="var(--muted)" stroke="none">不通过就停在此级定位</text>
<text x="60" y="306" font-size="12" fill="var(--muted)" stroke="none">顺序不能颠倒：电源不对，后面所有测量都没有意义</text>
</svg>
```

## 一、四级排查法

```defs
方法 | 第一级 电源 | 量 $V_{CC}$ 与地是否到位、极性是否正确、电流是否异常大
方法 | 第二级 静态 | 断开输入，量各管 $V_E$、$V_C$、$V_B$，判断是否在放大区
方法 | 第三级 动态 | 注入 1 kHz 正弦，逐级量波形，找出增益突变或波形失真的那一点
方法 | 第四级 负载 | 接上负载再看一遍，判断是驱动能力不足还是负载短路
注意 | 顺序不能颠倒 | 电源不对时后面所有测量都没有意义，静态不对时动态波形必然不可信
```

```math
label: 三个速判断据
V_{BE}\approx0.7\ \text{V},\qquad 0.3<V_{CE}<V_{CC},\qquad I_{CC}\approx\sum I_C
```

```example
title: 放大器完全没有输出
step: 一级：量 $V_{CC}=12\ \text{V}$ 正常，总电流 3 mA，不算异常
step: 二级：$V_B=0\ \text{V}$，$V_E=0\ \text{V}$，$V_C=12\ \text{V}$，说明管子截止
step: 查偏置：分压电阻上端虚焊，$V_B$ 没有建立
answer: 补焊后 $V_B=4.3\ \text{V}$、$V_C=7.5\ \text{V}$，输出恢复；若当时直接换管子，问题依然存在
```

## 二、常见故障对照表

| 现象 | 最可能的原因 | 一步验证 |
| --- | --- | --- |
| 输出恒为电源电压 | 管子截止、基极没偏置 | 量 $V_B$ |
| 输出恒为接近地 | 管子饱和、偏置过强 | 量 $V_C$ 与 $V_E$ |
| 输出有但很小 | 旁路电容失效、$R_e$ 未被旁路 | 量交流增益并与计算值比 |
| 输出削顶 | Q 点偏、输入过大 | 减小输入看是否恢复正弦 |
| 高频自激 | 容性负载、反馈过深 | 手靠近或加小电容看是否变化 |
| 有 50 Hz 干扰 | 地回路、屏蔽不良 | 断开输入看干扰是否消失 |
| 一上电就发热 | 短路、极性接反 | 串限流电阻量电流 |

```defs
方法 | 分段隔离 | 从中间断开，判断故障在前级还是后级，一次砍掉一半可能性
方法 | 替换法 | 怀疑某元件时先用同规格件替换，注意不要同时换两个，否则无法判断是谁的问题
方法 | 信号注入 | 用信号源从后级往前推，那一级开始有输出，故障就在它前面
注意 | 限流保护 | 首次上电一定串限流电阻或用电台电源限流，避免故障扩大
```

```svg
caption: 二分法：八级电路量三次
<svg viewBox="33 43.5 742.1 279.3" width="742.1" height="279.3" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="60" y="80" width="70" height="44" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="95" y="108" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">1</text>
<path d="M130 102 L150 102" stroke="var(--muted)"/>
<path d="M150 102 L145 104.8 L145 99.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="150" y="80" width="70" height="44" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="185" y="108" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">2</text>
<path d="M220 102 L240 102" stroke="var(--muted)"/>
<path d="M240 102 L235 104.8 L235 99.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="240" y="80" width="70" height="44" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="275" y="108" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">3</text>
<path d="M310 102 L330 102" stroke="var(--muted)"/>
<path d="M330 102 L325 104.8 L325 99.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="330" y="80" width="70" height="44" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="365" y="108" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">4</text>
<path d="M400 102 L420 102" stroke="var(--muted)"/>
<path d="M420 102 L415 104.8 L415 99.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="420" y="80" width="70" height="44" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="455" y="108" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">5</text>
<path d="M490 102 L510 102" stroke="var(--muted)"/>
<path d="M510 102 L505 104.8 L505 99.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="510" y="80" width="70" height="44" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="545" y="108" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">6</text>
<path d="M580 102 L600 102" stroke="var(--muted)"/>
<path d="M600 102 L595 104.8 L595 99.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="600" y="80" width="70" height="44" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="635" y="108" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">7</text>
<path d="M670 102 L690 102" stroke="var(--muted)"/>
<path d="M690 102 L685 104.8 L685 99.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="690" y="80" width="70" height="44" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="725" y="108" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">8</text>
<text x="70" y="68" font-size="11" fill="var(--accent)" stroke="none">输入正常</text>
<text x="600" y="68" font-size="11" fill="var(--muted)" stroke="none">输出不对</text>
<path d="M420 128 L420 152" stroke="var(--accent)" stroke-dasharray="3 3"/>
<path d="M420 152 L416.7 146 L423.3 146 Z" fill="var(--accent)" stroke="none"/>
<text x="420" y="170" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">① 先量中点</text>
<path d="M240 128 L240 192" stroke="var(--teal)" stroke-dasharray="3 3"/>
<path d="M240 192 L236.7 186 L243.3 186 Z" fill="var(--teal)" stroke="none"/>
<text x="240" y="210" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">② 再量前半的中点</text>
<path d="M185 128 L185 232" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M185 232 L181.7 226 L188.3 226 Z" fill="var(--muted)" stroke="none"/>
<text x="185" y="250" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">③ 锁定到这一级</text>
<text x="400" y="288" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">八级电路，二分三次就能定位，比从头到尾一级级量快得多</text>
<text x="400" y="310" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">前提是每级之间都有可测的中间点——所以设计时就该留出测试点</text>
</svg>
```

四级排查法是按**层次**分的，二分法则是在同一层里按**位置**分：信号链有八级时，从中点量起，正常就往后半段找、不正常就往前半段找，三次就能锁定到具体一级，而一级级往下量平均要四次、最坏八次。

这招能用的前提是每级之间都有可测的中间点，所以设计阶段就该把测试点留出来——否则再好的方法也落不了地。

## 三、工具怎么配合

```defs
方法 | 万用表 | 量直流电平、通断、二极管方向，适合静态判断
方法 | 示波器 | 看波形形状、幅度、相位，适合动态判断与找失真
方法 | 信号源 | 提供已知激励，让「有没有放大」变成可比较的量
注意 | 探头地 | 与上一页同理，地夹只能接电路地，否则测量本身会制造故障
```

```example
title: 用信号注入定位失真级
step: 三级放大链，输出波形下半周削平
step: 从末级往前注入 1 kHz、10 mV，观察每级输出
step: 第二级输出时失真已经出现，第一级输出正常
answer: 故障在第二级，量其 $V_C$ 偏低，说明该级 Q 点偏下、进入饱和；调偏置即恢复
```

## 四、把过程记下来

```defs
方法 | 记三件事 | 现象（可复现的描述）、判据（量到的数值）、结论（哪一步排除了什么）
注意 | 记录要能被别人复现 | 「不工作」不是现象，「输出 0 V、电流 3 mA」才是
方法 | 归档 | 把每块板子的实测工作点抄进笔记，下次对比就能一眼看出异常
```

> [!TIP] 排错速度来自判据而不是经验
> 有经验的人快，不是因为他猜得准，而是因为他每一步都有明确的通过/不通过标准，能立刻砍掉一半可能性。

## 五、自测清单

- [ ] 能默写四级排查的顺序，并说出每级的判据
- [ ] 能由 $V_B$、$V_E$、$V_C$ 三个电压判断管子处于哪个区
- [ ] 能用信号注入法把故障定位到具体一级
- [ ] 能写出一次排错记录的三要素

```quiz
choice | 电路不工作时最先应该检查的是 | 三极管是否损坏 ;; 电源电压与电流 ;; 输入信号幅度 ;; 负载电阻 | B | 电源不对，后续测量全部无意义。
blank | 硅管正常放大时 $V_{BE}$ 约为 | 0.7V ;; 0.7 V ;; 0.6~0.7V | 正偏导通压降约 0.6～0.7 V。
choice | 用信号注入法定位故障，正确的推进方向是 | 从输入往输出 ;; 从输出往输入 ;; 随机选一级 ;; 只看末级 | B | 从后往前推，第一个没有输出的级就是故障点所在。
self | 说明为什么首次上电要串限流电阻 | 电路可能存在短路或极性接反，串限流可把电流限制在安全范围，避免烧毁器件并留出测量时间 | 保护与留时间。
```
