---
level: 进阶
summary: 采样定理、量化误差、R-2R 梯形网络与三种主流 ADC 架构，把模拟量和数字量之间的桥搭起来。
tags: [采样, 量化, DAC, ADC, 混合信号]
---

# 采样、量化与 A/D、D/A

> [!ABSTRACT]
> - 采样定理：采样率必须大于信号最高频率的两倍，否则高频会「变成」低频。
> - 量化误差最大为半个刻度，位数每加一位，误差减半。
> - R-2R 梯形网络只用两种阻值就能做出二进制权重的电流。
> - 选 ADC 先看三件事：速度、分辨率、成本，三者不可兼得。

```svg
caption: R-2R 梯形网络：每节都把电流二等分，天然对应二进制权重
<svg viewBox="26 -13.2 560 326.2" width="560" height="326.2" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M80 78 L82 76.4 L84 74.7 L86 73.1 L88 71.5 L90 70 L92 68.4 L94 66.9 L96 65.5 L98 64.1 L100 62.7 L102 61.4 L104 60.2 L106 59 L108 58 L110 57 L112 56 L114 55.2 L116 54.5 L118 53.8 L120 53.3 L122 52.8 L124 52.5 L126 52.2 L128 52.1 L130 52 L132 52.1 L134 52.2 L136 52.5 L138 52.8 L140 53.3 L142 53.8 L144 54.5 L146 55.2 L148 56 L150 57 L152 58 L154 59 L156 60.2 L158 61.4 L160 62.7 L162 64.1 L164 65.5 L166 66.9 L168 68.4 L170 70 L172 71.5 L174 73.1 L176 74.7 L178 76.4 L180 78 L182 79.6 L184 81.3 L186 82.9 L188 84.5 L190 86 L192 87.6 L194 89.1 L196 90.5 L198 91.9 L200 93.3 L202 94.6 L204 95.8 L206 97 L208 98 L210 99 L212 100 L214 100.8 L216 101.5 L218 102.2 L220 102.7 L222 103.2 L224 103.5 L226 103.8 L228 103.9 L230 104 L232 103.9 L234 103.8 L236 103.5 L238 103.2 L240 102.7 L242 102.2 L244 101.5 L246 100.8 L248 100 L250 99 L252 98 L254 97 L256 95.8 L258 94.6 L260 93.3 L262 91.9 L264 90.5 L266 89.1 L268 87.6 L270 86 L272 84.5 L274 82.9 L276 81.3 L278 79.6 L280 78 L282 76.4 L284 74.7 L286 73.1 L288 71.5 L290 70 L292 68.4 L294 66.9 L296 65.5 L298 64.1 L300 62.7 L302 61.4 L304 60.2 L306 59 L308 58 L310 57 L312 56 L314 55.2 L316 54.5 L318 53.8 L320 53.3" stroke="var(--teal)" stroke-width="2"/>
<path d="M80 78 L320 78" stroke="var(--muted)" stroke-dasharray="3 3"/>
<circle cx="80" cy="78" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="104" cy="60.2" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="128" cy="52.1" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="152" cy="58" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="176" cy="74.7" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="200" cy="93.3" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="224" cy="103.5" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="248" cy="100" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="272" cy="84.5" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="296" cy="65.5" r="2.6" fill="var(--accent)" stroke="none"/>
<circle cx="320" cy="53.3" r="2.6" fill="var(--accent)" stroke="none"/>
<text x="80" y="40" font-size="11.5" fill="var(--muted)" stroke="none">模拟输入与采样点</text>
<text x="330" y="78" font-size="11" fill="var(--muted)" stroke="none">t</text>
<text x="80" y="132" font-size="12" fill="var(--muted)" stroke="none">每个采样点被量化到最近的刻度，误差不超过半格</text>
<path d="M112 178 L400 178" stroke="var(--muted)"/>
<text x="104" y="172" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">V_REF</text>
<path d="M140 178 L140 188" stroke="currentColor"/>
<path d="M132 188 L148 188" stroke="currentColor" stroke-width="2.4"/>
<path d="M135 196 L145 196" stroke="currentColor" stroke-width="2.4"/>
<path d="M140 196 L140 206" stroke="currentColor"/>
<text x="140" y="158" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">d3</text>
<path d="M220 178 L220 188" stroke="currentColor"/>
<path d="M212 188 L228 188" stroke="currentColor" stroke-width="2.4"/>
<path d="M215 196 L225 196" stroke="currentColor" stroke-width="2.4"/>
<path d="M220 196 L220 206" stroke="currentColor"/>
<text x="220" y="158" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">d2</text>
<path d="M300 178 L300 188" stroke="currentColor"/>
<path d="M292 188 L308 188" stroke="currentColor" stroke-width="2.4"/>
<path d="M295 196 L305 196" stroke="currentColor" stroke-width="2.4"/>
<path d="M300 196 L300 206" stroke="currentColor"/>
<text x="300" y="158" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">d1</text>
<path d="M380 178 L380 188" stroke="currentColor"/>
<path d="M372 188 L388 188" stroke="currentColor" stroke-width="2.4"/>
<path d="M375 196 L385 196" stroke="currentColor" stroke-width="2.4"/>
<path d="M380 196 L380 206" stroke="currentColor"/>
<text x="380" y="158" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">d0</text>
<rect x="161" y="207.5" width="38" height="13" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M140 206 L140 214 L161 214" stroke="currentColor"/>
<path d="M199 214 L220 214 L220 206" stroke="currentColor"/>
<rect x="241" y="207.5" width="38" height="13" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M220 206 L220 214 L241 214" stroke="currentColor"/>
<path d="M279 214 L300 214 L300 206" stroke="currentColor"/>
<rect x="321" y="207.5" width="38" height="13" stroke="var(--accent)" fill="var(--surface)"/>
<path d="M300 206 L300 214 L321 214" stroke="currentColor"/>
<path d="M359 214 L380 214 L380 206" stroke="currentColor"/>
<rect x="132" y="225" width="16" height="30" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M140 255 L140 268" stroke="currentColor"/>
<rect x="212" y="225" width="16" height="30" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M220 255 L220 268" stroke="currentColor"/>
<rect x="292" y="225" width="16" height="30" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M300 255 L300 268" stroke="currentColor"/>
<rect x="372" y="225" width="16" height="30" stroke="var(--teal)" fill="var(--surface)"/>
<path d="M380 255 L380 268" stroke="currentColor"/>
<path d="M130 268 L390 268" stroke="currentColor"/>
<circle cx="130" cy="268" r="3.4" fill="currentColor" stroke="none"/>
<circle cx="390" cy="268" r="3.4" fill="currentColor" stroke="none"/>
<path d="M260 268 L260 277" stroke="var(--muted)"/>
<path d="M247 277 L273 277" stroke="var(--muted)"/>
<path d="M252 283 L268 283" stroke="var(--muted)"/>
<path d="M257 289 L263 289" stroke="var(--muted)"/>
<path d="M430 203 L430 273 L500 238 Z" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="442" y="225.5" font-size="15" fill="var(--accent)" stroke="none">−</text>
<text x="442" y="260.5" font-size="15" fill="var(--accent)" stroke="none">+</text>
<path d="M380 214 L400 214 L400 221 L428 221" stroke="currentColor"/>
<path d="M430 256 L410 256 L410 268" stroke="currentColor"/>
<circle cx="410" cy="268" r="3.4" fill="currentColor" stroke="none"/>
<path d="M500 238 L546 238" stroke="currentColor"/>
<text x="552" y="243" font-size="11.5" fill="var(--muted)" stroke="none">V_o</text>
<text x="112" y="300" font-size="12" fill="var(--muted)" stroke="none">R-2R 梯形网络只用 R 与 2R 两种阻值，每节电流减半即二进制权重</text>
</svg>
```

