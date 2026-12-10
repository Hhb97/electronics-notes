---
level: 进阶
summary: 从耦合电容与结电容出发看三个频段，学会读波特图、算上限频率、用相位裕度判断稳定性。
tags: [频率响应, 波特图, 相位裕度, 稳定性]
---

# 频率响应与稳定性

> [!ABSTRACT]
> - 低频掉是因为耦合电容，高频掉是因为结电容和密勒倍增。
> - 中频段才是教材里那些增益公式成立的区间。
> - 每级一个极点，级数越多上限频率越低，这是多级放大器最贵的代价。
> - 负反馈电路的稳定性看环路增益的相位裕度，不看单级增益。

```svg
caption: 单级共射的幅频与相频特性：中频平坦，两端各有一个极点
<svg viewBox="27.6 25.1 560 293.9" width="560" height="293.9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M70 44 L70 258" stroke="var(--muted)"/>
<path d="M70 258 L560 258" stroke="var(--muted)"/>
<text x="62" y="48" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="end">|A|</text>
<text x="62" y="206" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="end">φ</text>
<text x="566" y="263" font-size="11.5" fill="var(--muted)" stroke="none">f</text>
<path d="M70 74 L310 74 L520 146" stroke="var(--accent)" stroke-width="2.4"/>
<path d="M70 208 L310 208 L520 248" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M310 74 L310 258" stroke="var(--muted)" stroke-dasharray="4 4"/>
<circle cx="310" cy="74" r="3.4" fill="var(--accent)" stroke="none"/>
<text x="310" y="276" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">f_H</text>
<text x="76" y="60" font-size="11" fill="var(--muted)" stroke="none">中频增益</text>
<text x="330" y="150" font-size="11.5" fill="var(--accent)" stroke="none">-20 dB / 十倍频</text>
<text x="516" y="244" font-size="11" fill="var(--teal)" stroke="none" text-anchor="end">-90°</text>
<text x="70" y="306" font-size="12" fill="var(--muted)" stroke="none">过 f_H 后增益按 -20 dB/十倍频 下降，相位同时向 -90° 过渡</text>
</svg>
```

## 一、三个频段与两个电容

同一个放大电路，低频、中频、高频下表现完全不同，原因只有一个：哪个电容在起作用。

```defs
性质 | 低频段 | 耦合电容与旁路电容容抗变大，信号被分掉一部分，增益随频率下降
性质 | 中频段 | 耦合电容视为短路、结电容视为开路，增益是常数，这就是 $A_v$ 的适用区间
性质 | 高频段 | 结电容与负载电容开始分流，增益随频率下降，最终被电容短路
定义 | 密勒效应 | 跨接在输入输出之间的 $C_{bc}$ 等效到输入端放大 $1+|A_v|$ 倍
```

```math
label: 三个关键量
f_L=\frac{1}{2\pi R C_{\text{couple}}},\qquad
C_M=C_{bc}(1+|A_v|),\qquad
f_H=\frac{1}{2\pi R' C_M}
```

## 二、波特图怎么读

波特图把乘法变成加法：每级贡献 $-20\,\text{dB}/$十倍频，级联就把斜率叠起来。看三个位置就够了——中频增益、$-3\,\text{dB}$ 点、斜率变化处。

```defs
方法 | 找主极点 | 最低的那个极点决定上限频率，其余极点靠近时才需要修正
方法 | 估算带宽 | 单极点系统 $GBW=|A_{v,\text{mid}}|\cdot f_H$，闭环时用它算带宽
注意 | 每十倍频 20 dB | 一个极点之后斜率变 $-20$，两个极点变 $-40$，相位同时往 $-90^\circ$ 靠
```

```example
title: 单级共射的上限频率
step: 中频增益 $A_v=-100$，$C_{bc}=4\ \text{pF}$，等效源电阻 $R'=2\ \text{k}\Omega$
step: 密勒电容 $C_M=4\ \text{pF}\times(1+100)\approx404\ \text{pF}$
step: $f_H=1/(2\pi\times2\ \text{k}\times404\ \text{p})=197\ \text{kHz}$
answer: 增益降一半时带宽不到 200 kHz，$GBW\approx20\ \text{MHz}$；把增益降到 10，带宽就能提到约 2 MHz
```

> [!TIP] 为什么射极跟随器带宽宽
> 共集电极组态电压增益接近 1，密勒倍增因子 $1+|A_v|\approx2$，几乎没有密勒效应，所以它常被放在高频信号链的输入端。

## 三、多级级联的代价

每级都有自己的上限频率，级联后总的上限频率比最慢的那一级还要低。

```math
label: n 级相同放大器级联
\frac{1}{f_H}\approx\sqrt{\frac{1}{f_{H1}^2}+\frac{1}{f_{H2}^2}+\cdots},\qquad
n\ \text{级相同时}\ f_H\approx f_{H1}\sqrt{2^{1/n}-1}
```

