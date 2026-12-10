---
level: 进阶
summary: CMOS 互补结构与 TTL 推拉输出怎么工作，电平匹配、噪声容限、扇出与动态功耗怎么算。
tags: [CMOS, TTL, 电平匹配, 功耗]
---

# 门电路内部：TTL 与 CMOS

> [!ABSTRACT]
> - CMOS 用一对互补 MOS，静态几乎不耗电，功耗全在翻转上。
> - TTL 用多发射极输入和推拉输出，输入悬空等于高电平，这点与 CMOS 相反。
> - 器件之间能不能直接相连，看 $V_{OH}$ 与 $V_{IH}$、$V_{OL}$ 与 $V_{IL}$ 是否错开。
> - 扇出受两件事限制：输出电流能力和输入电容带来的延迟。

```svg
caption: CMOS 反相器（上）与 TTL 推拉输出级（下）
<svg viewBox="38.1 -16.3 560 291.2" width="560" height="291.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M240 42 L320 42" stroke="currentColor"/>
<text x="326" y="47" font-size="12" fill="var(--muted)" stroke="none">V_DD</text>
<path d="M178 90 L188 90" stroke="var(--teal)"/>
<path d="M188 64 L188 116" stroke="var(--teal)" stroke-width="2.6"/>
<path d="M200 64 L200 79" stroke="var(--teal)" stroke-width="3"/>
<path d="M200 85 L200 95" stroke="var(--teal)" stroke-width="3"/>
<path d="M200 101 L200 116" stroke="var(--teal)" stroke-width="3"/>
<path d="M200 72 L226 72" stroke="var(--teal)"/>
<path d="M226 72 L226 52" stroke="var(--teal)"/>
<path d="M200 108 L226 108" stroke="var(--teal)"/>
<path d="M226 108 L226 128" stroke="var(--teal)"/>
<path d="M200 90 L226 90" stroke="var(--teal)"/>
<path d="M226 90 L219 93.8 L219 86.2 Z" fill="var(--teal)" stroke="none"/>
<path d="M226 90 L226 108" stroke="var(--teal)"/>
<path d="M178 172 L188 172" stroke="var(--teal)"/>
<path d="M188 146 L188 198" stroke="var(--teal)" stroke-width="2.6"/>
<path d="M200 146 L200 161" stroke="var(--teal)" stroke-width="3"/>
<path d="M200 167 L200 177" stroke="var(--teal)" stroke-width="3"/>
<path d="M200 183 L200 198" stroke="var(--teal)" stroke-width="3"/>
<path d="M200 154 L226 154" stroke="var(--teal)"/>
<path d="M226 154 L226 134" stroke="var(--teal)"/>
<path d="M200 190 L226 190" stroke="var(--teal)"/>
<path d="M226 190 L226 210" stroke="var(--teal)"/>
<path d="M200 172 L226 172" stroke="var(--teal)"/>
<path d="M200 172 L207 168.2 L207 175.8 Z" fill="var(--teal)" stroke="none"/>
<path d="M226 172 L226 190" stroke="var(--teal)"/>
<text x="234" y="62" font-size="11.5" fill="var(--accent)" stroke="none">PMOS</text>
<text x="234" y="210" font-size="11.5" fill="var(--teal)" stroke="none">NMOS</text>
<path d="M226 52 L226 42 L240 42" stroke="currentColor"/>
<path d="M226 128 L226 210" stroke="currentColor"/>
<circle cx="226" cy="142" r="3.4" fill="currentColor" stroke="none"/>
<path d="M226 142 L296 142" stroke="currentColor"/>
<text x="302" y="147" font-size="11.5" fill="var(--muted)" stroke="none">V_out</text>
<path d="M226 210 L226 219" stroke="var(--muted)"/>
<path d="M213 219 L239 219" stroke="var(--muted)"/>
<path d="M218 225 L234 225" stroke="var(--muted)"/>
<path d="M223 231 L229 231" stroke="var(--muted)"/>
<path d="M178 90 L178 172" stroke="currentColor"/>
<circle cx="178" cy="142" r="3.4" fill="currentColor" stroke="none"/>
<path d="M104 142 L174 142" stroke="currentColor"/>
<path d="M174 142 L168 145.3 L168 138.7 Z" fill="currentColor" stroke="none"/>
<text x="108" y="130" font-size="11.5" fill="var(--muted)" stroke="none">V_in</text>
<path d="M452 46 L520 46" stroke="currentColor"/>
<text x="526" y="51" font-size="11.5" fill="var(--muted)" stroke="none">V_CC</text>
<path d="M486 46 L486 54" stroke="currentColor"/>
<rect x="448" y="54" width="76" height="40" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="486" y="78.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">上管</text>
<rect x="448" y="154" width="76" height="40" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="486" y="178.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">下管</text>
<path d="M486 94 L486 154" stroke="currentColor"/>
<circle cx="486" cy="128" r="3.4" fill="currentColor" stroke="none"/>
<path d="M486 128 L546 128" stroke="var(--muted)"/>
<path d="M546 128 L540 131.3 L540 124.7 Z" fill="var(--muted)" stroke="none"/>
<text x="552" y="133" font-size="11.5" fill="var(--muted)" stroke="none">输出</text>
<path d="M486 194 L486 203" stroke="var(--muted)"/>
<path d="M473 203 L499 203" stroke="var(--muted)"/>
<path d="M478 209 L494 209" stroke="var(--muted)"/>
<path d="M483 215 L489 215" stroke="var(--muted)"/>
<rect x="348" y="108" width="72" height="40" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="384" y="132.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">倒相</text>
<path d="M420 128 L482 128" stroke="currentColor"/>
<path d="M482 128 L476 131.3 L476 124.7 Z" fill="currentColor" stroke="none"/>
<text x="348" y="92" font-size="11.5" fill="var(--muted)" stroke="none">TTL 推拉输出</text>
<text x="56" y="262" font-size="12" fill="var(--muted)" stroke="none">CMOS 靠互补对省电，TTL 靠推拉输出带载；两者输入悬空行为相反</text>
</svg>
```

