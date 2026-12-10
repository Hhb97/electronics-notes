---
level: 核心
summary: 二极管电路的分析方法，以及半波、全波、桥式整流和滤波电路的波形变化。
tags: [二极管, 整流, 电路图]
---

# 二极管电路与整流

> [!ABSTRACT]
> - 分析二极管电路先判断导通/截止，再按对应等效电路求解。
> - 半波整流只保留半个周期，全波与桥式整流利用两个半周。
> - 电容滤波把脉动直流变成较平滑的直流。

## 一、二极管电路分析

```defs
方法 | 判断状态 | 先假设导通或截止，验证电流方向是否符合二极管单向导电性
注意 | 恒压降模型 | 硅管导通时压降取 0.7V，截止时视为开路
注意 | 优先导通 | 多个二极管时，阳极电位最高的管子往往优先导通
```

```math
label: 带限幅电阻的二极管电流
I_D=\frac{V_{CC}-V_D}{R},\quad V_D\approx0.7\text{ V（硅管导通）}
```

```example
title: 分析限幅电路
step: 输入 $v_i=5\sin\omega t$，二极管阳极接地，阴极经电阻接输入
step: 当 $v_i>0.7$V 时二极管反偏截止，输出等于输入
step: 当 $v_i<-0.7$V 时二极管导通，输出被钳位在 $-0.7$V
answer: 负半周被削去，输出最低约为 -0.7V
```

## 二、整流电路

```svg
caption: 半波整流与全波桥式整流
<svg viewBox="7.6 4.1 632.1 294.9" width="632.1" height="294.9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="150" y="46" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">半波整流</text>
<circle cx="78" cy="150" r="23" stroke="var(--teal)" fill="var(--surface)"/>
<text x="78" y="157" font-size="17" fill="var(--teal)" stroke="none" text-anchor="middle">~</text>
<path d="M78 127 L78 95 L137 95" stroke="var(--teal)"/>
<g transform="rotate(0 160 95)"><path d="M149 84 L149 106 L171 95 Z" stroke="var(--accent)" fill="var(--surface)"/><path d="M171 84 L171 106" stroke="var(--accent)"/></g>
<path d="M183 95 L268 95 L268 116" stroke="var(--teal)"/>
<rect x="260" y="120" width="16" height="54" stroke="var(--teal)" fill="var(--surface)"/>
<text x="284" y="156" font-size="12" fill="var(--teal)" stroke="none">R 负载</text>
<path d="M268 174 L268 215 L78 215 L78 173" stroke="var(--teal)"/>
<text x="160" y="82" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">D</text>
<text x="48" y="156" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">ui</text>
<text x="480" y="46" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">桥式整流</text>
<path d="M397.4 150.2 L426.2 128.6" stroke="var(--teal)"/>
<path d="M443.8 115.4 L472.6 93.8" stroke="var(--teal)"/>
<path d="M477.4 93.8 L506.2 115.4" stroke="var(--teal)"/>
<path d="M523.8 128.6 L552.6 150.2" stroke="var(--teal)"/>
<path d="M472.6 210.2 L443.8 188.6" stroke="var(--teal)"/>
<path d="M426.2 175.4 L397.4 153.8" stroke="var(--teal)"/>
<path d="M477.4 210.2 L506.2 188.6" stroke="var(--teal)"/>
<path d="M523.8 175.4 L552.6 153.8" stroke="var(--teal)"/>
<g transform="rotate(-36.9 435 122)"><path d="M424 111 L424 133 L446 122 Z" stroke="var(--teal)" fill="var(--surface)"/><path d="M446 111 L446 133" stroke="var(--teal)"/></g>
<g transform="rotate(-143.1 515 122)"><path d="M504 111 L504 133 L526 122 Z" stroke="var(--teal)" fill="var(--surface)"/><path d="M526 111 L526 133" stroke="var(--teal)"/></g>
<g transform="rotate(-143.1 435 182)"><path d="M424 171 L424 193 L446 182 Z" stroke="var(--teal)" fill="var(--surface)"/><path d="M446 171 L446 193" stroke="var(--teal)"/></g>
<g transform="rotate(-36.9 515 182)"><path d="M504 171 L504 193 L526 182 Z" stroke="var(--teal)" fill="var(--surface)"/><path d="M526 171 L526 193" stroke="var(--teal)"/></g>
<text x="416" y="138" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">D1</text>
<text x="536" y="138" font-size="11" fill="var(--muted)" stroke="none">D2</text>
<text x="416" y="200" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">D3</text>
<text x="536" y="200" font-size="11" fill="var(--muted)" stroke="none">D4</text>
<circle cx="395" cy="152" r="3.4" fill="var(--teal)" stroke="none"/>
<circle cx="475" cy="92" r="3.4" fill="var(--teal)" stroke="none"/>
<circle cx="555" cy="152" r="3.4" fill="var(--teal)" stroke="none"/>
<circle cx="475" cy="212" r="3.4" fill="var(--teal)" stroke="none"/>
<path d="M475 92 L475 66 L620 66 L620 118" stroke="var(--teal)"/>
<path d="M475 212 L475 238 L620 238 L620 182" stroke="var(--teal)"/>
<rect x="612" y="118" width="16" height="64" stroke="var(--teal)" fill="var(--surface)"/>
<text x="592" y="60" font-size="14" fill="var(--accent)" stroke="none">+</text>
<text x="592" y="246" font-size="14" fill="var(--accent)" stroke="none">−</text>
<circle cx="353" cy="152" r="15" stroke="var(--teal)" fill="var(--surface)"/>
<text x="353" y="158" font-size="14" fill="var(--teal)" stroke="none" text-anchor="middle">~</text>
<path d="M368 152 L389 152" stroke="var(--teal)"/>
<text x="353" y="186" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">AC 输入</text>
<path d="M561 152 L581 152" stroke="var(--teal)"/>
<circle cx="584" cy="152" r="3.4" stroke="var(--teal)" fill="var(--surface)"/>
<text x="620" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">RL</text>
<text x="480" y="286" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">正半周 D1、D4 导通，负半周 D2、D3 导通</text>
</svg>
```

