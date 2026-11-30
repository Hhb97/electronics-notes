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