## 一、CMOS 反相器：一对管子轮流导通

上管 PMOS、下管 NMOS，栅极连在一起做输入。输入为低时上管通、下管断，输出被拉到电源；输入为高时反过来。任何静态输入下总有一只管子是断的，所以静态电流只有漏电。

```defs
性质 | 静态功耗 | 只有 nA 级漏电，这是 CMOS 相对 TTL 最大的优势
性质 | 传输特性 | 输入在 $V_{DD}/2$ 附近时两管同时微导通，电流出现尖峰，转换沿越慢耗电越多
注意 | 输入不能悬空 | CMOS 栅极阻抗极高，悬空时电位不定，两管可能同时半导通而发热
```

```math
label: 动态功耗
P_{\text{dyn}}=C_LV_{DD}^2f\cdot\alpha,\qquad \alpha=\text{翻转概率}
```

```example
title: 一个 50 MHz 的 CMOS 输出要多少功耗
step: 负载电容 $C_L=20\ \text{pF}$，$V_{DD}=3.3\ \text{V}$，$f=50\ \text{MHz}$，翻转概率 0.2
step: $P=20\ \text{p}\times3.3^2\times50\ \text{M}\times0.2$
step: $=20\times10^{-12}\times10.89\times5\times10^{7}\times0.2$
answer: $\approx2.2\ \text{mW}$；功耗与 $V_{DD}$ 的平方成正比，所以降压比降频更省电
```

## 二、TTL：多发射极输入与推拉输出

TTL 的输入级是一只多发射极三极管，输出级是上下两只管子组成的推挽结构。它的历史包袱带来了几条与 CMOS 完全不同的规则。

```defs
性质 | 输入端悬空 | 逻辑上等于高电平，因为内部上拉；CMOS 悬空是危险而不是高电平
性质 | 输出结构 | 推拉输出不能两个输出直接并接，否则一高一低就短路
方法 | 线与 | 需要并联时改用集电极开路（OC）门加外部上拉电阻
注意 | 电源电压 | 74 系列固定 5 V，74LS 与 74HC 的电平范围不同，不能混着算
```

```math
label: 噪声容限
V_{NH}=V_{OH,\min}-V_{IH,\min},\qquad V_{NL}=V_{IL,\max}-V_{OL,\max}
```

```example
title: 74LS 的噪声容限有多大
step: 手册值：$V_{OH}\ge2.7\ \text{V}$，$V_{IH}\ge2.0\ \text{V}$，$V_{OL}\le0.5\ \text{V}$，$V_{IL}\le0.8\ \text{V}$
step: 高电平容限 $2.7-2.0=0.7\ \text{V}$
step: 低电平容限 $0.8-0.5=0.3\ \text{V}$
answer: 低电平一侧只有 0.3 V 余量，所以 TTL 系统里地线上的压降和毛刺最容易造成误判为高
```

## 三、不同器件之间怎么接

