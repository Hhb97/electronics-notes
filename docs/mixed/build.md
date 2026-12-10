---
level: 衔接
summary: 把原理图变成能摸的电路：面包板的连通规则、走线宽度与电流的关系、去耦电容该放哪、焊完怎么检查。
tags: [面包板, PCB, 布局, 去耦]
---

# 从原理图到实物

> [!ABSTRACT]
> - 原理图正确只说明逻辑对，能不能工作还取决于布局、走线和接地。
> - 面包板适合低频验证，分布电容与接触电阻会让高频电路彻底失效。
> - 走线宽度按电流选，1 oz 铜厚下 1 mm 宽约能过 1 A。
> - 去耦电容要贴着芯片电源引脚放，离得远等于没放。

```svg
caption: 从原理图到实物的五步流程
<svg viewBox="1.2 53.2 564.5 127.8" width="564.5" height="127.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="18" y="70" width="96" height="58" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="66" y="97" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">原理图</text>
<text x="66" y="116" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">网表与封装</text>
<rect x="128" y="70" width="96" height="58" rx="8" stroke="var(--accent)" fill="var(--surface)"/>
<text x="176" y="97" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">布局布线</text>
<text x="176" y="116" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">走线与铺地</text>
<path d="M116 99 L124 99" stroke="currentColor"/>
<path d="M124 99 L118 102.3 L118 95.7 Z" fill="currentColor" stroke="none"/>
<rect x="238" y="70" width="96" height="58" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="286" y="97" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">打样</text>
<text x="286" y="116" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">PCB 或洞洞板</text>
<path d="M226 99 L234 99" stroke="currentColor"/>
<path d="M234 99 L228 102.3 L228 95.7 Z" fill="currentColor" stroke="none"/>
<rect x="348" y="70" width="96" height="58" rx="8" stroke="var(--teal)" fill="var(--surface)"/>
<text x="396" y="97" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle">焊接</text>
<text x="396" y="116" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">去耦与极性</text>
<path d="M336 99 L344 99" stroke="currentColor"/>
<path d="M344 99 L338 102.3 L338 95.7 Z" fill="currentColor" stroke="none"/>
<rect x="458" y="70" width="96" height="58" rx="8" stroke="var(--muted)" fill="var(--surface)"/>
<text x="506" y="97" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">上电检查</text>
<text x="506" y="116" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">通断与电压</text>
<path d="M446 99 L454 99" stroke="currentColor"/>
<path d="M454 99 L448 102.3 L448 95.7 Z" fill="currentColor" stroke="none"/>
<text x="18" y="168" font-size="12" fill="var(--muted)" stroke="none">每一步都要有可检查的输出，否则错误会一路带到最后</text>
</svg>
```

## 一、面包板：先确认它能不能胜任

```defs
性质 | 内部连通 | 中间凹槽两侧各五孔一组纵向连通，上下两条电源轨横向连通，凹槽两侧互不相通
注意 | 分布电容 | 相邻孔之间约 2～5 pF，MHz 级电路会通过它耦合，出现莫名其妙的振荡
注意 | 接触电阻 | 每个插孔几十毫欧，大电流时压降明显，还可能随振动变化
方法 | 适用边界 | 音频与低速数字电路验证可以，开关电源、射频、精密模拟不要用
```

```example
title: 面包板上的运放为什么自激
step: 电路在仿真里稳定，实物一上电就输出几百 kHz 振荡
step: 检查发现反馈电阻与输入引脚相隔三排孔，走线绕了一圈
step: 分布电容加上长走线形成附加极点，相位裕度被吃掉
answer: 缩短反馈路径、在反馈电阻上并 10 pF 电容做相位补偿；根治办法是打样 PCB
```

## 二、走线宽度与电流

```defs
公式 | 经验值 | 1 oz 铜（35 µm）下，1 mm 宽走线温升 10 ℃ 时约能承载 1 A
方法 | 加宽或加铜 | 大电流路径加宽、开窗加锡、双层并联，或直接铺铜
注意 | 地线回流 | 回流路径与去路一样重要，地线细会把噪声全变成压降
```

```math
label: 常见线宽的载流能力（1 oz 铜，温升 10 ℃）
w=1\ \text{mm}\ \Rightarrow\ I\approx1\ \text{A},\qquad
w=2\ \text{mm}\ \Rightarrow\ I\approx2.3\ \text{A}
```

```example
title: 2 A 的电源路径要多宽
step: 负载 2 A，允许温升 10 ℃，1 oz 铜
step: 按 1 mm/A 估算，至少 2 mm，留余量取 2.5 mm
step: 若空间不够，用双层各 1.2 mm 并联，或在该段开窗加锡
answer: 实际布板还要考虑过孔：一个 0.3 mm 孔约 1 A，2 A 至少要两个并联过孔
```

## 三、去耦与接地

