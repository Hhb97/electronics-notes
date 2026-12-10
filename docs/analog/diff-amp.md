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

```svg
caption: 差模被放大，共模被抵消
<svg viewBox="17.8 23.8 633.6 251.2" width="633.6" height="251.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="84" font-size="12" fill="var(--muted)" stroke="none">差模输入</text>
<path d="M130 62 L133 57.9 L136 54.1 L139 50.8 L142 48.3 L145 46.6 L148 46 L151 46.4 L154 47.8 L157 50.2 L160 53.3 L163 57.1 L166 61.1 L169 65.2 L172 69.1 L175 72.5 L178 75.2 L181 77.1 L184 77.9 L187 77.8 L190 76.6 L193 74.4 L196 71.4 L199 67.8 L202 63.8 L205 59.7 L208 55.8 L211 52.2 L214 49.3 L217 47.3 L220 46.2 L223 46.1 L226 47.1 L229 49.1 L232 51.9 L235 55.4 L238 59.3" stroke="var(--accent)" stroke-width="1.8"/>
<text x="122" y="66" font-size="11" fill="var(--accent)" stroke="none" text-anchor="end">v1</text>
<path d="M130 98 L133 102.1 L136 105.9 L139 109.2 L142 111.7 L145 113.4 L148 114 L151 113.6 L154 112.2 L157 109.8 L160 106.7 L163 102.9 L166 98.9 L169 94.8 L172 90.9 L175 87.5 L178 84.8 L181 82.9 L184 82.1 L187 82.2 L190 83.4 L193 85.6 L196 88.6 L199 92.2 L202 96.2 L205 100.3 L208 104.2 L211 107.8 L214 110.7 L217 112.7 L220 113.8 L223 113.9 L226 112.9 L229 110.9 L232 108.1 L235 104.6 L238 100.7" stroke="var(--teal)" stroke-width="1.8"/>
<text x="122" y="102" font-size="11" fill="var(--teal)" stroke="none" text-anchor="end">v2</text>
<path d="M250 80 L286 80" stroke="var(--muted)"/>
<path d="M286 80 L280 83.3 L280 76.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="290" y="58" width="110" height="44" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="345" y="84" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">差分对</text>
<path d="M402 80 L438 80" stroke="var(--muted)"/>
<path d="M438 80 L432 83.3 L432 76.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M445 80 L448 73 L451 66.4 L454 60.5 L457 55.7 L460 52.3 L463 50.4 L466 50.1 L469 51.5 L472 54.4 L475 58.8 L478 64.3 L481 70.7 L484 77.6 L487 84.7 L490 91.5 L493 97.6 L496 102.8 L499 106.7 L502 109.2 L505 110 L508 109.2 L511 106.7 L514 102.8 L517 97.6 L520 91.5 L523 84.7 L526 77.6 L529 70.7 L532 64.3 L535 58.8 L538 54.4 L541 51.5 L544 50.1 L547 50.4 L550 52.3 L553 55.7 L556 60.5 L559 66.4 L562 73 L565 80" stroke="var(--accent)" stroke-width="1.8"/>
<text x="575" y="84" font-size="11.5" fill="var(--accent)" stroke="none">按 Ad 放大</text>
<text x="40" y="204" font-size="12" fill="var(--muted)" stroke="none">共模输入</text>
<path d="M130 182 L133 177.9 L136 174.1 L139 170.8 L142 168.3 L145 166.6 L148 166 L151 166.4 L154 167.8 L157 170.2 L160 173.3 L163 177.1 L166 181.1 L169 185.2 L172 189.1 L175 192.5 L178 195.2 L181 197.1 L184 197.9 L187 197.8 L190 196.6 L193 194.4 L196 191.4 L199 187.8 L202 183.8 L205 179.7 L208 175.8 L211 172.2 L214 169.3 L217 167.3 L220 166.2 L223 166.1 L226 167.1 L229 169.1 L232 171.9 L235 175.4 L238 179.3" stroke="var(--accent)" stroke-width="1.8"/>
<text x="122" y="186" font-size="11" fill="var(--accent)" stroke="none" text-anchor="end">v1</text>
<path d="M130 218 L133 213.9 L136 210.1 L139 206.8 L142 204.3 L145 202.6 L148 202 L151 202.4 L154 203.8 L157 206.2 L160 209.3 L163 213.1 L166 217.1 L169 221.2 L172 225.1 L175 228.5 L178 231.2 L181 233.1 L184 233.9 L187 233.8 L190 232.6 L193 230.4 L196 227.4 L199 223.8 L202 219.8 L205 215.7 L208 211.8 L211 208.2 L214 205.3 L217 203.3 L220 202.2 L223 202.1 L226 203.1 L229 205.1 L232 207.9 L235 211.4 L238 215.3" stroke="var(--teal)" stroke-width="1.8"/>
<text x="122" y="222" font-size="11" fill="var(--teal)" stroke="none" text-anchor="end">v2</text>
<path d="M250 200 L286 200" stroke="var(--muted)"/>
<path d="M286 200 L280 203.3 L280 196.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="290" y="178" width="110" height="44" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="345" y="204" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">差分对</text>
<path d="M402 200 L438 200" stroke="var(--muted)"/>
<path d="M438 200 L432 203.3 L432 196.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M445 200 L448 199.3 L451 198.6 L454 198.1 L457 197.6 L460 197.2 L463 197 L466 197 L469 197.1 L472 197.4 L475 197.9 L478 198.4 L481 199.1 L484 199.8 L487 200.5 L490 201.1 L493 201.8 L496 202.3 L499 202.7 L502 202.9 L505 203 L508 202.9 L511 202.7 L514 202.3 L517 201.8 L520 201.1 L523 200.5 L526 199.8 L529 199.1 L532 198.4 L535 197.9 L538 197.4 L541 197.1 L544 197 L547 197 L550 197.2 L553 197.6 L556 198.1 L559 198.6 L562 199.3 L565 200" stroke="var(--teal)" stroke-width="1.8"/>
<text x="575" y="204" font-size="11.5" fill="var(--teal)" stroke="none">几乎被抵消</text>
<text x="330" y="262" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">CMRR = Ad / Ac：尾电流源越接近理想恒流，Ac 越小、CMRR 越高</text>
</svg>
```

差分对真正的本事不是「放大」，而是**只放大两个输入的差**。两端同相同幅的干扰（电源纹波、地噪声、空间耦合进来的工频）属于共模，理想情况下在输出端相互抵消；只有反相的差模信号被放大。

抵消得干不干净，取决于尾电流源有多恒定。共模输入变化时，若尾电流能保持不变，两管电流就无法同向改变，共模增益 $A_c$ 趋近于 0——这就是为什么差分对的尾巴上要挂一个电流源而不是一只普通电阻。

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
