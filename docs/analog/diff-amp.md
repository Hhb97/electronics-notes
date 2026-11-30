---
level: 核心
summary: 差分对如何抑制零点漂移，长尾电流源如何提高共模抑制比，单端与双端输出差在哪。
tags: [差分放大, 共模抑制, 电流源, 运放内部]
---

# 差分放大与电流源偏置

> [!ABSTRACT]
> - 差分放大的意义：放大两输入之差，同时压掉两者共同的漂移。
> - 差模增益靠跨导，共模增益靠尾电阻，共模抑制比就是两者之比。
> - 尾电阻换成恒流源，共模抑制比立刻提高一到两个数量级。
> - 运放的第一级几乎都是差分对，这是「虚短虚断」能成立的结构基础。

```svg
caption: 长尾差分对：两管共用一个尾电流源，左右对称
<svg viewBox="4.2 48.8 560 269.2" width="560" height="269.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M221 88 L441 88" stroke="currentColor"/>
<path d="M221 88 L221 95" stroke="currentColor"/>
<path d="M441 88 L441 95" stroke="currentColor"/>
<text x="451" y="93" font-size="12" fill="var(--muted)" stroke="none">V_CC</text>
<rect x="213" y="95" width="16" height="40" stroke="var(--accent)" fill="var(--surface)"/>
<rect x="433" y="95" width="16" height="40" stroke="var(--accent)" fill="var(--surface)"/>
<text x="236" y="118" font-size="11.5" fill="var(--accent)" stroke="none">R_C</text>
<text x="456" y="118" font-size="11.5" fill="var(--accent)" stroke="none">R_C</text>
<circle cx="206" cy="165" r="32" stroke="var(--accent)" fill="none"/>
<path d="M174 165 L200 165" stroke="var(--accent)"/>
<path d="M200 147 L200 183" stroke="var(--accent)" stroke-width="3.6"/>
<path d="M200 156 L221 134" stroke="var(--accent)"/>
<path d="M200 174 L221 196" stroke="var(--accent)"/>
<path d="M221 196 L221 196" stroke="var(--accent)"/>
<path d="M221 196 L221 196 L221 196 Z" fill="var(--accent)" stroke="none"/>
<path d="M216 188.5 L207.8 184.4 L215.1 179.5 Z" fill="var(--accent)" stroke="none"/>
<circle cx="426" cy="165" r="32" stroke="var(--accent)" fill="none"/>
<path d="M394 165 L420 165" stroke="var(--accent)"/>
<path d="M420 147 L420 183" stroke="var(--accent)" stroke-width="3.6"/>
<path d="M420 156 L441 134" stroke="var(--accent)"/>
<path d="M420 174 L441 196" stroke="var(--accent)"/>
<path d="M441 196 L441 196" stroke="var(--accent)"/>
<path d="M441 196 L441 196 L441 196 Z" fill="var(--accent)" stroke="none"/>
<path d="M436 188.5 L427.8 184.4 L435.1 179.5 Z" fill="var(--accent)" stroke="none"/>
<path d="M48 165 L170 165" stroke="var(--teal)"/>
<path d="M170 165 L163 168.8 L163 161.2 Z" fill="var(--teal)" stroke="none"/>
<text x="52" y="154" font-size="12" fill="var(--teal)" stroke="none">v_i1</text>
<path d="M522 165 L400 165" stroke="var(--teal)"/>
<path d="M400 165 L407 161.2 L407 168.8 Z" fill="var(--teal)" stroke="none"/>
<text x="468" y="154" font-size="12" fill="var(--teal)" stroke="none">v_i2</text>
<path d="M221 196 L221 222 L441 222 L441 196" stroke="currentColor"/>
<circle cx="221" cy="196" r="3.4" fill="currentColor" stroke="none"/>
<circle cx="441" cy="196" r="3.4" fill="currentColor" stroke="none"/>
<circle cx="331" cy="222" r="3.4" fill="currentColor" stroke="none"/>
<circle cx="331" cy="243" r="18" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M331 259 L331 231" stroke="var(--teal)"/>
<path d="M331 231 L334.9 238 L327.1 238 Z" fill="var(--teal)" stroke="none"/>
<path d="M331 222 L331 225" stroke="currentColor"/>
<path d="M331 261 L331 270" stroke="var(--muted)"/>
<path d="M318 270 L344 270" stroke="var(--muted)"/>
<path d="M323 276 L339 276" stroke="var(--muted)"/>
<path d="M328 282 L334 282" stroke="var(--muted)"/>
<text x="354" y="248" font-size="12" fill="var(--teal)" stroke="none">I_EE</text>
<text x="246" y="120" font-size="10" fill="var(--muted)" stroke="none"></text>
<text x="48" y="305" font-size="12" fill="var(--muted)" stroke="none">两管对称，尾电流各分一半；输出取两集电极之差，共模部分抵消</text>
</svg>
```

## 一、为什么非要用差分

单管共射电路把工作点直接耦合到下一级时，温度一变 Q 点就动，输出跟着慢慢漂——这叫零点漂移。漂移和信号混在一起，后级无法区分。

差分的办法很直接：把两路一样的电路放在一起，信号**反着加**，漂移**同着加**，输出取差值。同向的部分被减掉，反向的部分被加倍。

