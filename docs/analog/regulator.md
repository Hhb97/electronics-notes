---
level: 核心
summary: 串联稳压的四个环节、LDO 的压差概念，以及开关电源的占空比、电感纹波与效率账。
tags: [稳压, LDO, 开关电源, 效率]
---

# 稳压电路：线性与开关

> [!ABSTRACT]
> - 串联稳压靠负反馈：取样、比较、放大、调整，四个环节缺一不可。
> - 线性稳压的代价全部压在调整管上，压差越大、电流越大，发热越狠。
> - LDO 的「低压差」指的是输入与输出之间还能稳压的最小差值。
> - 开关电源用占空比换效率，代价是纹波和电磁干扰。

```svg
caption: 串联稳压的四个环节与降压型开关电源的结构对比
<svg viewBox="-6 10 560 369" width="560" height="369" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="40" y="52" width="84" height="46" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="82" y="79.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">基准</text>
<rect x="160" y="52" width="100" height="46" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="210" y="79.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">误差放大</text>
<rect x="296" y="52" width="92" height="46" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="342" y="79.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">调整管</text>
<rect x="424" y="52" width="84" height="46" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="466" y="79.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">V_o</text>
<path d="M128 75 L156 75" stroke="currentColor"/>
<path d="M156 75 L150 78.3 L150 71.7 Z" fill="currentColor" stroke="none"/>
<path d="M264 75 L292 75" stroke="currentColor"/>
<path d="M292 75 L286 78.3 L286 71.7 Z" fill="currentColor" stroke="none"/>
<path d="M392 75 L420 75" stroke="currentColor"/>
<path d="M420 75 L414 78.3 L414 71.7 Z" fill="currentColor" stroke="none"/>
<rect x="296" y="136" width="92" height="42" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="342" y="161.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">取样</text>
<path d="M466 98 L466 157" stroke="var(--muted)"/>
<path d="M466 157 L392 157" stroke="var(--muted)"/>
<path d="M392 157 L398 153.7 L398 160.3 Z" fill="var(--muted)" stroke="none"/>
<path d="M342 136 L342 118" stroke="var(--muted)"/>
<path d="M342 118 L210 118" stroke="var(--muted)"/>
<path d="M210 118 L216 114.7 L216 121.3 Z" fill="var(--muted)" stroke="none"/>
<path d="M210 118 L210 102" stroke="var(--muted)"/>
<text x="46" y="200" font-size="12" fill="var(--muted)" stroke="none">线性稳压：调整管吃掉全部压差，效率约 Vo/Vin</text>
<rect x="40" y="216" width="74" height="44" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="77" y="242.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">V_in</text>
<rect x="140" y="216" width="84" height="44" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="182" y="242.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">开关管</text>
<rect x="252" y="216" width="66" height="44" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="285" y="242.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">L</text>
<rect x="346" y="216" width="80" height="44" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="386" y="242.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">V_out</text>
<path d="M118 238 L136 238" stroke="currentColor"/>
<path d="M136 238 L130 241.3 L130 234.7 Z" fill="currentColor" stroke="none"/>
<path d="M228 238 L248 238" stroke="currentColor"/>
<path d="M248 238 L242 241.3 L242 234.7 Z" fill="currentColor" stroke="none"/>
<path d="M322 238 L342 238" stroke="currentColor"/>
<path d="M342 238 L336 241.3 L336 234.7 Z" fill="currentColor" stroke="none"/>
<circle cx="232" cy="238" r="3.4" fill="currentColor" stroke="none"/>
<path d="M232 238 L232 262" stroke="currentColor"/>
<g transform="rotate(90 232 274)"><path d="M222 264 L222 284 L242 274 Z" stroke="currentColor" fill="var(--surface)"/><path d="M242 264 L242 284" stroke="currentColor"/></g>
<path d="M232 284 L232 296" stroke="currentColor"/>
<path d="M232 296 L232 305" stroke="var(--muted)"/>
<path d="M219 305 L245 305" stroke="var(--muted)"/>
<path d="M224 311 L240 311" stroke="var(--muted)"/>
<path d="M229 317 L235 317" stroke="var(--muted)"/>
<path d="M311 263.5 L333 263.5" stroke="currentColor" stroke-width="2.2"/>
<path d="M311 272.5 L333 272.5" stroke="currentColor" stroke-width="2.2"/>
<path d="M322 238 L322 257" stroke="currentColor"/>
<path d="M322 279 L322 296" stroke="currentColor"/>
<path d="M322 296 L322 305" stroke="var(--muted)"/>
<path d="M309 305 L335 305" stroke="var(--muted)"/>
<path d="M314 311 L330 311" stroke="var(--muted)"/>
<path d="M319 317 L325 317" stroke="var(--muted)"/>
<rect x="112" y="306" width="96" height="40" rx="8" stroke="var(--muted)" fill="var(--surface)"/>
<text x="160" y="330.5" font-size="13" fill="var(--muted)" stroke="none" text-anchor="middle">PWM 控制</text>
<path d="M160 302 L160 264" stroke="var(--muted)"/>
<path d="M160 264 L163.3 270 L156.7 270 Z" fill="var(--muted)" stroke="none"/>
<text x="46" y="366" font-size="12" fill="var(--muted)" stroke="none">开关稳压：开关管只饱和或截止，靠占空比 D=Vo/Vin 稳压</text>
</svg>
```

