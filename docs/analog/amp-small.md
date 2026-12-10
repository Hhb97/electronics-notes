---
level: 核心
summary: 小信号模型与三种基本放大电路：共射、共集、共基的增益与电阻计算。
tags: [小信号模型, 放大电路, 电路图]
---

# 小信号模型与基本放大电路

> [!ABSTRACT]
> - 小信号模型把非线性晶体管在 Q 点附近线性化。
> - 共射放大倍数最大且反相，共集输入电阻高，共基高频特性好。
> - 计算时先画交流通路，再代入小信号参数。

## 一、小信号模型

```svg
caption: BJT 简化小信号（h 参数）模型
<svg viewBox="29 55.6 560 197.4" width="560" height="197.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M70 80 L210 80" stroke="currentColor"/>
<circle cx="210" cy="80" r="3.4" fill="currentColor" stroke="none"/>
<path d="M210 80 L210 100" stroke="currentColor"/>
<text x="58" y="86" font-size="13" fill="currentColor" stroke="none" text-anchor="end">b</text>
<text x="196" y="214" font-size="13" fill="currentColor" stroke="none" text-anchor="middle">e</text>
<rect x="202" y="100" width="16" height="56" stroke="var(--accent)" fill="var(--surface)"/>
<text x="236" y="134" font-size="12" fill="var(--accent)" stroke="none">rbe</text>
<path d="M210 156 L210 190" stroke="currentColor"/>
<path d="M160 190 L470 190" stroke="var(--muted)"/>
<path d="M470 190 L470 199" stroke="var(--muted)"/>
<path d="M457 199 L483 199" stroke="var(--muted)"/>
<path d="M462 205 L478 205" stroke="var(--muted)"/>
<path d="M467 211 L473 211" stroke="var(--muted)"/>
<path d="M400 110 L560 110" stroke="var(--teal)"/>
<circle cx="400" cy="110" r="3.4" fill="currentColor" stroke="none"/>
<text x="566" y="116" font-size="13" fill="var(--teal)" stroke="none">c</text>
<path d="M400 110 L400 134" stroke="var(--teal)"/>
<circle cx="400" cy="160" r="26" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M400 186 L400 190" stroke="var(--teal)"/>
<path d="M400 178 L400 143" stroke="var(--teal)"/>
<path d="M400 143 L403.9 150 L396.1 150 Z" fill="var(--teal)" stroke="none"/>
<text x="434" y="146" font-size="12.5" fill="var(--teal)" stroke="none">βib</text>
<text x="70" y="240" font-size="12" fill="var(--muted)" stroke="none">输入端一个电阻，输出端一个受 i_b 控制的电流源</text>
</svg>
```

```defs
定义 | $r_{be}$ | 基极-发射极间的小信号输入电阻
定义 | $g_m$ | 跨导，$g_m=I_C/V_T$，反映 $v_{be}$ 对 $i_c$ 的控制能力
注意 | 常用公式 | $r_{be}\approx r_{bb'}+(1+\beta)\dfrac{26\text{mV}}{I_E}$
```

```math
label: 小信号参数关系
g_m=\frac{I_C}{V_T},\qquad r_{be}\approx\frac{\beta}{g_m}=\frac{\beta V_T}{I_C}
```

```example
title: 计算小信号参数
step: $I_C=1$mA，$V_T=26$mV
step: $g_m=1\text{mA}/26\text{mV}\approx38.5$mS
step: 若 $\beta=100$，则 $r_{be}\approx\beta/g_m=2.6\,\text{k}\Omega$
answer: $g_m\approx38.5$mS，$r_{be}\approx2.6\,\text{k}\Omega$
```

## 二、三种基本组态

```defs
方法 | 共射增益 | $A_v=-\beta(R_C\parallel R_L)/r_{be}$，负号表示反相
方法 | 共集增益 | $A_v\approx1$，输入电阻高、输出电阻低
方法 | 共基增益 | $A_v\approx g_m(R_C\parallel R_L)$，同相
注意 | 负载处理 | 交流分析时 $R_C$ 与 $R_L$ 并联
```