```defs
定义 | 差模信号 | $v_{id}=v_{i1}-v_{i2}$，两输入反相变化的那部分，是要放大的信号
定义 | 共模信号 | $v_{ic}=(v_{i1}+v_{i2})/2$，两输入同相变化的那部分，是干扰和漂移
方法 | 分解 | 任意输入都能拆成 $v_{i1}=v_{ic}+v_{id}/2$、$v_{i2}=v_{ic}-v_{id}/2$
注意 | 电路必须对称 | 两管、两电阻不一致时，共模会被「转成」差模，抑制能力大打折扣
```

```math
label: 差模与共模的分解
v_{i1}=v_{ic}+\frac{v_{id}}{2},\qquad v_{i2}=v_{ic}-\frac{v_{id}}{2}
```

## 二、静态工作点与增益

两管完全对称，尾电流 $I_{EE}$ 被平分，所以每管各走一半。这一点决定了后面所有公式。

```math
label: 静态与动态
I_{CQ1}=I_{CQ2}=\frac{I_{EE}}{2},\qquad
A_{vd}=-\frac{\beta R_C}{r_{be}}\ (\text{双端输出}),\qquad
A_{vd}=-\frac{\beta R_C}{2r_{be}}\ (\text{单端输出})
```

```example
title: 长尾对的差模增益
step: 条件：$I_{EE}=2\ \text{mA}$，$R_C=5\ \text{k}\Omega$，$\beta=100$，$r_{be}=1.5\ \text{k}\Omega$
step: 每管 $I_{CQ}=1\ \text{mA}$，$V_{CE}=V_{CC}-1\ \text{mA}\times5\ \text{k}-V_E$
step: 双端输出：$A_{vd}=-100\times5/1.5\approx-333$
step: 单端输出：取一半，约 $-167$
answer: 双端输出比单端大一倍，代价是要用两个集电极取差，后级必须是差分输入
```

> [!TIP] 为什么尾电阻越大越好
> 共模电压变化时，尾电阻上的电流也变，集电极电流跟着变，共模就被放大了。$R_E$ 越大，这个电流变化越小，共模增益越低。

## 三、共模抑制比与电流源

共模增益近似为 $-R_C/(2R_{EE})$。要压低它，就把 $R_{EE}$ 做大；而「大电阻 + 大压降」在集成电路里只能用恒流源实现。

```defs
定义 | 共模抑制比 | $K_{CMR}=|A_{vd}/A_{vc}|$，常用分贝表示 $20\lg K_{CMR}$
方法 | 电流源偏置 | 用电流镜产生 $I_{EE}$，其交流等效电阻可达几百 $k\Omega$，等效于极大的 $R_{EE}$
方法 | 电流镜比例 | 输出电流按两管 $W/L$ 之比复制参考电流，版图上改尺寸就能改偏置
```

```math
label: 共模增益与抑制比
A_{vc}\approx-\frac{R_C}{2R_{EE}},\qquad
K_{CMR}=\left|\frac{A_{vd}}{A_{vc}}\right|\approx\frac{2\beta R_{EE}}{r_{be}}
```

```example
title: 尾电阻换成电流源能提高多少
step: 原电路 $R_{EE}=10\ \text{k}\Omega$，$\beta=100$，$r_{be}=1.5\ \text{k}\Omega$
step: $K_{CMR}\approx2\times100\times10/1.5\approx1333$，约 62 dB
step: 换成等效 $R_{EE}=1\ \text{M}\Omega$ 的电流源
answer: $K_{CMR}$ 提到约 $1.3\times10^5$，约 102 dB，提高了 40 dB；这就是运放内部第一级一定要用电流源的原因
```

> [!CAUTION] 别忽略失配
> 上面的数字只在完全对称时成立。实际两管 $V_{BE}$ 差 1 mV，就等效出约 1 mV 的输入失调，直流放大时会直接变成输出误差。所以仪放前面常要调零。

## 四、四种接法与电路里的位置

| 输入方式 | 输出方式 | 增益 | 典型用途 |
| --- | --- | --- | --- |
| 双端输入 | 双端输出 | $-\beta R_C/r_{be}$ | 运放输入级 |
| 双端输入 | 单端输出 | 一半 | 单端转差分 |
| 单端输入 | 双端输出 | $-\beta R_C/r_{be}$ | 单端信号转差分驱动 |
| 单端输入 | 单端输出 | 一半，且含共模 | 一般不用 |

差分对往下接一级电流源负载、再经射极跟随器缓冲，就是运放输入级的标准结构；第二级共射提供主增益，第三级互补输出级负责驱动。看懂这一条链，运放内部框图就不再是黑箱。

## 五、自测清单

- [ ] 能把任意两路输入拆成差模与共模，并说明各自被放大多少
- [ ] 能算出双端与单端输出的差模增益，解释两者为什么差一倍
- [ ] 能说明尾电阻（或电流源）与共模抑制比的定量关系

```quiz
choice | 差分放大电路抑制零点漂移靠的是 | 两管参数尽量大 ;; 放大差模、抑制共模 ;; 提高电源电压 ;; 加大集电极电阻 | B | 漂移以共模形式出现，被共模抑制比压掉。
choice | 把长尾对的尾电阻换成恒流源，主要改善 | 差模增益 ;; 输入电阻 ;; 共模抑制比 ;; 输出电压范围 | C | 恒流源交流等效电阻极大，共模增益被压低。
blank | 若尾电流 $I_{EE}=2$ mA，则每个管子的静态集电极电流为 | 1mA ;; 1 mA ;; 1毫安 | 对称时两管平分尾电流。
self | 说出双端输出与单端输出差模增益差一倍的原因 | 双端输出取两集电极之差，一边升一边降，差值是一边的两倍；单端只取一边，故为其一半 | 关键在「取差」。
```