## 一、采样：把时间切碎

```defs
定理 | 采样定理 | $f_s>2f_{\max}$ 时，采样点能唯一还原原信号，$2f_{\max}$ 称为奈奎斯特频率
定义 | 混叠 | 采样率不足时，高频分量被折叠到低频，且无法通过后续滤波去除
方法 | 抗混叠滤波 | 在 ADC 之前放一个截止频率略低于 $f_s/2$ 的模拟低通，把会混叠的频率先砍掉
注意 | 采样保持 | 采样瞬间输入必须稳定，否则比较器会拿变化中的值做判决
```

```math
label: 采样与混叠
f_s>2f_{\max},\qquad
f_{\text{alias}}=\left|f-kf_s\right|\ (k=\text{整数})
```

```example
title: 50 Hz 干扰怎么变成 10 Hz
step: 采样率 $f_s=60\ \text{Hz}$，输入含 50 Hz 工频干扰
step: $k=1$ 时混叠频率 $|50-60|=10\ \text{Hz}$
step: 数字滤波再怎么滤，10 Hz 也滤不掉，因为它已经和真实信号混在一起
answer: 抗混叠滤波必须在 ADC 之前做；这也是为什么采样率越高，模拟滤波器越好设计
```

## 二、量化：把幅度切碎

```defs
定义 | 最小刻度 | $\Delta=V_{FS}/2^n$，也称 1 LSB
定义 | 量化误差 | 不超过 $\pm\Delta/2$，等效于叠加了一个小幅白噪声
方法 | 过采样 | 用远高于奈奎斯特的速率采样再平均，可换取额外有效位数
注意 | 有效位数 | 实际 ENOB 常低于标称位数，因为噪声、非线性、参考源抖动都会吃掉位数
```