```svg
caption: 去耦电容的位置决定回路面积
<svg viewBox="22.2 38.2 711.7 258.7" width="711.7" height="258.7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="40" y="56" width="330" height="180" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="205" y="82" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">电容贴着引脚</text>
<rect x="90" y="104" width="110" height="80" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="145" y="148" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">IC</text>
<path d="M200 120 L240 120 L240 128" stroke="currentColor"/>
<path d="M228 131.5 L252 131.5" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M228 140.5 L252 140.5" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M240 145 L240 176 L200 176" stroke="currentColor"/>
<rect x="198" y="116" width="46" height="64" rx="4" fill="none" stroke="var(--teal)" stroke-dasharray="4 4"/>
<text x="205" y="206" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">回路面积小 → 寄生电感小</text>
<rect x="390" y="56" width="330" height="180" rx="6" stroke="var(--muted)" fill="var(--surface)"/>
<text x="555" y="82" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">电容离得远</text>
<rect x="440" y="104" width="110" height="80" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="495" y="148" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">IC</text>
<path d="M550 120 L660 120 L660 128" stroke="currentColor"/>
<path d="M648 131.5 L672 131.5" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M648 140.5 L672 140.5" stroke="var(--teal)" stroke-width="2.2"/>
<path d="M660 145 L660 176 L550 176" stroke="currentColor"/>
<rect x="548" y="116" width="116" height="64" rx="4" fill="none" stroke="var(--teal)" stroke-dasharray="4 4"/>
<text x="555" y="206" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">回路面积大 → 高频去耦失效</text>
<text x="380" y="262" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">去耦电容的活儿是就近供应瞬态电流，决定成败的不是容值而是回路面积</text>
<text x="380" y="284" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">引脚→电容→地这一圈越小越好，所以布线时它必须排在最高优先级</text>
</svg>
```

去耦电容的活儿是在芯片突然要电流时**就近把电流递过去**，不必等电源远道而来。能不能递得及时，取决于「引脚 → 电容 → 地 → 回引脚」这一圈的**回路面积**：面积越大，寄生电感越大，高频下电容就等于不存在。

所以 0.1 µF 贴在引脚旁，效果远好于 10 µF 放在板子另一头。布线时去耦电容要排在最高优先级，先把它摆好再走别的线。

```defs
方法 | 就近去耦 | 每只芯片电源引脚旁 0.1 µF，距离控制在 5 mm 内，回路面积越小越好
方法 | 大小搭配 | 0.1 µF 管高频，10 µF 管中频，两者并联覆盖更宽的频段
方法 | 地平面 | 双层板尽量整层铺地，不要随意割裂；模拟区与数字区单点相连
注意 | 去耦电容不是万能的 | 它抑制的是芯片瞬间取电造成的电源波动，不能替代稳压器
```

```example
title: 数字芯片旁的电容放错位置会怎样
step: 0.1 µF 放在板子另一头，靠一条 3 cm 走线连到芯片
step: 走线电感约 10 nH/cm，3 cm 约 30 nH
step: 芯片在 100 MHz 需要瞬间电流，$Z=2\pi fL\approx19\ \Omega$
answer: 电容等于失效，电源上出现几十毫伏尖峰；挪到引脚旁后尖峰消失
```

## 四、焊完怎么检查

| 检查项 | 方法 | 判据 |
| --- | --- | --- |
| 短路 | 万用表通断档量电源与地 | 不通 |
| 虚焊 | 目视 + 轻拨元件引脚 | 无裂纹、不晃动 |
| 极性 | 对照丝印与器件标识 | 电解电容、二极管、芯片方向一致 |
| 上电电流 | 串限流电阻或限流电源 | 空载电流在预期范围 |
| 关键点电压 | 万用表量各级工作点 | 与设计值偏差小于 10% |

> [!CAUTION] 先量通断再上电
> 焊接后电源与地之间短路是最常见的致命错误，一次上电就可能烧掉整板。上电前一定用通断档确认，并串限流电阻。

## 五、自测清单

- [ ] 能说出面包板哪些孔是连通的，什么情况下不该用它
- [ ] 能按电流估算走线宽度与过孔数量
- [ ] 能解释去耦电容为什么必须贴着引脚放
- [ ] 能列出上电前的四项检查

```quiz
choice | 面包板不适合做下列哪类电路 | 低频音频放大 ;; 5 V 逻辑门实验 ;; 开关电源与射频 ;; LED 闪烁 | C | 分布电容与接触电阻会让高频、大电流电路失效。
blank | 1 oz 铜、温升 10 ℃ 时，1 mm 宽走线约能承载 | 1A ;; 1 A ;; 1安 | 经验值，2 mm 约 2.3 A。
choice | 0.1 µF 去耦电容应该放在 | 板子电源入口 ;; 芯片电源引脚旁 5 mm 内 ;; 任意位置 ;; 只在稳压器输出 | B | 回路面积越小，高频阻抗越低。
self | 说明为什么去耦电容离芯片远就等于没放 | 走线电感与距离成正比，芯片瞬时取电时 $Z=2\pi fL$ 很大，电容来不及供流，电源上仍会出现尖峰 | 电感随距离增长。
```