```defs
定义 | 半波整流 | 只让正半周通过，输出脉动频率等于输入频率
定义 | 全波整流 | 正负半周都变为同一方向，脉动频率为输入的两倍
定义 | 桥式整流 | 四只二极管组成电桥，不需要中心抽头变压器
注意 | 二极管压降 | 桥式整流每半周经过两只二极管，压降约 1.4V
```

```math
label: 整流输出的直流平均值
V_{o(\text{avg})}=\frac{2V_m}{\pi}\ \text{（全波）},\qquad V_{o(\text{avg})}=\frac{V_m}{\pi}\ \text{（半波）}
```

```example
title: 计算桥式整流输出
step: 变压器副边峰值电压 $V_m=10$V
step: 桥式整流每半周有两只二极管导通，压降约 1.4V
step: 输出峰值约 $10-1.4=8.6$V
answer: 平均值 $2\times8.6/\pi\approx5.5$V
```

## 三、滤波电路

```defs
定义 | 电容滤波 | 在整流输出并联电容，峰值时充电、谷值时放电
注意 | 时间常数 | $R_LC$ 越大，输出越平滑
注意 | 输出升高 | 电容滤波后平均值升高，接近峰值
```

```math
label: 电容滤波的经验估计
V_{o(\text{avg})}\approx1.2\,V_2\quad(\text{桥式整流加电容滤波})
```

> [!CAUTION] 二极管承受的最大反向电压
> 桥式整流中每只二极管承受的最大反向电压约为 $\sqrt2V_2$，选型时必须留余量。

把三个阶段的波形叠起来看，滤波到底做了什么就很直观：