```math
label: 共射放大倍数
A_v=-\frac{\beta(R_C\parallel R_L)}{r_{be}},\qquad R_i\approx r_{be}
```

```example
title: 计算共射放大倍数
step: $\beta=100$，$r_{be}=2.6\,\text{k}\Omega$，$R_C=3\,\text{k}\Omega$，$R_L=3\,\text{k}\Omega$
step: $R_C\parallel R_L=1.5\,\text{k}\Omega$
step: $A_v=-100\times1.5/2.6\approx-57.7$
answer: 电压放大倍数约 -58，输出反相
```

```svg
caption: 三种组态：区别只在哪个极是公共端
<svg viewBox="2.4 18.4 736.8 246.6" width="736.8" height="246.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="40" y="56" width="220" height="170" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="150" y="80" font-size="13.5" fill="currentColor" stroke="none" text-anchor="middle" font-weight="600">共射</text>
<path d="M97.9 134 L120 134" stroke="currentColor"/>
<path d="M120 118.7 L120 149.3" stroke="currentColor" stroke-width="3.1"/>
<path d="M120 126.3 L137.8 107.7" stroke="currentColor"/>
<path d="M120 141.7 L137.8 160.3" stroke="currentColor"/>
<path d="M137.8 160.3 L137.8 160.3" stroke="currentColor"/>
<path d="M137.8 160.3 L137.8 160.3 L137.8 160.3 Z" fill="currentColor" stroke="none"/>
<path d="M133.6 154 L126.6 150.5 L132.8 146.3 Z" fill="currentColor" stroke="none"/>
<path d="M75.9 134 L97.9 134" stroke="var(--accent)"/>
<text x="71.9" y="138" font-size="11" fill="var(--accent)" stroke="none" text-anchor="end">输入</text>
<path d="M137.8 107.7 L167.8 95.7" stroke="var(--teal)"/>
<text x="171.8" y="99.7" font-size="11" fill="var(--teal)" stroke="none">输出</text>
<path d="M137.8 160.3 L167.8 172.3" stroke="var(--muted)"/>
<text x="171.8" y="176.3" font-size="11" fill="var(--muted)" stroke="none">公共</text>
<text x="150" y="212" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">电压增益大，输出反相</text>
<rect x="270" y="56" width="220" height="170" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="380" y="80" font-size="13.5" fill="currentColor" stroke="none" text-anchor="middle" font-weight="600">共集</text>
<path d="M327.9 134 L350 134" stroke="currentColor"/>
<path d="M350 118.7 L350 149.3" stroke="currentColor" stroke-width="3.1"/>
<path d="M350 126.3 L367.9 107.7" stroke="currentColor"/>
<path d="M350 141.7 L367.9 160.3" stroke="currentColor"/>
<path d="M367.9 160.3 L367.9 160.3" stroke="currentColor"/>
<path d="M367.9 160.3 L367.9 160.3 L367.9 160.3 Z" fill="currentColor" stroke="none"/>
<path d="M363.6 154 L356.6 150.5 L362.8 146.3 Z" fill="currentColor" stroke="none"/>
<path d="M305.9 134 L327.9 134" stroke="var(--accent)"/>
<text x="301.9" y="138" font-size="11" fill="var(--accent)" stroke="none" text-anchor="end">输入</text>
<path d="M367.9 107.7 L397.9 95.7" stroke="var(--muted)"/>
<text x="401.9" y="99.7" font-size="11" fill="var(--muted)" stroke="none">公共</text>
<path d="M367.9 160.3 L397.9 172.3" stroke="var(--teal)"/>
<text x="401.9" y="176.3" font-size="11" fill="var(--teal)" stroke="none">输出</text>
<text x="380" y="212" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">增益≈1，做缓冲级</text>
<rect x="500" y="56" width="220" height="170" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="610" y="80" font-size="13.5" fill="currentColor" stroke="none" text-anchor="middle" font-weight="600">共基</text>
<path d="M557.9 134 L580 134" stroke="currentColor"/>
<path d="M580 118.7 L580 149.3" stroke="currentColor" stroke-width="3.1"/>
<path d="M580 126.3 L597.9 107.7" stroke="currentColor"/>
<path d="M580 141.7 L597.9 160.3" stroke="currentColor"/>
<path d="M597.9 160.3 L597.9 160.3" stroke="currentColor"/>
<path d="M597.9 160.3 L597.9 160.3 L597.9 160.3 Z" fill="currentColor" stroke="none"/>
<path d="M593.6 154 L586.6 150.5 L592.8 146.3 Z" fill="currentColor" stroke="none"/>
<path d="M535.9 134 L557.9 134" stroke="var(--muted)"/>
<text x="531.9" y="138" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">公共</text>
<path d="M597.9 107.7 L627.9 95.7" stroke="var(--teal)"/>
<text x="631.9" y="99.7" font-size="11" fill="var(--teal)" stroke="none">输出</text>
<path d="M597.9 160.3 L627.9 172.3" stroke="var(--accent)"/>
<text x="631.9" y="176.3" font-size="11" fill="var(--accent)" stroke="none">输入</text>
<text x="610" y="212" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">高频特性好，Ri 小</text>
<text x="380" y="252" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">「共什么」说的就是哪个极是公共端，输入输出各占剩下两个</text>
</svg>
```