## 一、串联稳压的四个环节

输入电压波动或负载变化时，输出电压先动，取样网络把变化送回去，误差放大器与基准比较后去控制调整管的导通程度，把输出拉回来。

```defs
方法 | 取样 | 两只电阻分压，取 $V_o$ 的一部分送进比较端
方法 | 基准 | 稳压管或带隙基准提供不随温度变化的参考电压
方法 | 误差放大 | 把取样值与基准相减并放大，输出控制调整管的基极或栅极
方法 | 调整管 | 工作在放大区，等效于一个受控可变电阻，靠改变自身压降稳住输出
注意 | 调整管功耗 | $P=(V_I-V_o)I_o$，全部压差都变成热，效率上限就是 $V_o/V_I$
```

```math
label: 输出电压与效率
V_o=V_{REF}\left(1+\frac{R_1}{R_2}\right),\qquad
\eta=\frac{V_oI_o}{V_II_o}=\frac{V_o}{V_I}
```

```example
title: 12 V 降到 5 V、0.5 A 的线性稳压
step: 输出功率 $P_o=5\times0.5=2.5\ \text{W}$
step: 调整管功耗 $P=(12-5)\times0.5=3.5\ \text{W}$
step: 效率 $\eta=2.5/(2.5+3.5)\approx42\%$
answer: 3.5 W 全变成热，TO-220 必须加散热片；这就是线性稳压只适合小电流或小压差的原因
```

## 二、LDO 的压差与选型

LDO 是低压差线性稳压器，本质仍是串联稳压，只是调整管改用 PMOS，压差可以做到几百毫伏。

```defs
定义 | 压差 $V_{DO}$ | 维持稳压所需的最小 $V_I-V_o$，普通 78 系列约 2 V，LDO 可低至 0.2～0.5 V
方法 | 输入下限 | $V_{I,\min}=V_o+V_{DO}+$ 纹波余量，电池供电时必须按最低电压核算
注意 | 稳定性 | 多数 LDO 对输出电容的 ESR 有要求，换成低 ESR 陶瓷电容可能振荡
```

```example
title: 锂电池直接供 3.3 V 行不行
step: 锂电池 3.0～4.2 V，负载需要 3.3 V、200 mA
step: 选 $V_{DO}=0.3\ \text{V}$ 的 LDO，最低输入需要 3.6 V
step: 电池降到 3.5 V 时已经无法稳压，输出跟着往下掉
answer: 这种情况要用升降压（Buck-Boost）方案；若负载只要 3.0 V，则普通 LDO 可以撑到电池末端
```

## 三、开关电源：用占空比换效率

```svg
caption: Buck 的三条波形：开关、电感电流、输出
<svg viewBox="25.1 2.8 582.8 320.2" width="582.8" height="320.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="70" font-size="12" fill="var(--muted)" stroke="none">开关节点</text>
<text x="40" y="174" font-size="12" fill="var(--muted)" stroke="none">电感电流</text>
<text x="40" y="262" font-size="12" fill="var(--muted)" stroke="none">输出电压</text>
<path d="M140 36 L200 36 L200 96 L290 96 L290 36 L350 36 L350 96 L440 96 L440 36 L500 36 L500 96 L515 96" stroke="var(--muted)" stroke-width="2"/>
<text x="170" y="26" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">Ton</text>
<text x="245" y="26" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">Toff</text>
<text x="524" y="70" font-size="11" fill="var(--muted)" stroke="none">0 或 Vin</text>
<path d="M136 169 L515 169" stroke="var(--muted)" stroke-dasharray="4 4"/>
<path d="M140 186 L200 152 L290 186 L350 152 L440 186 L500 152 L515 158" stroke="var(--accent)" stroke-width="2.2"/>
<text x="524" y="173" font-size="11" fill="var(--accent)" stroke="none">平均值 = Io</text>
<path d="M136 258 L515 258" stroke="var(--muted)" stroke-dasharray="4 4"/>
<path d="M140 261 L200 255 L290 261 L350 255 L440 261 L500 255 L515 257" stroke="var(--teal)" stroke-width="2.2"/>
<text x="524" y="262" font-size="11" fill="var(--teal)" stroke="none">Vo = D × Vin</text>
<text x="300" y="310" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">调占空比就是调输出电压；开关只停在「全通」和「全断」两态，所以效率高</text>
</svg>
```

