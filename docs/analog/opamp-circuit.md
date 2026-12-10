---
level: 核心
summary: 比例、加减、积分与微分运算电路，用虚短虚断推导传递关系。
tags: [运算电路, 运放, 电路图]
---

# 比例、加减与积分微分电路

> [!ABSTRACT]
> - 反相比例电路增益为 $-R_f/R_1$，同相比例电路增益为 $1+R_f/R_1$。
> - 加减电路在反相端汇总多路输入。
> - 积分和微分电路把电阻换成电容或反过来。

## 一、比例电路

```svg
caption: 反相比例运算电路
<svg viewBox="-50.8 24.1 560 168.3" width="560" height="168.3" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M20 110 L52 110" stroke="currentColor"/>
<path d="M52 110 L45 113.8 L45 106.2 Z" fill="currentColor" stroke="none"/>
<text x="20" y="100" font-size="12" fill="var(--muted)" stroke="none">vi</text>
<rect x="60" y="102" width="40" height="16" stroke="var(--muted)" fill="var(--surface)"/>
<text x="80" y="96" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">R1</text>
<path d="M100 110 L136 110" stroke="var(--muted)"/>
<circle cx="136" cy="110" r="3.4" fill="currentColor" stroke="none"/>
<path d="M136 110 L168 110 L168 86 L200 86" stroke="var(--muted)"/>
<text x="124" y="100" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">A</text>
<path d="M200 62 L200 158 L292 110 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="212" y="91" font-size="15" fill="var(--accent)" stroke="none">−</text>
<text x="212" y="139" font-size="15" fill="var(--accent)" stroke="none">+</text>
<path d="M168 134 L168 160" stroke="var(--muted)"/>
<path d="M168 158 L168 167" stroke="var(--muted)"/>
<path d="M155 167 L181 167" stroke="var(--muted)"/>
<path d="M160 173 L176 173" stroke="var(--muted)"/>
<path d="M165 179 L171 179" stroke="var(--muted)"/>
<path d="M136 110 L136 62 L196 62" stroke="var(--teal)"/>
<rect x="196" y="54" width="40" height="16" stroke="var(--teal)" fill="var(--surface)"/>
<text x="216" y="46" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">Rf</text>
<path d="M236 62 L302 62 L302 110" stroke="var(--teal)"/>
<path d="M292 110 L430 110" stroke="var(--teal)"/>
<circle cx="302" cy="110" r="3.4" fill="currentColor" stroke="none"/>
<text x="436" y="104" font-size="12" fill="var(--teal)" stroke="none">vo</text>
</svg>
```

```defs
定义 | 反相比例 | 输入接反相端，同相端接地，增益为负
定义 | 同相比例 | 输入接同相端，反相端经电阻接地，增益为正
注意 | 虚地 | 反相电路中 $v_-\approx0$，称为虚地
```

```math
label: 比例电路增益
A_v=-\frac{R_f}{R_1}\quad(\text{反相}),\qquad A_v=1+\frac{R_f}{R_1}\quad(\text{同相})
```

```example
title: 推导反相比例增益
step: 虚断：流过 $R_1$ 的电流全部流向 $R_f$
step: 虚短：$v_-=v_+=0$，故 $i_1=v_i/R_1$
step: $v_o-0=-i_1R_f$
answer: $v_o=-\dfrac{R_f}{R_1}v_i$
```

## 二、加减电路

```defs
方法 | 反相加法 | 多路输入分别经电阻接反相端，输出为各输入的加权和取负
方法 | 减法电路 | 一路接同相端、一路接反相端，配合电阻匹配
注意 | 电阻匹配 | 为减小失调，常取平衡电阻
```

```math
label: 反相加法器
v_o=-R_f\left(\frac{v_1}{R_1}+\frac{v_2}{R_2}+\cdots\right)
```

```example
title: 加法器计算
step: $R_1=R_2=R_f=10\,\text{k}\Omega$
step: $v_1=2$V，$v_2=1$V
answer: $v_o=-(2+1)=-3$V
```

## 三、积分与微分

积分和微分对同一个方波的反应正好相反，看波形比看公式直观：

