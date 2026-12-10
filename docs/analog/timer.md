---
level: 核心
summary: 555 内部三个 5 kΩ 电阻与两个比较器怎么工作，单稳态与多谐振荡的定时公式怎么用。
tags: [555, 定时器, 单稳态, 多谐振荡]
---

# 555 定时器与波形产生

> [!ABSTRACT]
> - 555 的核心是三个等值电阻分压出 $1/3V_{CC}$ 与 $2/3V_{CC}$ 两个阈值。
> - 单稳态输出一个宽度为 $1.1RC$ 的脉冲。
> - 多谐振荡没有稳态，周期由两只电阻和一只电容决定。
> - 定时精度取决于外接 $R$、$C$，与电源电压无关，这是它比 RC 充电电路可靠的原因。

```svg
caption: 555 内部结构与外部定时元件
<svg viewBox="43.7 0.4 560 280.6" width="560" height="280.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M120 40 L120 58" stroke="currentColor"/>
<text x="132" y="45" font-size="12" fill="var(--muted)" stroke="none">V_CC</text>
<rect x="112" y="60" width="16" height="32" stroke="var(--accent)" fill="var(--surface)"/>
<text x="102" y="80" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">5k</text>
<rect x="112" y="100" width="16" height="32" stroke="var(--accent)" fill="var(--surface)"/>
<text x="102" y="120" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">5k</text>
<rect x="112" y="140" width="16" height="32" stroke="var(--accent)" fill="var(--surface)"/>
<text x="102" y="160" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">5k</text>
<path d="M120 172 L120 186" stroke="currentColor"/>
<path d="M120 186 L120 195" stroke="var(--muted)"/>
<path d="M107 195 L133 195" stroke="var(--muted)"/>
<path d="M112 201 L128 201" stroke="var(--muted)"/>
<path d="M117 207 L123 207" stroke="var(--muted)"/>
<path d="M128 92 L176 92 L176 84 L206 84" stroke="var(--muted)"/>
<text x="170" y="76" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">2/3 Vcc</text>
<path d="M128 132 L176 132 L176 144 L206 144" stroke="var(--muted)"/>
<text x="170" y="156" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">1/3 Vcc</text>
<rect x="210" y="64" width="116" height="40" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="268" y="88.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">上比较器</text>
<rect x="210" y="124" width="116" height="40" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="268" y="148.5" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle">下比较器</text>
<path d="M266 26 L266 60" stroke="currentColor"/>
<path d="M266 60 L262.7 54 L269.3 54 Z" fill="currentColor" stroke="none"/>
<text x="276" y="30" font-size="11" fill="var(--muted)" stroke="none">TH (6)</text>
<path d="M266 204 L266 168" stroke="currentColor"/>
<path d="M266 168 L269.3 174 L262.7 174 Z" fill="currentColor" stroke="none"/>
<text x="276" y="202" font-size="11" fill="var(--muted)" stroke="none">TR (2)</text>
<rect x="376" y="84" width="92" height="60" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="422" y="118.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">RS 触发器</text>
<path d="M330 84 L372 96" stroke="currentColor"/>
<path d="M372 96 L365.3 97.5 L367.1 91.2 Z" fill="currentColor" stroke="none"/>
<path d="M330 144 L372 132" stroke="currentColor"/>
<path d="M372 132 L367.1 136.8 L365.3 130.5 Z" fill="currentColor" stroke="none"/>
<rect x="504" y="92" width="66" height="44" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="537" y="118.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">输出</text>
<path d="M472 114 L500 114" stroke="currentColor"/>
<path d="M500 114 L494 117.3 L494 110.7 Z" fill="currentColor" stroke="none"/>
<text x="510" y="84" font-size="10.5" fill="var(--muted)" stroke="none">OUT (3)</text>
<rect x="376" y="176" width="92" height="44" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="422" y="202.5" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">放电管</text>
<path d="M422 146 L422 172" stroke="var(--muted)"/>
<path d="M422 172 L418.7 166 L425.3 166 Z" fill="var(--muted)" stroke="none"/>
<path d="M472 198 L504 198" stroke="currentColor"/>
<path d="M504 198 L498 201.3 L498 194.7 Z" fill="currentColor" stroke="none"/>
<text x="508" y="202" font-size="10.5" fill="var(--muted)" stroke="none">DIS (7)</text>
<text x="120" y="268" font-size="12" fill="var(--muted)" stroke="none">三只 5 k 电阻分压出两个阈值，比较器去置位、复位 RS 触发器</text>
</svg>
```

## 一、内部结构决定一切

555 里没有运算放大器，只有分压器、两个比较器、一个 RS 触发器和一个放电管。理解这四件东西的位置，外部怎么接就都能推出来。

