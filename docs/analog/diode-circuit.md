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
<svg viewBox="0 0 360 180" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<text x="90" y="18" text-anchor="middle" font-size="12" fill="var(--accent)">半波整流</text>
<circle cx="40" cy="85" r="14"/>
<path d="M34 85 Q40 76 46 85 Q52 94 58 85" stroke="var(--accent)"/>
<path d="M54 85 H92"/>
<path d="M92 70 L112 85 L92 100 Z" fill="var(--accent-soft)" stroke="var(--accent)"/>
<path d="M112 85 H160"/>
<path d="M160 70 V100" stroke="var(--muted)"/>
<text x="160" y="120" text-anchor="middle" font-size="11" fill="var(--muted)">R</text>
<path d="M40 99 V130 M160 100 V130" stroke="var(--muted)"/>
<path d="M40 130 H160" stroke="var(--muted)"/>
<text x="270" y="18" text-anchor="middle" font-size="12" fill="var(--teal)">桥式整流</text>
<rect x="218" y="52" width="104" height="72" rx="6" stroke="var(--teal)"/>
<path d="M236 68 L252 82 L236 96 Z" fill="var(--teal-soft)" stroke="var(--teal)"/>
<path d="M304 68 L288 82 L304 96 Z" fill="var(--teal-soft)" stroke="var(--teal)"/>
<path d="M252 82 H288" stroke="var(--teal)"/>
<path d="M236 96 L304 96" stroke="var(--teal)"/>
<text x="270" y="145" text-anchor="middle" font-size="11" fill="var(--muted)">四只二极管组成电桥</text>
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

```quiz
choice | 桥式整流每半周导通的二极管数量是 | 1 只 ;; 2 只 ;; 4 只 ;; 0 只 | B | 每半周有对角两只导通。
blank | 全波整流输出脉动频率是输入频率的 | 2 倍 ;; 两倍 | 正负半周都被利用。
self | 说出电容滤波的原理 | 峰值时电容充电，谷值时电容向负载放电，填补波形凹陷 | 时间常数越大越平滑。
```
