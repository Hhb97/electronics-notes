---
level: 核心
summary: 双极型晶体管的结构、电流放大原理与三种组态，理解 β 与工作区域。
tags: [BJT, 晶体管, 放大]
---

# BJT 晶体管与放大原理

> [!ABSTRACT]
> - BJT 是电流控制电流器件，基极小电流控制集电极大电流。
> - 放大区满足发射结正偏、集电结反偏。
> - 三种组态：共射、共集、共基，特点各不相同。

## 一、结构与电流关系

```svg
caption: NPN 三极管符号与电流方向
<svg viewBox="32.8 50.5 560 240.4" width="560" height="240.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<circle cx="309.3" cy="150" r="49.6" stroke="var(--accent)" fill="none"/>
<path d="M259.7 150 L300 150" stroke="var(--accent)"/>
<path d="M300 122.1 L300 177.9" stroke="var(--accent)" stroke-width="5.6"/>
<path d="M300 136.1 L332.6 101.9" stroke="var(--accent)"/>
<path d="M300 163.9 L332.6 198.1" stroke="var(--accent)"/>
<path d="M332.6 198.1 L332.6 198.1" stroke="var(--accent)"/>
<path d="M332.6 198.1 L332.6 198.1 L332.6 198.1 Z" fill="var(--accent)" stroke="none"/>
<path d="M324.7 186.5 L312.1 180.1 L323.4 172.4 Z" fill="var(--accent)" stroke="none"/>
<path d="M150 150 L260 150" stroke="currentColor"/>
<path d="M150 136 L236 136" stroke="var(--accent)"/>
<path d="M236 136 L229 139.8 L229 132.2 Z" fill="var(--accent)" stroke="none"/>
<text x="196" y="126" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">IB</text>
<text x="140" y="138" font-size="13" fill="currentColor" stroke="none" text-anchor="end">B 基极</text>
<path d="M332.6 101.9 L332.6 70" stroke="var(--teal)"/>
<path d="M332.6 70 L470 70" stroke="var(--teal)"/>
<path d="M332.6 104 L332.6 76" stroke="var(--teal)"/>
<path d="M332.6 76 L336.4 83 L328.7 83 Z" fill="var(--teal)" stroke="none"/>
<text x="350.6" y="92" font-size="12" fill="var(--teal)" stroke="none">IC</text>
<text x="476" y="75" font-size="13" fill="var(--teal)" stroke="none">C 集电极</text>
<path d="M332.6 198.1 L332.6 230" stroke="var(--teal)"/>
<path d="M332.6 230 L470 230" stroke="var(--teal)"/>
<path d="M332.6 196 L332.6 224" stroke="var(--teal)"/>
<path d="M332.6 224 L328.7 217 L336.4 217 Z" fill="var(--teal)" stroke="none"/>
<text x="350.6" y="216" font-size="12" fill="var(--teal)" stroke="none">IE</text>
<text x="476" y="235" font-size="13" fill="var(--teal)" stroke="none">E 发射极</text>
<text x="300" y="278" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">IE = IB + IC，箭头朝外表示 NPN</text>
</svg>
```

```defs
定义 | BJT | 由两个 PN 结组成，分 NPN 与 PNP 两类
定义 | 电流放大系数 | $\beta=I_C/I_B$，典型值几十到几百
注意 | 放大区条件 | 发射结正偏、集电结反偏
注意 | 电流关系 | $I_E=I_C+I_B\approx I_C$
```

```math
label: BJT 电流关系
I_C=\beta I_B,\qquad I_E=(1+\beta)I_B\approx I_C
```

```example
title: 由基极电流求集电极电流
step: 某 NPN 管 $\beta=100$，基极电流 $I_B=20\,\mu\text{A}$
step: 假设工作在放大区
step: $I_C=\beta I_B=100\times20\,\mu\text{A}=2\,\text{mA}$
answer: 集电极电流约 2 mA，发射极电流约 2.02 mA
```

## 二、三种工作区域

```defs
定义 | 截止区 | 发射结反偏，$I_B\approx0$，管子相当于开路
定义 | 放大区 | 发射结正偏、集电结反偏，$I_C=\beta I_B$
定义 | 饱和区 | 两个结都正偏，$I_C$ 不再随 $I_B$ 增加
注意 | 开关应用 | 数字电路中 BJT 工作在截止与饱和，分别对应 0 和 1
```

```math
label: 工作区域判断（硅管）
V_{BE}\approx0.7\text{ V 且 }V_{CE}>V_{CE(sat)}\Rightarrow\text{放大区}
```

```example
title: 判断工作区域
step: 测得 $V_{BE}=0.7$V，$V_{CE}=0.2$V
step: 发射结正偏，说明已导通
step: $V_{CE}$ 很小，接近饱和压降 $V_{CE(sat)}\approx0.3$V
answer: 管子工作在饱和区
```