```defs
定义 | 分压器 | 三只 5 kΩ 电阻把 $V_{CC}$ 分成 $1/3$ 与 $2/3$ 两个参考电压，这也是「555」名字的来历
定义 | 比较器 | 上比较器接 $2/3V_{CC}$（阈值 TH），下比较器接 $1/3V_{CC}$（触发 TR）
定义 | RS 触发器 | 上比较器输出置 0，下比较器输出置 1，输出端就是引脚 3
定义 | 放电管 | 输出为低时导通，把引脚 7 拉到地，用来给电容放电
```

```math
label: 两个阈值的来源
V_{TH}=\frac{2}{3}V_{CC},\qquad V_{TR}=\frac{1}{3}V_{CC}
```

```example
title: 为什么阈值是 2/3 和 1/3
step: 三只 5 k 串联，总电阻 15 k
step: 上比较器取上面两只电阻之间：$V_{CC}\times10/15=2/3V_{CC}$
step: 下比较器取下面两只之间：$V_{CC}\times5/15=1/3V_{CC}$
answer: 两个阈值都按比例取，所以定时时间与电源电压无关，5 V 与 15 V 供电的延时一样
```

## 二、单稳态：来一个触发，出一个脉冲

把引脚 2 拉低一下就触发，输出变高，电容开始通过 $R$ 充电；充到 $2/3V_{CC}$ 时输出翻回低电平，放电管把电容放空。

```defs
方法 | 接法 | $R$ 接 $V_{CC}$ 与引脚 7、$C$ 接引脚 6 与地，引脚 2 接触发信号
方法 | 定时 | $t_w=1.1RC$，从触发沿算起
注意 | 触发宽度 | 触发脉冲必须短于 $t_w$，否则输出会被重复拉长
```

```math
label: 单稳态脉宽
t_w=1.1RC
```

```example
title: 做一个 1 秒的单稳态
step: 取 $C=10\ \mu\text{F}$，需要 $t_w=1\ \text{s}$
step: $R=t_w/(1.1C)=1/(1.1\times10^{-5})\approx91\ \text{k}\Omega$
step: 电解电容容差常达 20%，实测再微调 $R$
answer: $R$ 用 100 k 电位器串联 68 k，实际调到 1 s；要求精度高就换钽电容或改用计数器分频
```

## 三、多谐振荡：自己给自己触发

```svg
caption: 电容在两条阈值线之间来回，输出跟着翻转
<svg viewBox="16.6 33.6 560 269.4" width="560" height="269.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<text x="40" y="90" font-size="12" fill="var(--muted)" stroke="none">电容电压</text>
<text x="40" y="220" font-size="12" fill="var(--muted)" stroke="none">输出</text>
<path d="M130 52 L505 52" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="511" y="56" font-size="11" fill="var(--accent)" stroke="none">2/3 Vcc</text>
<path d="M130 108 L505 108" stroke="var(--muted)" stroke-dasharray="4 4"/>
<text x="511" y="112" font-size="11" fill="var(--teal)" stroke="none">1/3 Vcc</text>
<path d="M130 108 L133 103.4 L136 99.1 L139 95.2 L142 91.6 L145 88.3 L148 85.3 L151 82.5 L154 80 L157 77.7 L160 75.5 L163 73.6 L166 71.8 L169 70.2 L172 68.6 L175 67.3 L178 66 L181 64.8 L184 63.8 L187 62.8 L190 61.9 L193 61.1 L196 60.3 L199 59.6 L202 59 L205 58.4 L208 57.9 L211 57.4 L214 56.9 L217 56.5 L220 56.2 L220 52 L223 60.1 L226 67 L229 72.9 L232 78 L235 82.3 L238 86 L241 89.2 L244 91.9 L247 94.2 L250 96.2 L253 97.9 L256 99.4 L259 100.6 L262 101.7 L265 102.6 L268 103.4 L270 108 L273 103.4 L276 99.1 L279 95.2 L282 91.6 L285 88.3 L288 85.3 L291 82.5 L294 80 L297 77.7 L300 75.5 L303 73.6 L306 71.8 L309 70.2 L312 68.6 L315 67.3 L318 66 L321 64.8 L324 63.8 L327 62.8 L330 61.9 L333 61.1 L336 60.3 L339 59.6 L342 59 L345 58.4 L348 57.9 L351 57.4 L354 56.9 L357 56.5 L360 56.2 L360 52 L363 60.1 L366 67 L369 72.9 L372 78 L375 82.3 L378 86 L381 89.2 L384 91.9 L387 94.2 L390 96.2 L393 97.9 L396 99.4 L399 100.6 L402 101.7 L405 102.6 L408 103.4 L410 108 L413 103.4 L416 99.1 L419 95.2 L422 91.6 L425 88.3 L428 85.3 L431 82.5 L434 80 L437 77.7 L440 75.5 L443 73.6 L446 71.8 L449 70.2 L452 68.6 L455 67.3 L458 66 L461 64.8 L464 63.8 L467 62.8 L470 61.9 L473 61.1 L476 60.3 L479 59.6 L482 59 L485 58.4 L488 57.9 L491 57.4 L494 56.9 L497 56.5 L500 56.2" stroke="var(--accent)" stroke-width="2.2"/>
<path d="M130 190 L220 190 L220 240 L270 240 L270 190 L360 190 L360 240 L410 240 L410 190 L500 190" stroke="var(--teal)" stroke-width="2.2"/>
<text x="506" y="194" font-size="11" fill="var(--teal)" stroke="none">高电平</text>
<text x="506" y="244" font-size="11" fill="var(--muted)" stroke="none">低电平</text>
<text x="300" y="290" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">充电要经过 R1+R2，放电只经过 R2——所以占空比天生大于 50%</text>
</svg>
```

