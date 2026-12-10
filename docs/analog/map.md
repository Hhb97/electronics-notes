---
level: 核心
summary: 模电常见题型地图：器件判断、放大电路计算、反馈判别、运算电路与电源。
tags: [题型, 方法, 复习]
---

# 模电题型地图

> [!ABSTRACT]
> - 模电题先分「器件题」还是「电路题」。
> - 放大电路一律先直流后交流，先 Q 点后增益。
> - 运放题先看有没有负反馈，有则用虚短虚断。

```svg
caption: 模电题型决策树
<svg viewBox="23.2 37.5 761.8 209.5" width="761.8" height="209.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="280" y="56" width="200" height="40" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="380" y="81" font-size="13" fill="currentColor" stroke="none" text-anchor="middle" font-weight="600">这道题问什么？</text>
<path d="M380 96 L107 126" stroke="var(--muted)"/>
<path d="M107 126 L112.6 122.1 L113.3 128.6 Z" fill="var(--muted)" stroke="none"/>
<rect x="40" y="130" width="135" height="66" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="107" y="156" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">导不导通</text>
<text x="107" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">假设断开算电位</text>
<path d="M380 96 L257 126" stroke="var(--muted)"/>
<path d="M257 126 L262 121.4 L263.6 127.8 Z" fill="var(--muted)" stroke="none"/>
<rect x="190" y="130" width="135" height="66" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="257" y="156" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">Q 点 / 增益</text>
<text x="257" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">先直流后交流</text>
<path d="M380 96 L407 126" stroke="var(--muted)"/>
<path d="M407 126 L400.5 123.7 L405.4 119.3 Z" fill="var(--muted)" stroke="none"/>
<rect x="340" y="130" width="135" height="66" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="407" y="156" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">反馈类型</text>
<text x="407" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">输出短路看反馈</text>
<path d="M380 96 L557 126" stroke="var(--muted)"/>
<path d="M557 126 L550.5 128.3 L551.6 121.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="490" y="130" width="135" height="66" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="557" y="156" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">运放输出</text>
<text x="557" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">先确认有没有负反馈</text>
<path d="M380 96 L707 126" stroke="var(--muted)"/>
<path d="M707 126 L700.7 128.7 L701.3 122.2 Z" fill="var(--muted)" stroke="none"/>
<rect x="640" y="130" width="135" height="66" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="707" y="156" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">功率 / 效率</text>
<text x="707" y="180" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">先定输出摆幅</text>
<text x="400" y="234" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">三个合理性检查：VCE 落在 0.3V 与 VCC 之间、增益在几十到几百、效率不超理论上限</text>
</svg>
```

## 一、器件与放大电路

```defs
方法 | 二极管题 | 先判断导通截止，再选理想或恒压降模型
方法 | 三极管题 | 先判工作区域，再选放大区公式或开关模型
方法 | 放大电路题 | 求 Q 点 → 算小信号参数 → 画交流通路 → 求增益
注意 | 组态判断 | 看交流接地的电极：发射极接地是共射
```

```math
label: 两条最常用的计算链
I_C=\beta I_B,\quad V_{CE}=V_{CC}-I_CR_C;\qquad A_v=-\frac{\beta(R_C\|R_L)}{r_{be}}
```

| 题目特征 | 优先方法 |
| --- | --- |
| 二极管导通判断 | 比较阳极阴极电位 |
| Q 点计算 | 直流通路，电容开路 |
| 电压增益 | 交流通路，$R_C\parallel R_L$ |
| 失真判断 | 看 Q 点偏高还是偏低 |

## 二、运放与反馈

```defs
方法 | 运放题 | 有负反馈用虚短虚断；无反馈按比较器分析
方法 | 反馈判别 | 输出短路看反馈是否消失判电压/电流；输入端看串联或并联
注意 | 深度负反馈 | 增益近似 $1/F$，与开环增益无关
```

```example
title: 一道运放题的解题顺序
step: 题目：同相比例电路，$R_1=1$k，$R_f=9$k，求增益
step: 虚断：同相端不取电流，$v_+=v_i$
step: 虚短：$v_-=v_+=v_i$
step: 由分压关系 $v_-=v_o\times R_1/(R_1+R_f)$
answer: $v_o=(1+9)v_i=10v_i$
```

## 三、电源与波形

```defs
方法 | 整流题 | 先画二极管导通路径，再算平均值与反向峰值
方法 | 滤波题 | 用 $R_LC$ 判断平滑程度，用 $1.2V_2$ 估算输出
方法 | 振荡题 | 先查巴克豪森条件，再算 $RC$ 或 $LC$ 谐振频率
注意 | 功率题 | 先算最大输出摆幅，再算功率与效率
```