组态的名字其实就是答案：**「共什么」说的是哪个极作为输入输出的公共端**，剩下两个极一个当输入、一个当输出。记住这一条，三种组态就不需要死记。

它们的分工也很清楚：共射电压增益大但输出反相，是主力放大级；共集电压增益约等于 1，胜在输入电阻大、输出电阻小，用来做缓冲和输出级；共基输入电阻小、没有密勒效应，高频特性最好，常用在高频和宽带电路里。

## 三、分析步骤

```defs
方法 | 四步法 | 画直流通路求 Q → 算小信号参数 → 画交流通路 → 求增益与电阻
注意 | 电源处理 | 交流通路中直流电源视为接地
注意 | 电容处理 | 耦合电容和旁路电容在交流下视为短路
```

> [!CAUTION] 负极号不能丢
> 共射电路输出与输入反相，$A_v$ 为负。只写放大倍数的绝对值会丢失相位信息。

## 四、输入输出电阻与级联

单级增益算对只是第一步。真实电路是「信号源 → 第一级 → 第二级 → 负载」，每一级都要分压，最终增益往往比单级相乘小很多。

```defs
定义 | 输入电阻 $R_i$ | 从输入端看进去的等效电阻，$R_i=R_b\parallel r_{be}$，它决定信号源被拉低多少
定义 | 输出电阻 $R_o$ | 从输出端看回去的等效电阻，共射约等于 $R_C$，它决定带负载能力
方法 | 级联 | 各级增益相乘，但每级都要乘上前后级之间的分压系数
```

```math
label: 带源电阻和负载的真实增益
A_{vs}=\frac{R_i}{R_s+R_i}\cdot A_v\cdot\frac{R_L}{R_o+R_L}
```

```example
title: 两级共射的真实增益
step: 每级 $A_v=-50$，$R_i=1\ \text{k}\Omega$，$R_o=2\ \text{k}\Omega$，信号源内阻忽略
step: 第一级输出接第二级输入：分压 $1/(2+1)=1/3$
step: 理想相乘 $50\times50=2500$，实际 $2500\times1/3\approx833$
answer: 中间加一级射极跟随器（$R_i$ 大、$R_o$ 小）做缓冲，可以把这一级的衰减补回来
```

## 五、自测清单

- [ ] 能写出带源电阻与负载的增益表达式，并指出两个分压系数各由什么决定
- [ ] 能计算两级级联时中间分压造成的损失
- [ ] 能说明射极跟随器适合作缓冲级的两个理由

```quiz
choice | 共射放大电路的电压增益符号为 | 正 ;; 负 ;; 零 ;; 不确定 | B | 共射输出反相。
blank | $R_C$ 与负载 $R_L$ 在交流分析中应 | 并联 ;; 相加 | 交流等效电阻为并联值。
self | 说出分析放大电路的四步 | 求静态工作点；算小信号参数；画交流通路；求增益与输入输出电阻 | 先直流后交流。
```