整个过程就是电容在 **1/3 Vcc 和 2/3 Vcc 两条线之间来回**：充到 2/3 触发上比较器，输出翻低、放电管导通；放到 1/3 触发下比较器，输出翻高、重新充电。没有外部触发，它自己循环。

注意充放电路径不一样：**充电要经过 R1+R2，放电只经过 R2**。所以高电平时间总是比低电平长，占空比天然大于 50%，想做到正好 50% 必须另加二极管旁路充电路径。

把单稳态的输出经 $R_2$ 反馈到触发端，再把放电端接到 $RC$ 节点，电路就自己循环：充电到 $2/3$ 翻转、放电到 $1/3$ 再翻转。

```defs
方法 | 充电路径 | 经 $R_1+R_2$ 给 $C$ 充电，时间常数 $(R_1+R_2)C$
方法 | 放电路径 | 经 $R_2$ 放电，时间常数 $R_2C$
注意 | 占空比不可调 | 普通接法占空比总大于 50%，要得到 50% 需在引脚 7 串二极管或改用 CMOS 型
```

```math
label: 周期与占空比
T\approx0.7(R_1+2R_2)C,\qquad
D=\frac{R_1+R_2}{R_1+2R_2}
```

```example
title: 1 kHz 方波怎么配
step: 目标 $T=1\ \text{ms}$，取 $C=10\ \text{nF}$
step: 需要 $R_1+2R_2=1\ \text{ms}/(0.7\times10\ \text{nF})=143\ \text{k}\Omega$
step: 取 $R_2=62\ \text{k}\Omega$、$R_1=20\ \text{k}\Omega$，则 $D=(20+62)/(20+124)\approx57\%$
answer: 频率约 1 kHz、占空比 57%；若需精确 50%，取 $R_1=0$、在引脚 7 串一只二极管让充放电都走 $R_2$
```

> [!CAUTION] 引脚 5 别悬空忘了旁路
> 引脚 5 是控制电压端，直接连着内部 $2/3V_{CC}$ 节点。不接 0.01 µF 旁路电容时，电源上的毛刺会直接改变阈值，表现为频率抖动。

## 四、实际使用中的四个坑

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 频率比算出来高 | 电解电容实际容量偏小、漏电大 | 换薄膜或钽电容，或按实测标定 |
| 上电瞬间误触发 | 电源上升沿耦合到触发端 | 触发端加 10 k 上拉，必要时加 RC 延时 |
| 输出带不动负载 | 双极型 555 输出只有 200 mA 且摆幅小 | 外加三极管或换 CMOS 型 7555 |
| 频率随温度漂 | $R$、$C$ 的温度系数 | 用金属膜电阻、C0G 电容 |

## 五、自测清单

- [ ] 能画出 555 内部框图并标出两个阈值来自哪两只电阻
- [ ] 能用 $1.1RC$ 和 $0.7(R_1+2R_2)C$ 算出脉宽与周期
- [ ] 能解释为什么定时时间与电源电压无关
- [ ] 能说出引脚 5 为什么必须加旁路电容

```quiz
choice | 555 单稳态电路的输出脉宽由什么决定 | 电源电压 ;; 触发脉冲宽度 ;; 外接 $R$ 与 $C$ ;; 负载大小 | C | $t_w=1.1RC$，与电源电压无关。
blank | 555 内部三只分压电阻的阻值是 | 5kΩ ;; 5k ;; 5 kΩ | 三只 5 kΩ 串联分压，故得名 555。
choice | 普通 555 多谐振荡的占空比 | 恒为 50% ;; 总大于 50% ;; 总小于 50% ;; 可任意调到 0 | B | 充电经 $R_1+R_2$、放电只经 $R_2$，充电总比放电慢。
self | 说明 555 定时时间为什么与电源电压无关 | 两个阈值都取 $V_{CC}$ 的固定比例（1/3 与 2/3），充电到该比例所需时间只由 $RC$ 决定，$V_{CC}$ 在等式两边约掉 | 比例触发是核心。
```
