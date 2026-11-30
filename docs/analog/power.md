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
<svg viewBox="0 0 350 170" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M40 40 H150 V60" stroke="var(--muted)"/>
<text x="60" y="32" font-size="11" fill="var(--muted)">+Vcc</text>
<path d="M150 85 L185 60 L185 110 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="185" y="52" font-size="11" fill="var(--accent)">NPN</text>
<path d="M150 85 L115 60 L115 110 Z" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="105" y="52" font-size="11" fill="var(--teal)">PNP</text>
<path d="M150 85 V130 M185 85 V130 M115 85 V130" stroke="currentColor"/>
<path d="M150 130 H240" stroke="var(--accent)"/>
<text x="250" y="135" font-size="11" fill="var(--accent)">输出</text>
<path d="M40 140 H150 V130" stroke="var(--muted)"/>
<text x="60" y="158" font-size="11" fill="var(--muted)">-Vcc</text>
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

```quiz
choice | 乙类功率放大的主要失真类型是 | 截止失真 ;; 交越失真 ;; 饱和失真 ;; 频率失真 | B | 过零点附近两管都不导通造成交越失真。
blank | 直流电源的正确顺序是 变压 → 整流 → ? → 稳压 | 滤波 ;; 滤波电路 | 滤波在整流之后、稳压之前。
self | 说出甲乙类相对乙类的改进 | 加小偏置使两管在过零点附近都微导通，消除交越失真 | 效率略降但失真显著减小。
```