```svg
caption: TTL 与 CMOS 的电平区间，缺口在哪
<svg viewBox="42.8 21 667.2 296" width="667.2" height="296" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M80 60 L80 250" stroke="var(--muted)"/>
<path d="M76 250 L80 250" stroke="var(--muted)"/>
<text x="72" y="254" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">0V</text>
<path d="M76 212 L80 212" stroke="var(--muted)"/>
<text x="72" y="216" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">1V</text>
<path d="M76 174 L80 174" stroke="var(--muted)"/>
<text x="72" y="178" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">2V</text>
<path d="M76 136 L80 136" stroke="var(--muted)"/>
<text x="72" y="140" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">3V</text>
<path d="M76 98 L80 98" stroke="var(--muted)"/>
<text x="72" y="102" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">4V</text>
<path d="M76 60 L80 60" stroke="var(--muted)"/>
<text x="72" y="64" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">5V</text>
<text x="155" y="44" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">TTL 输出</text>
<rect x="110" y="60" width="90" height="98.8" rx="4" stroke="var(--accent)" fill="var(--accent-soft)"/>
<rect x="110" y="234.8" width="90" height="15.2" rx="4" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="285" y="44" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">TTL 输入</text>
<rect x="240" y="60" width="90" height="114" rx="4" stroke="var(--accent)" fill="var(--accent-soft)"/>
<rect x="240" y="219.6" width="90" height="30.4" rx="4" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="445" y="44" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">CMOS 输出</text>
<rect x="400" y="60" width="90" height="21.3" rx="4" stroke="var(--accent)" fill="var(--accent-soft)"/>
<rect x="400" y="231" width="90" height="19" rx="4" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="575" y="44" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">CMOS 输入</text>
<rect x="530" y="60" width="90" height="57" rx="4" stroke="var(--accent)" fill="var(--accent-soft)"/>
<rect x="530" y="193" width="90" height="57" rx="4" stroke="var(--teal)" fill="var(--teal-soft)"/>
<path d="M200 158.8 L648 158.8" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M620 117 L648 117" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M648 158.8 L648 117" stroke="var(--teal)" stroke-width="3"/>
<text x="656" y="141.9" font-size="11" fill="var(--teal)" stroke="none">差这一段</text>
<text x="360" y="282" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">TTL 输出高电平最低只有 2.4 V，CMOS 却要 3.5 V 才认作高</text>
<text x="360" y="304" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">所以 TTL 驱动 CMOS 要加上拉电阻；反过来 CMOS 驱动 TTL 没问题</text>
</svg>
```

把两边的输出范围和输入门限画在同一根电压轴上，问题就看得见了：**TTL 输出的高电平最低只保证 2.4 V，而 5 V CMOS 要 3.5 V 以上才认作高**。中间这段缺口意味着 TTL 直接驱动 CMOS 时，高电平可能落进 CMOS 的「不确定区」，输出随机翻转或者两只管子同时微导通而发热。

解决办法就是给 TTL 输出加一只上拉电阻，把高电平拉到接近 5 V。反方向则没有问题：CMOS 输出高电平接近电源轨，远高于 TTL 的 2.0 V 门限。

| 驱动 → 接收 | 能否直连 | 原因 |
| --- | --- | --- |
| 3.3 V CMOS → 5 V TTL | 可以 | $V_{OH}\approx3.3>2.0$，TTL 认高 |
| 5 V TTL → 3.3 V CMOS | 多数可以 | $V_{OH}\ge2.7>0.7\times3.3=2.31$ |
| 5 V CMOS → 3.3 V CMOS | 不行 | 5 V 高电平会超过 3.3 V 器件的输入耐压 |
| 3.3 V CMOS → 5 V CMOS | 不行 | $3.3<3.5$，对方不认高 |
| 任意 → CMOS 输入 | 必须加下拉或上拉 | 悬空会半导通发热 |

```defs
方法 | 电平转换 | 单向用电阻分压或专用电平转换芯片，双向用 MOS 开关或专用双向芯片
方法 | 串联限流 | 5 V 输出接 3.3 V 输入时串 1 kΩ，靠内部钳位二极管限流，只适用于低速
注意 | 上拉还是下拉 | 输入端默认电平要与系统复位后的状态一致，否则上电会有一次误动作
```

## 四、速度、扇出与选型

```defs
定义 | 扇出 | 一个输出能带多少个同类输入，受输出电流与输入电容双重限制，74LS 约 8～10，74HC 可达 10 以上
性质 | 传输延迟 | TTL 约 10 ns，74HC 约 10 ns，74AHC 可到 5 ns；速度与功耗此消彼长
方法 | 选型 | 5 V 老系统沿用 74LS；新设计一律 3.3 V 或更低电压的 CMOS
```

> [!CAUTION] 别用万用表判断 CMOS 输入
> 万用表的内阻会把高阻节点拉偏，读到的「中间值」既不是高也不是低。判断 CMOS 电路状态要用示波器，或者先确认该点有明确的上拉/下拉。

## 五、自测清单

- [ ] 能画出 CMOS 反相器并说明静态功耗为什么接近零
- [ ] 能算出给定电平参数下的高、低噪声容限
- [ ] 能判断 3.3 V 与 5 V 器件之间哪些组合可以直接相连
- [ ] 能解释 TTL 输入悬空与 CMOS 输入悬空为什么结论相反

```quiz
choice | CMOS 门电路静态功耗极低的原因是 | 电源电压低 ;; 任何时候都有一只管子截止 ;; 输入电容小 ;; 没有电阻 | B | 互补结构保证静态时不存在电源到地的通路。
blank | 74LS 系列 $V_{IL,\max}=0.8$ V、$V_{OL,\max}=0.5$ V，低电平噪声容限为 | 0.3V ;; 0.3 V ;; 0.3伏 | $0.8-0.5=0.3$ V。
choice | TTL 输入端悬空的逻辑效果是 | 高电平 ;; 低电平 ;; 不确定 ;; 损坏器件 | A | 多发射极输入内部上拉，悬空视为高。
self | 说明为什么 5 V CMOS 输出不能直接驱动 3.3 V CMOS 输入 | 5 V 器件的高电平接近 5 V，超过 3.3 V 器件输入的耐压与电源轨，会通过钳位二极管灌入电流甚至损坏；需要电平转换或分压 | 看的是输入耐压。
```