```svg
caption: 从交流到带纹波的直流
<svg viewBox="24.2 21.9 576.8 313.1" width="576.8" height="313.1" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M114 70 L508 70" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="40" y="74" font-size="12" fill="var(--muted)" stroke="none">输入</text>
<text x="518" y="74" font-size="11.5" fill="var(--muted)" stroke="none">交流</text>
<path d="M114 170 L508 170" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="40" y="174" font-size="12" fill="var(--muted)" stroke="none">桥式整流后</text>
<text x="518" y="174" font-size="11.5" fill="var(--accent)" stroke="none">脉动直流</text>
<path d="M114 272 L508 272" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="40" y="276" font-size="12" fill="var(--muted)" stroke="none">加电容滤波</text>
<text x="518" y="276" font-size="11.5" fill="var(--teal)" stroke="none">带纹波的直流</text>
<path d="M120 70 L124 65.6 L128 61.2 L132 57 L136 53 L140 49.3 L144 46 L148 43 L152 40.6 L156 38.6 L160 37.2 L164 36.3 L168 36 L172 36.3 L176 37.2 L180 38.6 L184 40.6 L188 43 L192 46 L196 49.3 L200 53 L204 57 L208 61.2 L212 65.6 L216 70 L220 74.4 L224 78.8 L228 83 L232 87 L236 90.7 L240 94 L244 97 L248 99.4 L252 101.4 L256 102.8 L260 103.7 L264 104 L268 103.7 L272 102.8 L276 101.4 L280 99.4 L284 97 L288 94 L292 90.7 L296 87 L300 83 L304 78.8 L308 74.4 L312 70 L316 65.6 L320 61.2 L324 57 L328 53 L332 49.3 L336 46 L340 43 L344 40.6 L348 38.6 L352 37.2 L356 36.3 L360 36 L364 36.3 L368 37.2 L372 38.6 L376 40.6 L380 43 L384 46 L388 49.3 L392 53 L396 57 L400 61.2 L404 65.6 L408 70 L412 74.4 L416 78.8 L420 83 L424 87 L428 90.7 L432 94 L436 97 L440 99.4 L444 101.4 L448 102.8 L452 103.7 L456 104 L460 103.7 L464 102.8 L468 101.4 L472 99.4 L476 97 L480 94 L484 90.7 L488 87 L492 83 L496 78.8 L500 74.4 L504 70" stroke="var(--muted)" stroke-width="2"/>
<path d="M120 170 L124 165.6 L128 161.2 L132 157 L136 153 L140 149.3 L144 146 L148 143 L152 140.6 L156 138.6 L160 137.2 L164 136.3 L168 136 L172 136.3 L176 137.2 L180 138.6 L184 140.6 L188 143 L192 146 L196 149.3 L200 153 L204 157 L208 161.2 L212 165.6 L216 170 L220 165.6 L224 161.2 L228 157 L232 153 L236 149.3 L240 146 L244 143 L248 140.6 L252 138.6 L256 137.2 L260 136.3 L264 136 L268 136.3 L272 137.2 L276 138.6 L280 140.6 L284 143 L288 146 L292 149.3 L296 153 L300 157 L304 161.2 L308 165.6 L312 170 L316 165.6 L320 161.2 L324 157 L328 153 L332 149.3 L336 146 L340 143 L344 140.6 L348 138.6 L352 137.2 L356 136.3 L360 136 L364 136.3 L368 137.2 L372 138.6 L376 140.6 L380 143 L384 146 L388 149.3 L392 153 L396 157 L400 161.2 L404 165.6 L408 170 L412 165.6 L416 161.2 L420 157 L424 153 L428 149.3 L432 146 L436 143 L440 140.6 L444 138.6 L448 137.2 L452 136.3 L456 136 L460 136.3 L464 137.2 L468 138.6 L472 140.6 L476 143 L480 146 L484 149.3 L488 153 L492 157 L496 161.2 L500 165.6 L504 170" stroke="var(--accent)" stroke-width="2.2"/>
<path d="M120 272 L124 267.6 L128 263.2 L132 259 L136 255 L140 251.3 L144 248 L148 245 L152 242.6 L156 240.6 L160 239.2 L164 238.3 L168 238 L172 238.3 L176 239.2 L180 240.2 L184 241.2 L188 242.2 L192 243.2 L196 244.3 L200 245.3 L204 246.3 L208 247.3 L212 248.3 L216 249.4 L220 250.4 L224 251.4 L228 252.4 L232 253.4 L236 251.3 L240 248 L244 245 L248 242.6 L252 240.6 L256 239.2 L260 238.3 L264 238 L268 238.3 L272 239.2 L276 240.2 L280 241.2 L284 242.2 L288 243.2 L292 244.3 L296 245.3 L300 246.3 L304 247.3 L308 248.3 L312 249.4 L316 250.4 L320 251.4 L324 252.4 L328 253.4 L332 251.3 L336 248 L340 245 L344 242.6 L348 240.6 L352 239.2 L356 238.3 L360 238 L364 238.3 L368 239.2 L372 240.2 L376 241.2 L380 242.2 L384 243.2 L388 244.3 L392 245.3 L396 246.3 L400 247.3 L404 248.3 L408 249.4 L412 250.4 L416 251.4 L420 252.4 L424 253.4 L428 251.3 L432 248 L436 245 L440 242.6 L444 240.6 L448 239.2 L452 238.3 L456 238 L460 238.3 L464 239.2 L468 240.2 L472 241.2 L476 242.2 L480 243.2 L484 244.3 L488 245.3 L492 246.3 L496 247.3 L500 248.3 L504 249.4" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M452 238 L452 251.6" stroke="var(--muted)" stroke-dasharray="3 3"/>
<text x="452" y="228" font-size="11" fill="var(--teal)" stroke="none" text-anchor="middle">纹波</text>
<text x="300" y="322" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">C 越大、负载越轻，纹波越小——代价是开机浪涌电流越大</text>
</svg>
```

