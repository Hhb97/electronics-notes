---
level: 核心
summary: 运算放大器的符号、理想模型与虚短虚断两条分析法则。
tags: [运放, 虚短虚断, 电路图]
---

# 运算放大器与理想模型

> [!ABSTRACT]
> - 运放是高增益差分放大器，有两个输入端和一个输出端。
> - 理想运放：开环增益无穷大、输入电阻无穷大、输出电阻为零。
> - 负反馈下用「虚短、虚断」分析，几乎不需要看内部电路。

## 一、运放符号与端口

```svg
caption: 运算放大器符号
<svg viewBox="21.9 54.6 560 178.4" width="560" height="178.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M250 68 L250 172 L350 120 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="262" y="99" font-size="15" fill="var(--accent)" stroke="none">−</text>
<text x="262" y="151" font-size="15" fill="var(--accent)" stroke="none">+</text>
<path d="M140 94 L250 94" stroke="currentColor"/>
<path d="M140 146 L250 146" stroke="currentColor"/>
<text x="134" y="99" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">u₋</text>
<text x="134" y="151" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">u₊</text>
<path d="M350 120 L470 120" stroke="var(--teal)"/>
<text x="476" y="114" font-size="12" fill="var(--teal)" stroke="none">uo</text>
<text x="310" y="126" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">A → ∞</text>
<text x="320" y="220" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">虚短：u₊ = u₋　虚断：i₊ = i₋ = 0</text>
</svg>
```

```defs
定义 | 同相输入 | 输入电压升高使输出升高，标记为 +
定义 | 反相输入 | 输入电压升高使输出降低，标记为 −
定义 | 差模输入 | $v_d=v_+-v_-$
注意 | 开环增益 | 理想运放 $A_{od}\to\infty$，实际约 $10^5$ 以上
```

```math
label: 运放的基本关系
v_o=A_{od}(v_+-v_-),\qquad A_{od}\to\infty
```

```example
title: 理解开环状态
step: 若 $v_+>v_-$，则 $v_d>0$，输出趋向正饱和
step: 若 $v_+<v_-$，输出趋向负饱和
step: 开环时运放相当于比较器
answer: 线性放大必须引入负反馈
```

## 二、虚短与虚断

```defs
规则 | 虚短 | 负反馈且工作在线性区时，$v_+\approx v_-$
规则 | 虚断 | 输入电阻无穷大，$i_+\approx i_-\approx0$
注意 | 前提条件 | 必须存在负反馈且输出未饱和
注意 | 分析顺序 | 先由虚断列电流方程，再由虚短列电压关系
```

```math
label: 两条黄金法则
v_+=v_-\quad(\text{虚短}),\qquad i_+=i_-=0\quad(\text{虚断})
```

```example
title: 用虚短虚断分析电压跟随器
step: 输出直接接回反相输入，构成负反馈
step: 虚断：同相端不取电流，故 $v_+=v_i$
step: 虚短：$v_-=v_+=v_i$
step: 输出直接连反相端，故 $v_o=v_-$
answer: $v_o=v_i$，电压增益为 1
```

> [!TIP] 虚短不是真的短路
> 两个输入端电位相等，但没有电流流过。这是理想化的推理工具，不是物理连接。

## 三、真实运放差在哪

虚短虚断是理想化假设。真实运放有四个参数会在题目里出现，也会在你调试电路时坑你。

```defs
定义 | 失调电压 $V_{OS}$ | 输入为 0 时输出不为 0 的等效输入误差，直流放大时被放大 $1+R_f/R_1$ 倍
定义 | 输入偏置电流 $I_B$ | 两个输入端各要吸走的微小电流，在高阻电路上变成可观的压降
定义 | 压摆率 $SR$ | 输出电压的最大变化速度，单位 V/µs，决定大信号能跑到多高频率
定义 | 增益带宽积 $GBW$ | 开环增益与频率的乘积，闭环增益越高，可用带宽越窄
```

