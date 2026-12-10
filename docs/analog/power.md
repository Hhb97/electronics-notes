---
level: 进阶
summary: 功率放大器的甲乙类互补输出，以及直流稳压电源的整流、滤波、稳压链路。
tags: [功率放大, 稳压电源, 电路图]
---

# 功率放大与直流电源

> [!ABSTRACT]
> - 功率放大追求输出功率和效率，常用互补对称电路。
> - 乙类效率高但有交越失真，甲乙类加偏置消除失真。
> - 直流电源链路：变压 → 整流 → 滤波 → 稳压。

## 一、功率放大

```svg
caption: 甲乙类互补对称输出级
<svg viewBox="20 1 560 312.9" width="560" height="312.9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M100 50 L500 50" stroke="var(--muted)"/>
<text x="104" y="41" font-size="12" fill="var(--muted)" stroke="none">+Vcc</text>
<path d="M100 258 L500 258" stroke="var(--muted)"/>
<text x="104" y="282" font-size="12" fill="var(--muted)" stroke="none">−Vcc</text>
<circle cx="306" cy="104" r="32" stroke="var(--accent)" fill="none"/>
<path d="M274 104 L300 104" stroke="var(--accent)"/>
<path d="M300 86 L300 122" stroke="var(--accent)" stroke-width="3.6"/>
<path d="M300 95 L321 73" stroke="var(--accent)"/>
<path d="M300 113 L321 135" stroke="var(--accent)"/>
<path d="M321 135 L321 135" stroke="var(--accent)"/>
<path d="M321 135 L321 135 L321 135 Z" fill="var(--accent)" stroke="none"/>
<path d="M316 127.5 L307.8 123.4 L315.1 118.5 Z" fill="var(--accent)" stroke="none"/>
<path d="M321 73 L321 50" stroke="var(--accent)"/>
<circle cx="321" cy="50" r="3.4" fill="var(--accent)" stroke="none"/>
<circle cx="306" cy="196" r="32" stroke="var(--teal)" fill="none"/>
<path d="M274 196 L300 196" stroke="var(--teal)"/>
<path d="M300 178 L300 214" stroke="var(--teal)" stroke-width="3.6"/>
<path d="M300 187 L321 165" stroke="var(--teal)"/>
<path d="M300 205 L321 227" stroke="var(--teal)"/>
<path d="M304 211 L295.9 206.8 L303.2 201.9 Z" fill="var(--teal)" stroke="none"/>
<path d="M321 165 L321 258" stroke="var(--teal)"/>
<circle cx="321" cy="258" r="3.4" fill="var(--teal)" stroke="none"/>
<path d="M321 135 L321 150" stroke="var(--accent)"/>
<path d="M321 227 L321 150" stroke="var(--teal)"/>
<circle cx="321" cy="150" r="3.4" fill="var(--accent)" stroke="none"/>
<path d="M274 104 L250 104 L250 196 L274 196" stroke="var(--accent)"/>
<path d="M150 150 L246 150" stroke="currentColor"/>
<path d="M246 150 L239 153.8 L239 146.2 Z" fill="currentColor" stroke="none"/>
<text x="150" y="140" font-size="12" fill="var(--muted)" stroke="none">vi</text>
<circle cx="250" cy="150" r="3.4" fill="var(--accent)" stroke="none"/>
<text x="352" y="96" font-size="12" fill="var(--accent)" stroke="none">VT1 (NPN)</text>
<text x="352" y="218" font-size="12" fill="var(--teal)" stroke="none">VT2 (PNP)</text>
<path d="M321 150 L470 150" stroke="var(--teal)"/>
<text x="476" y="144" font-size="12" fill="var(--teal)" stroke="none">vo</text>
<text x="320" y="300" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">NPN 管正半周，PNP 管负半周</text>
</svg>
```

```defs
定义 | 乙类放大 | 静态电流为零，效率最高但产生交越失真
定义 | 甲乙类 | 给两管加小偏置，消除交越失真，效率略低
定义 | 最大输出功率 | 受电源电压和负载限制
注意 | 效率 | 乙类理想效率可达 78.5%
```

```math
label: 互补输出级的最大输出功率与效率
P_{om}=\frac{V_{CC}^2}{2R_L},\qquad \eta_{\max}=\frac{\pi}{4}\approx78.5\%
```

```example
title: 计算最大输出功率
step: $V_{CC}=12$V，$R_L=8\,\Omega$
step: $P_{om}=144/(2\times8)=9$W
answer: 最大输出功率约 9 W（理想情况）
```

## 二、直流稳压电源

```defs
定义 | 变压 | 把交流市电降到所需电压
定义 | 整流 | 用二极管把交流变脉动直流
定义 | 滤波 | 用电容平滑脉动
定义 | 稳压 | 用稳压管或三端稳压器保持输出恒定
注意 | 顺序 | 变压 → 整流 → 滤波 → 稳压
```

```math
label: 电容滤波后的近似电压
V_{DC}\approx1.2\,V_2\quad(\text{桥式整流})
```

```example
title: 估算电源输出
step: 变压器副边有效值 $V_2=12$V
step: 桥式整流加电容滤波后约 $1.2\times12=14.4$V
step: 经三端稳压器 7809 后输出 9V
answer: 最终得到稳定的 9V 直流
```

## 三、稳压管

```defs
定义 | 稳压二极管 | 工作在反向击穿区，电压基本恒定
注意 | 必须串限流电阻 | 否则电流过大烧坏
注意 | 动态电阻 | 越小稳压效果越好
```