整流只是把负半周翻上来，输出仍然是**从 0 到峰值反复摆动的脉动直流**，直接拿去供电没法用。电容的作用是在峰值时充满，在谷值时顶上去——于是波形的谷被填平，只剩下一段放电形成的斜坡，这段起伏就是**纹波**。

由此也能看出纹波受什么影响：放电斜率约为 $I_L/C$，所以**负载越重（$I_L$ 大）、电容越小，纹波越大**。这正是经验公式 $V_{o(	ext{avg})}pprox1.2V_2$ 成立的前提——它默认纹波不大，平均值才接近峰值。

> [!CAUTION] 电容不是越大越好
> 加大电容确实能压纹波，但上电瞬间空电容近似短路，浪涌电流可能是稳态电流的几十倍，容易打坏整流管或跳闸。大容量场合要加负温度系数热敏电阻或软启动电路。

## 四、稳压管的限流电阻怎么定

稳压管必须串一个电阻限流：电阻太大，输入电压跌落时稳压管就失效；电阻太小，空载时稳压管会因电流过大而烧掉。这不是「随便取个 1 k」，而是有区间的。

```defs
方法 | 上限 | 输入最低、负载最重时，稳压管仍要有 $I_{Z,\min}$ 才能稳压
方法 | 下限 | 输入最高、负载最轻（空载）时，稳压管电流不能超过 $I_{Z,\max}$
注意 | 空载最危险 | 负载一断开，全部电流都灌进稳压管，这是选电阻的约束条件
```

```math
label: 限流电阻的取值区间
R_{\max}=\frac{V_{I,\min}-V_Z}{I_{Z,\min}+I_{L,\max}},\qquad
R_{\min}=\frac{V_{I,\max}-V_Z}{I_{Z,\max}+I_{L,\min}}
```

```example
title: 给 6 V 稳压管选限流电阻
step: 条件：$V_I=15\ \text{V}\pm10\%$（即 13.5～16.5 V），$V_Z=6\ \text{V}$，$I_L=0\sim20\ \text{mA}$，$I_Z=5\sim40\ \text{mA}$
step: $R_{\max}=(13.5-6)/(5+20)\ \text{mA}=300\ \Omega$
step: $R_{\min}=(16.5-6)/(40+0)\ \text{mA}=262\ \Omega$
step: 取标称值 $R=270\ \Omega$，校验两种极端：最高压空载 $I_Z=38.9\ \text{mA}<40$，最低压满载 $I_Z=7.8\ \text{mA}>5$
answer: $R=270\ \Omega$，功率至少 $P=(16.5-6)^2/270\approx0.4\ \text{W}$，选 1 W
```

## 五、自测清单

- [ ] 能写出限流电阻上下限的表达式，并说出每个边界对应哪种极端工况
- [ ] 能解释为什么空载时稳压管最危险
- [ ] 能根据电阻上的最大功率选择电阻的额定功率

```quiz
choice | 桥式整流每半周导通的二极管数量是 | 1 只 ;; 2 只 ;; 4 只 ;; 0 只 | B | 每半周有对角两只导通。
blank | 全波整流输出脉动频率是输入频率的 | 2 倍 ;; 两倍 | 正负半周都被利用。
self | 说出电容滤波的原理 | 峰值时电容充电，谷值时电容向负载放电，填补波形凹陷 | 时间常数越大越平滑。
```