```math
label: 分辨率与信噪比
\Delta=\frac{V_{FS}}{2^n},\qquad
SNR\approx6.02n+1.76\ \text{dB}
```

```example
title: 12 位 ADC 能测多小的变化
step: 量程 0～5 V，12 位，$2^{12}=4096$ 个刻度
step: $\Delta=5/4096\approx1.22\ \text{mV}$
step: 若信号只有 10 mV，只占 8 个刻度，相对误差约 6%
answer: 小信号必须先放大到接近满量程再采样，这是「前端放大 + ADC」这一组合的根本原因
```

## 三、D/A：R-2R 梯形网络

只有 R 和 2R 两种阻值，从每个节点看进去的等效电阻都是 2R，所以每往左一节电流就减半，正好对应二进制权重。

```defs
方法 | 权电流 | 每个数字位控制一个开关，接通就把该支路电流注入求和节点
性质 | 只用两种阻值 | 便于集成电路匹配，精度取决于电阻比值而不是绝对值
注意 | 建立时间 | 所有开关同时动作时输出会短暂出现错误值，高速场合要用去毛刺或分段结构
```

```math
label: R-2R 的输出
V_o=-V_{REF}\cdot\frac{D}{2^n},\qquad D=\sum_{i=0}^{n-1}d_i2^i
```

```example
title: 8 位 R-2R 输出多少伏
step: $V_{REF}=5\ \text{V}$，输入码 $D=1000\,0000_2=128$
step: $V_o=-5\times128/256$
answer: $-2.5\ \text{V}$；输入码每加 1，输出变化 $5/256\approx19.5\ \text{mV}$，这就是该 DAC 的 1 LSB
```

## 四、三种主流 ADC

```svg
caption: 逐次逼近：一次比较定一位
<svg viewBox="34.4 22.5 560 314.4" width="560" height="314.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<path d="M110 250 L516 250" stroke="var(--muted)"/>
<path d="M516 250 L510 253.3 L510 246.7 Z" fill="var(--muted)" stroke="none"/>
<path d="M110 250 L110 50" stroke="var(--muted)"/>
<path d="M110 50 L113.3 56 L106.7 56 Z" fill="var(--muted)" stroke="none"/>
<text x="522" y="255" font-size="11.5" fill="var(--muted)" stroke="none">比较次数</text>
<text x="118" y="52" font-size="11.5" fill="var(--muted)" stroke="none">电压</text>
<path d="M110 129.9 L500 129.9" stroke="var(--teal)" stroke-dasharray="4 4"/>
<text x="506" y="133.9" font-size="11.5" fill="var(--teal)" stroke="none">Vin</text>
<path d="M150 160 L210 160" stroke="var(--accent)" stroke-width="2.2"/>
<text x="180" y="272" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<path d="M220 160 L220 115" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M220 115 L280 115" stroke="var(--accent)" stroke-width="2.2"/>
<text x="250" y="272" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<path d="M290 115 L290 137.5" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M290 137.5 L350 137.5" stroke="var(--accent)" stroke-width="2.2"/>
<text x="320" y="272" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<path d="M360 137.5 L360 126.2" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M360 126.2 L420 126.2" stroke="var(--accent)" stroke-width="2.2"/>
<text x="390" y="272" font-size="12.5" fill="var(--muted)" stroke="none" text-anchor="middle">0</text>
<path d="M430 126.2 L430 131.9" stroke="var(--muted)" stroke-dasharray="3 3"/>
<path d="M430 131.9 L490 131.9" stroke="var(--accent)" stroke-width="2.2"/>
<text x="460" y="272" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">1</text>
<text x="106" y="272" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">定下的位：</text>
<text x="310" y="302" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">每比较一次就定下一位，n 位分辨率只要 n 次——这就是逐次逼近</text>
<text x="310" y="324" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">转换时间与位数成正比而不是指数，精度高、功耗低，是中速场合的主力</text>
</svg>
```

