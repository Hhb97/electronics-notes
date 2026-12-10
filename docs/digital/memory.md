---
level: 进阶
summary: ROM、RAM 与存储阵列的组织方式，理解地址、数据线与容量计算。
tags: [存储器, ROM, RAM]
---

# 存储器基础

> [!ABSTRACT]
> - 存储器按地址存取数据，容量由地址线和数据线决定。
> - ROM 断电不丢失数据，RAM 断电丢失。
> - 容量计算是这类题的核心。

## 一、存储容量

```svg
caption: 存储器的地址与数据接口
<svg viewBox="79.2 50.1 560 224.8" width="560" height="224.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="255" y="72" width="140" height="124" rx="6" stroke="var(--accent)" fill="var(--surface)"/>
<text x="325" y="128" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">存储阵列</text>
<text x="325" y="150" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">2ⁿ × m</text>
<path d="M120 96 L251 96" stroke="var(--teal)"/>
<path d="M251 96 L244 99.8 L244 92.2 Z" fill="var(--teal)" stroke="none"/>
<path d="M120 120 L251 120" stroke="var(--teal)"/>
<path d="M251 120 L244 123.8 L244 116.2 Z" fill="var(--teal)" stroke="none"/>
<path d="M120 144 L251 144" stroke="var(--teal)"/>
<path d="M251 144 L244 147.8 L244 140.2 Z" fill="var(--teal)" stroke="none"/>
<text x="120" y="82" font-size="11.5" fill="var(--teal)" stroke="none">地址线 n 根</text>
<path d="M409 96 L530 96" stroke="var(--muted)"/>
<path d="M530 96 L523 99.8 L523 92.2 Z" fill="var(--muted)" stroke="none"/>
<path d="M409 120 L530 120" stroke="var(--muted)"/>
<path d="M530 120 L523 123.8 L523 116.2 Z" fill="var(--muted)" stroke="none"/>
<path d="M409 144 L530 144" stroke="var(--muted)"/>
<path d="M530 144 L523 147.8 L523 140.2 Z" fill="var(--muted)" stroke="none"/>
<path d="M325 236 L325 200" stroke="var(--muted)"/>
<path d="M325 200 L328.9 207 L321.1 207 Z" fill="var(--muted)" stroke="none"/>
<text x="338" y="226" font-size="11.5" fill="var(--muted)" stroke="none">读写控制</text>
<text x="545" y="82" font-size="11.5" fill="var(--muted)" stroke="none">数据线 m 根</text>
<text x="325" y="262" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">n 根地址线给出 2ⁿ 个单元，每个单元 m 位宽</text>
</svg>
```

```defs
定义 | 地址线 | n 根地址线可寻址 $2^n$ 个单元
定义 | 数据线 | m 根数据线表示每个单元存 m 位
注意 | 容量公式 | 容量 $=2^n\times m$ 位
注意 | 字节组织 | 8 位为一个字节，常用 KB、MB 表示
```

```math
label: 存储器容量
N=2^{n}\times m\ \text{位},\qquad \text{字节数}=2^n\times\frac{m}{8}
```

```example
title: 计算存储器容量
step: 地址线 12 根，数据线 8 根
step: 单元数 $2^{12}=4096$
step: 容量 $4096\times8=32768$ 位 $=4096$ 字节 $=4$KB
answer: 容量为 4 KB
```

## 二、ROM 与 RAM

```defs
定义 | ROM | 只读存储器，断电后数据保留，用于固化程序
定义 | RAM | 随机存取存储器，读写快但断电丢失
定义 | SRAM | 静态 RAM，靠触发器保存数据，不需要刷新
定义 | DRAM | 动态 RAM，靠电容电荷，需要定期刷新
```

```math
label: 地址译码的关系
\text{n 根地址线}\Rightarrow 2^n\text{ 个字线},\qquad \text{每次选中一个单元}
```

```example
title: 用 2-4 译码器构成 4 字存储
step: 地址输入 2 位，译码得到 4 条字线
step: 每个字线选中一个存储单元
answer: 构成 $4\times m$ 位的小容量存储器
```

## 三、容量扩展