> [!CAUTION] 别把有效值和峰值混用
> 整流输出平均值、有效值、峰值是三个不同的量。题目问哪一个，就对应哪个公式。

## 四、一道题的完整流水线

把前面各页的公式串成一条线：任何一道模电计算题，都能落到下面六步中的某一步。

| 题目问什么 | 第一步 | 用的公式 | 最容易错的地方 |
| --- | --- | --- | --- |
| 二极管导不导通 | 假设断开，算两端电位 | 理想 / 恒压降模型 | 忘了另一个管子的钳位 |
| Q 点在不在放大区 | 画直流通路 | $I_B=(V_{CC}-V_{BE})/R_b$ | 用交流通路算直流 |
| 增益多大 | 画交流通路求 $r_{be}$ | $A_v=-\beta(R_C\parallel R_L)/r_{be}$ | 漏掉后级输入电阻 |
| 反馈类型 | 输出短路看反馈 | 电压/电流、串联/并联 | 只看接法不看效果 |
| 运放输出多少 | 确认负反馈 | 虚短 + 虚断 | 无负反馈也硬套虚短 |
| 功率与效率 | 先定输出幅度 | $P_{om}=V_{CC}^2/2R_L$ | 用峰值当有效值 |

```svg
caption: 出口检查：三道合理性闸门
<svg viewBox="8.1 54.1 861.9 176.9" width="861.9" height="176.9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="30" y="76" width="110" height="52" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="85" y="107" font-size="12" fill="currentColor" stroke="none" text-anchor="middle">算完答案</text>
<path d="M140 102 L168 102" stroke="var(--muted)"/>
<path d="M168 102 L162 105.3 L162 98.7 Z" fill="var(--muted)" stroke="none"/>
<rect x="170" y="76" width="170" height="52" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="255" y="98" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">VCE 落在范围内吗</text>
<text x="255" y="118" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.3 V ~ VCC 之间</text>
<path d="M340 102 L368 102" stroke="var(--muted)"/>
<path d="M368 102 L362 105.3 L362 98.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M255 128 L255 154" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M255 154 L251.7 148 L258.3 148 Z" fill="var(--muted)" stroke="none"/>
<rect x="370" y="76" width="170" height="52" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="455" y="98" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">增益的量级对吗</text>
<text x="455" y="118" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">通常几十到几百</text>
<path d="M540 102 L568 102" stroke="var(--muted)"/>
<path d="M568 102 L562 105.3 L562 98.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M455 128 L455 154" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M455 154 L451.7 148 L458.3 148 Z" fill="var(--muted)" stroke="none"/>
<rect x="570" y="76" width="170" height="52" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="655" y="98" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">效率超上限了吗</text>
<text x="655" y="118" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">乙类推挽 ≤ 78.5%</text>
<path d="M740 102 L768 102" stroke="var(--muted)"/>
<path d="M768 102 L762 105.3 L762 98.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M655 128 L655 154" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M655 154 L651.7 148 L658.3 148 Z" fill="var(--muted)" stroke="none"/>
<rect x="770" y="76" width="90" height="52" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="815" y="107" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle">可信</text>
<rect x="170" y="156" width="570" height="34" rx="6" fill="none" stroke="var(--muted)" stroke-dasharray="5 4"/>
<text x="455" y="178" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">任何一项不过关，就回到对应那一步重算</text>
<text x="455" y="218" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">这三项花不了十秒，却能拦下绝大多数量级错误和符号错误</text>
</svg>
```

> [!TIP] 检查顺序
> 算完先做三个合理性检查：$V_{CE}$ 是否在 0.3 V 与 $V_{CC}$ 之间、增益数量级是否合理（几十到几百）、效率是否小于理论上限。三项都对，答案基本可靠。

## 五、自测清单

- [ ] 能不看笔记说出「求增益」这条链的四个步骤
- [ ] 能指出六个环节里自己最容易错的那一个，并写出对应的检查方法
- [ ] 能用三个合理性检查快速判断结果是否离谱

```quiz
choice | 分析放大电路的正确顺序是 | 先交流后直流 ;; 先直流求Q点再交流 ;; 只算交流 ;; 只算直流 | B | 先直流通路求静态工作点，再交流通路求增益。
blank | 有负反馈的运放电路可用 | 虚短虚断 ;; 虚短和虚断 | 前提是工作在线性区。
self | 说出判断电压反馈的方法 | 将输出端交流短路，若反馈信号消失则是电压反馈 | 否则是电流反馈。
```