逐次逼近就是在做**二分查找**：先拿满量程的一半去比，大了就把这一位记 0 并往下走，小了就记 1 并保留，每比较一次锁定一位。所以 n 位分辨率恰好需要 n 次比较，转换时间与位数成**正比**而不是指数——这正是 SAR 能在精度、速度和功耗之间取得平衡的原因。

对比之下，并行（flash）ADC 一次比较就出结果但要 $2^n-1$ 个比较器，位数一高就不现实；积分型 ADC 精度极高却慢到毫秒级，只适合万用表这类场合。

| 架构 | 速度 | 分辨率 | 特点 | 典型用途 |
| --- | --- | --- | --- | --- |
| 逐次逼近（SAR） | 中，$n$ 个时钟一位 | 8～18 位 | 功耗低、面积小、无延迟 | 通用采样、电池设备 |
| 双积分 | 慢，几十毫秒 | 高，可达 22 位 | 抗工频干扰强、精度高 | 万用表、称重 |
| $\Sigma\Delta$ | 慢到中 | 16～24 位 | 过采样加噪声整形，模拟电路要求低 | 音频、精密传感 |

```defs
方法 | SAR 的工作方式 | 从最高位开始逐位试：先假设为 1，比较后决定保留还是清零
方法 | 双积分的抗干扰 | 积分时间取工频周期的整数倍，50 Hz 干扰在积分中自动抵消
注意 | 采样率与转换时间 | SAR 的 $n$ 位需要 $n$ 个比较周期，采样率上限受此限制
```

```example
title: 12 位 SAR 跑 1 MSPS 需要多快时钟
step: 每次转换需要 12 个比较周期，加采样保持约 13 个周期
step: 1 MSPS 意味着每 1 µs 完成一次转换
step: 时钟频率需要 $13/1\ \mu\text{s}=13\ \text{MHz}$
answer: 取 16 MHz 时钟；若想同时提高位数和速率，就得换流水线型或 $\Sigma\Delta$ 以外的架构
```

> [!CAUTION] 别忽略参考源
> ADC 的精度上限由参考电压决定。参考源有 1% 的误差，12 位 ADC 的全部位数就白费了。精密测量要用专用基准芯片，并在参考端加去耦。

## 五、自测清单

- [ ] 能用采样定理判断给定信号需要多高的采样率
- [ ] 能算出给定位数与量程下的 1 LSB 与理论信噪比
- [ ] 能由 $D$ 算出 R-2R DAC 的输出电压
- [ ] 能说出 SAR、双积分、$\Sigma\Delta$ 各自的取舍

```quiz
choice | 采样率不足会导致 | 量化误差变大 ;; 高频分量混叠到低频 ;; 参考电压漂移 ;; 转换速度下降 | B | 混叠一旦发生，数字域无法分离。
blank | 量程 5 V 的 12 位 ADC，其 1 LSB 约为 | 1.22mV ;; 1.22 mV ;; 1.2mV | $5/4096\approx1.22$ mV。
choice | 万用表里常用的 ADC 架构是 | 逐次逼近 ;; 双积分 ;; 并行比较 ;; 流水线 | B | 双积分对工频干扰抑制好、精度高、速度慢，正好匹配万用表。
self | 说明为什么小信号要先放大再进 ADC | 量化误差固定为半个 LSB，信号越小相对误差越大；放大到接近满量程可让信号占满刻度，从而提高有效位数 | 相对误差是关键词。
```