```math
label: 稳压管限流电阻
R=\frac{V_i-V_Z}{I_Z+I_L}
```

> [!CAUTION] 稳压管极性不能接反
> 稳压管利用反向击穿，阴极接高电位。接成正偏就只是普通二极管。

## 四、效率、管耗与散热

功率电路的评价指标不是增益，而是效率与温度。算完输出功率，必须再算管子自己要吃掉多少功率，否则电路能响但会烧。

```defs
定义 | 效率 | $\eta=P_o/P_{DC}$，甲类单管电阻负载最高 25%，乙类推挽最高 78.5%
公式 | 单管最大管耗 | 乙类每只管子在最坏情况下约消耗 $0.2P_{om}$，而不是输出为零时
方法 | 散热设计 | 由 $T_j=T_a+P_TR_{\theta}$ 反推所需热阻，再选散热片
```

```math
label: 乙类功放的三个关键数
P_{om}=\frac{V_{CC}^2}{2R_L},\qquad
P_{T\max}\approx0.2P_{om}=\frac{V_{CC}^2}{\pi^2R_L},\qquad
R_{\theta}<\frac{T_{j\max}-T_a}{P_{T\max}}
```

```example
title: ±12 V 供电、8 Ω 负载的乙类功放
step: 最大输出功率 $P_{om}=12^2/(2\times8)=9\ \text{W}$
step: 单管最大管耗 $P_{T\max}=144/(\pi^2\times8)\approx1.8\ \text{W}$
step: 环境 40 ℃、结温上限 150 ℃，允许热阻 $(150-40)/1.8\approx61\ \text{℃/W}$
answer: TO-220 不加散热片约 60 ℃/W 已到临界，必须加小散热片；效率上限 78.5%，实际约 60%
```

> [!CAUTION] 别按「最大输出」选管
> 管耗峰值出现在输出幅度约为最大值的 63% 处，而不是满输出时。按满输出算管耗会低估，散热片就会选小。

散热这一段其实和电阻分压完全同构：

```svg
caption: 从结到环境的三段热阻
<svg viewBox="40.9 33.2 704.2 159.6" width="704.2" height="159.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M58 73 L106 73" stroke="var(--accent)"/>
<path d="M106 73 L100 76.3 L100 69.7 Z" fill="var(--accent)" stroke="none"/>
<text x="56" y="60" font-size="11" fill="var(--accent)" stroke="none">管耗 PT</text>
<rect x="110" y="50" width="90" height="46" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="155" y="78" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">结 Tj</text>
<rect x="280" y="50" width="90" height="46" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="325" y="78" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">壳 Tc</text>
<rect x="450" y="50" width="110" height="46" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="505" y="78" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">散热片 Ts</text>
<rect x="640" y="50" width="90" height="46" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="685" y="78" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">环境 Ta</text>
<path d="M200 73 L214 73" stroke="var(--muted)"/>
<rect x="214" y="64" width="52" height="18" stroke="var(--muted)" fill="var(--surface)"/>
<path d="M266 73 L280 73" stroke="var(--muted)"/>
<text x="240" y="56" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">Rjc</text>
<path d="M370 73 L384 73" stroke="var(--muted)"/>
<rect x="384" y="64" width="52" height="18" stroke="var(--muted)" fill="var(--surface)"/>
<path d="M436 73 L450 73" stroke="var(--muted)"/>
<text x="410" y="56" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">Rcs</text>
<path d="M560 73 L574 73" stroke="var(--muted)"/>
<rect x="574" y="64" width="52" height="18" stroke="var(--muted)" fill="var(--surface)"/>
<path d="M626 73 L640 73" stroke="var(--muted)"/>
<text x="600" y="56" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">Rsa</text>
<text x="395" y="130" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle">Tj = Ta + PT × (Rjc + Rcs + Rsa)</text>
<text x="395" y="156" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">三段热阻串联：哪一段最大，就卡在哪一段</text>
<text x="395" y="180" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">TO-220 裸管约 60 ℃/W，加上散热片能降到个位数</text>
</svg>
```

把管耗当电流、温差当电压，三段热阻就是三个串联电阻。结温 $T_j=T_a+P_T(R_{\theta jc}+R_{\theta cs}+R_{\theta sa})$，哪一段热阻最大，温度就卡在哪一段。

其中 $R_{\theta jc}$ 由封装决定、改不了，$R_{\theta cs}$ 靠导热硅脂和压紧力改善，真正能大幅调整的是 $R_{\theta sa}$——TO-220 裸管约 60 ℃/W，加一片散热片就能降到个位数。这也是为什么算完管耗后第一件事是选散热片，而不是换更大的管子。

## 五、自测清单

- [ ] 能写出乙类功放的 $P_{om}$ 与单管最大管耗公式
- [ ] 能由功耗反推所需热阻，并判断要不要散热片
- [ ] 能解释为什么管耗峰值不在满输出时出现

```quiz
choice | 乙类功率放大的主要失真类型是 | 截止失真 ;; 交越失真 ;; 饱和失真 ;; 频率失真 | B | 过零点附近两管都不导通造成交越失真。
blank | 直流电源的正确顺序是 变压 → 整流 → ? → 稳压 | 滤波 ;; 滤波电路 | 滤波在整流之后、稳压之前。
self | 说出甲乙类相对乙类的改进 | 加小偏置使两管在过零点附近都微导通，消除交越失真 | 效率略降但失真显著减小。
```