```svg
caption: 方波经积分变三角，经微分变尖脉冲
<svg viewBox="8.8 26.8 560 312.2" width="560" height="312.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M124 70 L500 70" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="40" y="74" font-size="12" fill="var(--muted)" stroke="none">方波输入</text>
<path d="M124 170 L500 170" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="40" y="174" font-size="12" fill="var(--muted)" stroke="none">积分输出</text>
<path d="M124 266 L500 266" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="40" y="270" font-size="12" fill="var(--muted)" stroke="none">微分输出</text>
<path d="M130 40 L220 40 L220 100 L310 100 L310 40 L400 40 L400 100 L490 100" stroke="var(--muted)" stroke-width="2"/>
<path d="M130 140 L220 200 L310 140 L400 200 L490 140" stroke="var(--accent)" stroke-width="2.2"/>
<path d="M130 266 L218 266 L220 236 L222 266 L308 266 L310 296 L312 266 L398 266 L400 236 L402 266 L488 266 L490 296 L492 266" stroke="var(--teal)" stroke-width="2.2"/>
<text x="508" y="74" font-size="11.5" fill="var(--muted)" stroke="none">跳变</text>
<text x="508" y="174" font-size="11.5" fill="var(--accent)" stroke="none">三角波</text>
<text x="508" y="270" font-size="11.5" fill="var(--teal)" stroke="none">尖脉冲</text>
<text x="310" y="326" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">积分把跳变磨平，微分把跳变放大——所以微分器对噪声特别敏感</text>
</svg>
```

**积分器把跳变磨平**：输入恒定时输出以恒定斜率爬升，方波于是变成三角波。**微分器把跳变放大**：输入不变时输出为零，只在跳变瞬间冲出一个尖峰。

由此也能看出微分器的工程麻烦：噪声都是高频小跳变，微分器会把它们一并放大成尖刺。实用的微分电路必须串一只小电阻或并一只小电容限制高频增益，否则输出全是毛刺。

```defs
定义 | 积分电路 | 反馈元件为电容，输出是输入的积分
定义 | 微分电路 | 输入元件为电容，输出是输入的微分
注意 | 初始条件 | 积分电路输出与电容初始电压有关
```

```math
label: 积分与微分关系
v_o(t)=-\frac{1}{RC}\int v_i(t)\,dt,\qquad v_o(t)=-RC\frac{dv_i(t)}{dt}
```

```example
title: 方波变三角波
step: 积分电路输入为方波，正电平时输出线性下降
step: 负电平时输出线性上升
answer: 输出为三角波，斜率为 $-v_i/(RC)$
```

> [!CAUTION] 微分电路对噪声敏感
> 高频噪声会被放大，实际电路常加小电容或电阻做补偿。

## 四、仪表放大器与单电源偏置

两个工程上高频出现的电路：一个是测量微弱差分信号用的仪表放大器，一个是单电源系统里给交流信号「垫高」的虚拟地。

```defs
方法 | 三运放仪放 | 前两级同相输入、高输入阻抗，第三级做差动，$R_G$ 一只电阻调增益
方法 | 虚拟地 | 单电源时用两个等值电阻分压再经电压跟随器缓冲，得到 $V_{CC}/2$ 作交流参考
注意 | 共模抑制 | 增益靠 $R_G$，但共模抑制靠第三级四只电阻的匹配精度
```

```math
label: 仪放的增益
A=\left(1+\frac{2R}{R_G}\right)\cdot\frac{R_f}{R}
```

```example
title: 桥式传感器放大
step: 传感器输出差模 2 mV、共模 2.5 V，要求放大到 0.4 V
step: 取 $R=10\ \text{k}\Omega$、$R_f=100\ \text{k}\Omega$，第三级增益 10
step: 需要前两级增益 20，则 $1+2R/R_G=20$，$R_G=2R/19\approx1.05\ \text{k}\Omega$
answer: $R_G$ 取 1 k 电位器，实测调节；单电源供电时把参考端接 $V_{CC}/2$，输出才能双向摆动
```

## 五、自测清单

- [ ] 能说出仪放三级各自承担什么任务
- [ ] 能用 $R_G$ 算出前两级的增益
- [ ] 能解释单电源放大交流信号为什么必须先建虚拟地

```quiz
choice | 反相比例电路增益为 | $R_f/R_1$ ;; $-R_f/R_1$ ;; $1+R_f/R_1$ ;; $-1$ | B | 反相电路增益为负。
blank | 积分电路的反馈元件是 | 电容 ;; capacitor | 输入元件为电阻。
self | 说出虚地在反相电路中的作用 | 反相端电位近似为零，便于直接写电流方程 | 使 $i_1=v_i/R_1$。
```