开关电源效率高的原因全在第一条波形里：**开关管只停在「全通」和「全断」两个状态**。全通时电流大但压降近乎为零，全断时压降大但电流近乎为零，两种情况下 $I \times V$ 都很小，所以损耗小。串联稳压管子长期工作在放大区，压差和电流同时不为零，差额全变成热。

第二条波形是电感电流：导通时上升、关断时下降，围绕平均值 $I_o$ 做三角波。这个三角波的峰峰值就是**纹波电流**，电感越大、开关频率越高，它越小。

输出电压则由占空比决定，$V_o = D \times V_{in}$。调节就是调 $D$，所以开关电源天然适合做反馈闭环。

降压型（Buck）把能量先存进电感再放出，调整管只工作在饱和与截止两个状态，所以自身几乎不耗功。

```defs
公式 | 占空比 | 连续导通模式下 $D=V_o/V_I$，输入变化时调 $D$ 稳住输出
公式 | 电感纹波 | $\Delta I_L=\dfrac{(V_I-V_o)D}{Lf}$，纹波一般取额定电流的 20%～40%
注意 | 不连续模式 | 轻载时电感电流会降到零，此时 $D=V_o/V_I$ 不再成立，输出会抬高
```

```math
label: 三个基本关系
D=\frac{V_o}{V_I},\qquad
\Delta I_L=\frac{(V_I-V_o)D}{Lf},\qquad
\eta\approx\frac{P_o}{P_o+P_{\text{sw}}+P_{\text{core}}}
```

```example
title: 12 V 转 5 V、0.5 A 的 Buck 设计
step: $D=5/12\approx0.42$，取开关频率 $f=500\ \text{kHz}$
step: 取 $L=22\ \mu\text{H}$，纹波 $\Delta I_L=(12-5)\times0.42/(22\ \mu\times500\ \text{k})\approx0.27\ \text{A}$
step: 纹波占额定 0.5 A 的 54%，偏大，改 $L=47\ \mu\text{H}$ 降到约 0.13 A
answer: 效率可达 88%～92%，发热不到 0.5 W；代价是开关噪声与需要布板讲究
```

> [!CAUTION] 开关电源的噪声会串进模拟电路
> 开关节点是方波，$dv/dt$ 很高。给运放、ADC 供电时要么加 LC 后置滤波，要么用 LDO 做二级稳压，否则纹波会直接出现在测量结果里。

## 四、两种方案怎么选

| 指标 | 线性稳压 | 开关稳压 |
| --- | --- | --- |
| 效率 | $V_o/V_I$，压差大时很低 | 85%～95% |
| 输出纹波 | 微伏级 | 毫伏级，开关频率处最明显 |
| 外围元件 | 两只电容 | 电感、电容、二极管或同步管 |
| 电磁干扰 | 几乎没有 | 需要布板与屏蔽 |
| 适合场景 | 小电流、低噪声、压差小 | 大电流、压差大、电池供电 |

判断口诀：**压差乘电流超过 1 W，就该考虑开关方案；给模拟前端供电，最后一级尽量用 LDO。**

## 五、自测清单

- [ ] 能说出串联稳压的四个环节，并指出哪个环节决定输出电压
- [ ] 能用 $V_o/V_I$ 估算线性稳压的效率与调整管功耗
- [ ] 能由 $V_{DO}$ 判断某输入电压下 LDO 还能不能稳压
- [ ] 能用 $D=V_o/V_I$ 与纹波公式选电感

```quiz
choice | 线性稳压电路效率的上限由什么决定 | 基准电压精度 ;; 输入输出压差之比 ;; 取样电阻精度 ;; 输出电容大小 | B | 输入电流约等于输出电流，$\eta\approx V_o/V_I$。
blank | 降压型开关电源连续导通模式下，占空比 $D$ 与输入输出电压的关系是 $D=$ | Vo/Vin ;; V_o/V_I ;; Vo/Vi | 电感伏秒平衡的直接结果。
choice | 12 V 输入、5 V/0.5 A 输出用线性稳压，调整管功耗约 | 2.5 W ;; 3.5 W ;; 6 W ;; 0.5 W | B | $(12-5)\times0.5=3.5$ W。
self | 说明为什么给 ADC 供电常在开关电源后再加一级 LDO | 开关电源纹波和开关噪声会直接进入 ADC 参考与模拟输入，降低有效位数；LDO 抑制高频纹波的能力强（PSRR），可把毫伏级纹波压到微伏级 | 噪声与精度是理由。
```