```svg
caption: 位扩展与字扩展
<svg viewBox="30 46 700 233" width="700" height="233" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">
<rect x="40" y="56" width="330" height="180" rx="6" stroke="var(--accent)" fill="var(--accent-soft)"/>
<text x="205" y="82" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">位扩展：拼数据宽度</text>
<rect x="70" y="104" width="110" height="66" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="125" y="132" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">1K×4</text>
<text x="125" y="154" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">片 A</text>
<rect x="230" y="104" width="110" height="66" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="285" y="132" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">1K×4</text>
<text x="285" y="154" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">片 B</text>
<text x="205" y="194" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">地址线并联，数据线拼接</text>
<text x="205" y="220" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle">→ 1K × 8</text>
<rect x="390" y="56" width="330" height="180" rx="6" stroke="var(--teal)" fill="var(--teal-soft)"/>
<text x="555" y="82" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">字扩展：拼地址深度</text>
<rect x="420" y="104" width="110" height="66" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="475" y="132" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">1K×8</text>
<text x="475" y="154" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">CS = 0</text>
<rect x="580" y="104" width="110" height="66" rx="6" stroke="currentColor" fill="var(--surface)"/>
<text x="635" y="132" font-size="12.5" fill="currentColor" stroke="none" text-anchor="middle">1K×8</text>
<text x="635" y="154" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">CS = 1</text>
<text x="555" y="194" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">数据线并联，高位地址做片选</text>
<text x="555" y="220" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle">→ 2K × 8</text>
<text x="380" y="266" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">要更宽就并数据线，要更深就加片选——译码器正是用来产生片选的</text>
</svg>
```

两种扩展解决的是两个不同方向的不够：**位扩展**让每个地址能存更多位，做法是地址线全部并联、数据线各接各的；**字扩展**让地址数量变多，做法是数据线全部并联，再拿高位地址去做片选，同一时刻只让一片响应。

记法很简单：缺宽度就并数据线，缺深度就加片选。而片选信号从哪来——正是下一节的地址译码器。

```defs
方法 | 字长扩展 | 数据线并联，地址线共用，扩展位数
方法 | 字数扩展 | 地址线增加，用高位地址做片选
注意 | 片选信号 | 由高位地址译码产生，决定哪片芯片工作
```

> [!CAUTION] 别把地址线和数据线搞混
> 地址线决定「有多少个单元」，数据线决定「每个单元多少位」。容量是两者相乘。

## 四、地址译码与片选

单片存储器的容量由地址线决定，容量不够时靠「字扩展」和「位扩展」。这两种扩展的接线方式完全不同，是考试和实际布板都绕不开的一步。

```defs
方法 | 字扩展 | 增加地址范围：地址线低位并联、高位经译码器产生片选
方法 | 位扩展 | 增加字长：所有地址线并联、每片负责数据总线的一段
注意 | 片选必须唯一 | 任一时刻只能有一片输出数据，否则总线冲突
```

```math
label: 容量与地址线的关系
\text{容量}=2^{\text{地址线数}}\times\text{数据线数}
```

```example
title: 两片 8K×8 组成 16K×8
step: 需要 14 位地址（$2^{14}=16\text{K}$），数据仍 8 位
step: $A_0\sim A_{12}$ 两片并联，$A_{13}$ 接第一片 $\overline{CS}$、经非门接第二片
step: 数据线 $D_0\sim D_7$ 两片并联，由片选决定谁在驱动
answer: 低 8K 与高 8K 各占一半地址空间；若组 8K×32，则地址全并联、四片各接 8 位数据
```

## 五、自测清单

- [ ] 能区分字扩展与位扩展的接线差别
- [ ] 能由容量反推需要多少根地址线
- [ ] 能解释片选信号为什么必须互斥

```quiz
choice | 10 根地址线、8 根数据线的存储容量是（按字节计） | 1KB ;; 8KB ;; 10KB ;; 80KB | A | $2^{10}=1024$ 个单元，每单元 8 位即 1 字节，共 1KB。
blank | ROM 断电后数据 | 保留 ;; 不丢失 | 非易失性存储器。
self | 说出 SRAM 与 DRAM 的区别 | SRAM 用触发器不需刷新，DRAM 用电容需定期刷新 | SRAM 快但密度低。
```