```svg
caption: 输出特性曲线族：三个区一眼可辨
<svg viewBox="36 18.7 560 270.3" width="560" height="270.3" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M110 230 L500 230" stroke="var(--muted)"/>
<path d="M500 230 L494 233.3 L494 226.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M110 230 L110 42" stroke="var(--muted)"/>
<path d="M110 42 L113.3 48 L106.7 48 Z" fill="var(--muted)" stroke="none"/>
<text x="506" y="235" font-size="12" fill="var(--muted)" stroke="none">VCE</text>
<text x="118" y="44" font-size="12" fill="var(--muted)" stroke="none">IC</text>
<path d="M110 230 L128 212 L140 208 L148 206 L240 205 L360 204 L470 203" stroke="var(--accent)"/>
<text x="476" y="207" font-size="11" fill="var(--accent)" stroke="none">IB1</text>
<path d="M110 230 L132 188 L150 178 L162 176 L250 174 L365 172 L470 170" stroke="var(--accent)"/>
<text x="476" y="174" font-size="11" fill="var(--accent)" stroke="none">IB2</text>
<path d="M110 230 L136 156 L156 142 L172 138 L260 135 L370 132 L470 129" stroke="var(--accent)"/>
<text x="476" y="133" font-size="11" fill="var(--accent)" stroke="none">IB3</text>
<path d="M110 230 L140 118 L162 98 L182 92 L270 88 L375 84 L470 80" stroke="var(--accent)"/>
<text x="476" y="84" font-size="11" fill="var(--accent)" stroke="none">IB4</text>
<path d="M110 230 L470 228" stroke="var(--muted)"/>
<text x="476" y="220" font-size="11" fill="var(--muted)" stroke="none">IB=0</text>
<path d="M110 230 L148 207 L162 177 L172 139 L182 93 L186 72" stroke="var(--muted)" stroke-dasharray="5 4"/>
<text x="140" y="250" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">饱和区</text>
<text x="330" y="250" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">放大区：IC ≈ β·IB，几乎不随 VCE 变</text>
<text x="300" y="219" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">截止区</text>
<text x="300" y="276" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">放大区里曲线近似水平——这就是三极管「恒流」的来源</text>
</svg>
```

这张图把三个区的判据从「记条件」变成了「看位置」：

- **放大区**是中间那片近似水平的区域。曲线水平意味着 $I_C$ 几乎不随 $V_{CE}$ 变，只由 $I_B$ 决定——这正是三极管能当**受控恒流源**用的原因。
- **饱和区**是左边那条虚线以左的陡峭部分。$V_{CE}$ 已经压到很低，再加大 $I_B$ 也抬不动 $I_C$。
- **截止区**是贴着横轴的那条线，$I_B=0$，只剩极小的穿透电流。

数字电路只用最左和最下两块（饱和=导通、截止=断开），模拟放大电路则要想办法把 Q 点稳稳摁在中间那片水平区里。

## 三、三种组态

```defs
定义 | 共射 | 发射极交流接地，电压与电流都放大，输出反相
定义 | 共集 | 集电极交流接地，电压增益接近 1，输入电阻高
定义 | 共基 | 基极交流接地，电流增益接近 1，高频特性好
```

| 组态 | 电压增益 | 电流增益 | 输入电阻 | 相位 |
| --- | --- | --- | --- | --- |
| 共射 | 大 | 大 | 中 | 反相 |
| 共集 | ≈1 | 大 | 高 | 同相 |
| 共基 | 大 | ≈1 | 低 | 同相 |

> [!TIP] 记住共集电极的用途
> 共集电路也叫射极输出器，电压增益接近 1 但带负载能力强，常用作缓冲级。

## 四、β 的离散与温度漂移

教材上 $\beta$ 是个常数，实际同一型号的管子 $\beta$ 可以差三倍，温度升高还会再变大。这意味着「靠固定基极电流定 Q 点」在工程上不可靠，也是后面必须学分压偏置的原因。

```defs
注意 | β 的离散性 | 同批号 9013 的 $\beta$ 常在 60～300 之间，设计时按最小值算增益、按最大值算饱和
性质 | 温度对 β 的影响 | 温度每升 1 ℃，$\beta$ 约增大 0.5%～1%
性质 | 集电极功耗限制 | $P_{CM}=I_CV_{CE}$，超过就过热，这是一条与「放大区」并列的硬约束
```

```math
label: β 变化带来的电流变化
I_C=\beta I_B\quad\Rightarrow\quad \frac{\Delta I_C}{I_C}\approx\frac{\Delta\beta}{\beta}
```

```example
title: 同一基极电流下的电流分散
step: 固定 $I_B=20\ \mu\text{A}$，管子的 $\beta$ 在 50～150 之间
step: $\beta=50$ 时 $I_C=1\ \text{mA}$；$\beta=150$ 时 $I_C=3\ \text{mA}$
step: 若 $R_C=3\ \text{k}\Omega$、$V_{CC}=12\ \text{V}$，则 $V_{CE}$ 从 9 V 变到 3 V
answer: 同一个电路，Q 点可以在放大区上下跑很远，所以固定偏流只能用于对 Q 点不敏感的地方
```

## 五、自测清单

- [ ] 能说出 β 离散和温度漂移分别通过什么路径影响 Q 点
- [ ] 能估算 $I_B$ 固定时 $I_C$ 的分散范围
- [ ] 能写出集电极功耗限制条件并判断管子是否过载

```quiz
choice | BJT 工作在放大区的条件是 | 两结都正偏 ;; 发射结正偏、集电结反偏 ;; 两结都反偏 ;; 发射结反偏 | B | 这是放大区的偏置条件。
blank | 电流放大系数 $\beta=$ | $I_C/I_B$ ;; Ic/Ib | 集电极电流与基极电流之比。
self | 说出共集电极电路的主要特点 | 电压增益接近 1、输入电阻高、输出电阻低、同相 | 常用作缓冲级。
```