```example
title: 三级级联还剩多少带宽
step: 每级 $f_H=200\ \text{kHz}$，级联三级
step: $n=3$ 时系数 $\sqrt{2^{1/3}-1}=\sqrt{0.26}\approx0.51$
step: $f_H\approx200\times0.51\approx102\ \text{kHz}$
answer: 三级总增益是单级的三次方，带宽却只剩一半；这就是「增益越高越难做宽」的定量说法
```

```svg
caption: 级数越多，增益越高而带宽越窄
<svg viewBox="14.3 14.2 560 280.8" width="560" height="280.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M90 220 L490 220" stroke="var(--muted)"/>
<path d="M490 220 L484 223.3 L484 216.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M90 220 L90 45" stroke="var(--muted)"/>
<path d="M90 45 L93.3 51 L86.7 51 Z" fill="var(--muted)" stroke="none"/>
<text x="496" y="225" font-size="12" fill="var(--muted)" stroke="none">f</text>
<text x="98" y="40" font-size="12" fill="var(--muted)" stroke="none">增益</text>
<path d="M90 170 L320 170 L348 176 L360 186 L392 204 L430 218" stroke="var(--accent)" stroke-width="2"/>
<text x="100" y="164" font-size="11" fill="var(--accent)" stroke="none">1 级</text>
<path d="M360 186 L360 220" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M90 120 L250 120 L278 126 L290 136 L330 166 L380 198 L420 218" stroke="var(--accent)" stroke-width="2"/>
<text x="100" y="114" font-size="11" fill="var(--accent)" stroke="none">2 级</text>
<path d="M290 136 L290 220" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M90 70 L210 70 L238 76 L250 86 L295 128 L345 172 L395 210" stroke="var(--accent)" stroke-width="2"/>
<text x="100" y="64" font-size="11" fill="var(--accent)" stroke="none">3 级</text>
<path d="M250 86 L250 220" stroke="var(--muted)" stroke-dasharray="3 3"/>
<text x="360" y="238" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">fH1</text>
<text x="290" y="238" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">fH2</text>
<text x="250" y="254" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">fH3</text>
<text x="280" y="282" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">增益按次方往上涨，带宽却一路缩窄——这就是「增益越高越难做宽」</text>
</svg>
```

系数 $\sqrt{2^{1/n}-1}$ 永远小于 1，所以级联只会让 $f_H$ **往左挪**，绝不会变宽。原因不难理解：每一级在自己的 $f_{H1}$ 处都已经掉了 3 dB，三级叠起来就是 9 dB，想让总衰减回到 3 dB，只能把考察频率往更低处挪。

这也是增益带宽积在多级电路上的体现——想要又高又宽，只能换更快的器件，或者改用带负反馈的宽带结构。

## 四、相位裕度与补偿

负反馈把输出送回输入端，如果某一频率上附加相移到了 $180^\circ$，负反馈就变成正反馈，电路自激。判断依据是环路增益为 1 时还剩下多少相位余量。

```defs
定义 | 相位裕度 | 在 $|AF|=1$ 的频率上，相移距 $-180^\circ$ 还差多少度
方法 | 判据 | 相位裕度大于 $45^\circ$ 才算稳定，$60^\circ$ 以上瞬态才不振荡
方法 | 主极点补偿 | 人为加一个大电容把第一个极点压低，让增益先降到 1 再谈相位
注意 | 容性负载 | 输出接长线或大电容会把第二个极点拉低，是运放振荡最常见的外因
```

```math
label: 二阶系统的相位裕度与超调
PM=180^\circ-\left|\angle A(j\omega_c)F\right|,\qquad
PM\approx60^\circ\ \Rightarrow\ \text{超调约 }10\%
```

> [!CAUTION] 只看幅频不够
> 幅频曲线看着很平，相位可能已经贴到 $-180^\circ$。判断稳定性一定要看环路增益的完整波特图，而不是开环增益。

## 五、自测清单

- [ ] 能说出低频与高频下降各由哪个电容主导
- [ ] 能用密勒公式算出等效输入电容，并估算 $f_H$
- [ ] 能解释为什么多级级联后带宽比最慢一级还低
- [ ] 能说明相位裕度小于 $45^\circ$ 时电路会发生什么

```quiz
choice | 共射放大电路高频增益下降的主要原因是 | 耦合电容容抗变大 ;; 结电容与密勒电容分流 ;; 电源电压下降 ;; 静态工作点漂移 | B | 高频时耦合电容已近似短路，限制来自结电容。
blank | 相位裕度一般要求大于 | 45° ;; 45度 ;; 45 | 太小会振铃甚至自激，工程上常留 60°。
choice | 三级相同放大器级联，总上限频率与单级相比 | 提高约三倍 ;; 基本不变 ;; 下降到约一半 ;; 下降为三分之一 | C | 极点叠加，$n=3$ 时系数约 0.51。
self | 说出密勒效应把哪个电容放大了，放大多少倍 | $C_{bc}$ 等效到输入端放大 $1+|A_v|$ 倍，因为输入输出反相，电容两端电压是输入电压的 $1+|A_v|$ 倍 | 反相是关键。
```