```math
label: 两个最常用的定量约束
f_{\max}=\frac{SR}{2\pi V_{pk}},\qquad |A(f)|=\frac{GBW}{f}
```

```example
title: 一只 1 MHz、0.5 V/µs 的运放能干什么
step: 要输出 5 V 峰值正弦，压摆率限制 $f_{\max}=0.5\times10^6/(2\pi\times5)\approx15.9\ \text{kHz}$
step: 要闭环增益 20，带宽只剩 $1\ \text{MHz}/20=50\ \text{kHz}$
step: 两个限制取小者
answer: 该电路在 5 V 峰值下实际只能工作到约 16 kHz，再高波形就变成三角波
```

> [!CAUTION] 别只看 GBW
> 小信号看 GBW，大信号看压摆率。输出幅度一大，压摆率往往先到极限，这也是「仿真对了、实物波形变三角」的常见原因。

增益带宽积这条约束画出来是这样的：

```svg
caption: 闭环增益越高，可用带宽越窄
<svg viewBox="19.3 20.1 560 264.9" width="560" height="264.9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M90 230 L500 230" stroke="var(--muted)"/>
<path d="M500 230 L494 233.3 L494 226.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M90 230 L90 45" stroke="var(--muted)"/>
<path d="M90 45 L93.3 51 L86.7 51 Z" fill="var(--muted)" stroke="none"/>
<text x="506" y="235" font-size="12" fill="var(--muted)" stroke="none">f</text>
<text x="98" y="47" font-size="12" fill="var(--muted)" stroke="none">|A|</text>
<path d="M90 60 L140 60 L470 228" stroke="var(--accent)" stroke-width="2.2"/>
<text x="378" y="140" font-size="11" fill="var(--accent)" stroke="none">开环增益</text>
<path d="M90 110 L238 110" stroke="var(--teal)" stroke-width="2"/>
<path d="M238 110 L238 230" stroke="var(--muted)" stroke-dasharray="3 3"/>
<text x="100" y="104" font-size="11" fill="var(--teal)" stroke="none">Av = 100</text>
<path d="M90 160 L336 160" stroke="var(--teal)" stroke-width="2"/>
<path d="M336 160 L336 230" stroke="var(--muted)" stroke-dasharray="3 3"/>
<text x="100" y="154" font-size="11" fill="var(--teal)" stroke="none">Av = 20</text>
<path d="M90 210 L435 210" stroke="var(--teal)" stroke-width="2"/>
<path d="M435 210 L435 230" stroke="var(--muted)" stroke-dasharray="3 3"/>
<text x="100" y="204" font-size="11" fill="var(--teal)" stroke="none">Av = 1</text>
<text x="238" y="248" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">f1</text>
<text x="336" y="248" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">f2</text>
<text x="435" y="248" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">f3</text>
<text x="295" y="272" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">闭环增益每降 10 倍，带宽就宽 10 倍——两者的乘积是常数</text>
</svg>
```

那条斜线就是运放的开环增益，每十倍频降 20 dB。闭环增益定在哪个高度，带宽就止步于那条水平线与斜线的交点——**两者的乘积始终是同一个常数**，这就是 $GBW$。

所以「这只运放有 1 MHz 带宽」从来不是说你的电路能做到 1 MHz。闭环放大 20 倍时只剩 50 kHz，放大 100 倍时只剩 10 kHz。

## 四、自测清单

- [ ] 能说出失调电压、偏置电流、压摆率、增益带宽积各自影响哪类指标
- [ ] 能由压摆率估算某幅度下的最高工作频率
- [ ] 能解释「小信号看带宽、大信号看压摆率」

```quiz
choice | 虚短成立的前提是 | 开环 ;; 有负反馈且工作在线性区 ;; 输出饱和 ;; 任意情况 | B | 只有负反馈下才可用虚短。
blank | 虚断是指输入端电流近似为 | 0 ;; 零 | 输入电阻无穷大。
self | 说出虚短与虚断的含义 | 两输入端电位相等、输入电流近似为零 | 分别来自开环增益无穷大和输入电阻无穷大。
```
