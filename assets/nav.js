// 电子技术学习目录：模拟电子 + 数字电子 + 综合与实作，按「衔接 → 核心 → 题型」组织
window.NAV = [
  {
    id: 'analog', title: '模拟电子', desc: '从二极管、三极管到运算放大器，理解连续信号的放大与处理',
    children: [
      { title: '入门衔接', children: [
        { title: '从电路基础到模拟电子', path: 'analog/bridge' },
        { title: '半导体与 PN 结', path: 'analog/semiconductor' },
        { title: '二极管电路与整流', path: 'analog/diode-circuit' }
      ]},
      { title: '基本放大电路', children: [
        { title: 'BJT 晶体管与放大原理', path: 'analog/bjt' },
        { title: '静态工作点与偏置电路', path: 'analog/bjt-bias' },
        { title: '小信号模型与基本放大电路', path: 'analog/amp-small' },
        { title: '差分放大与电流源偏置', path: 'analog/diff-amp' },
        { title: '场效应管与放大电路', path: 'analog/fet' }
      ]},
      { title: '集成运放', children: [
        { title: '运算放大器与理想模型', path: 'analog/opamp' },
        { title: '比例、加减与积分微分电路', path: 'analog/opamp-circuit' },
        { title: '反馈放大电路', path: 'analog/feedback' },
        { title: '有源滤波电路', path: 'analog/filter' },
        { title: '频率响应与稳定性', path: 'analog/freq-response' }
      ]},
      { title: '功率与波形', children: [
        { title: '正弦波振荡电路', path: 'analog/oscillator' },
        { title: '555 定时器与波形产生', path: 'analog/timer' },
        { title: '功率放大与直流电源', path: 'analog/power' },
        { title: '稳压电路：线性与开关', path: 'analog/regulator' },
        { title: '模电题型地图', path: 'analog/map' }
      ]}
    ]
  },
  {
    id: 'digital', title: '数字电子', desc: '从布尔代数到触发器与计数器，理解 0 与 1 的逻辑世界',
    children: [
      { title: '入门衔接', children: [
        { title: '从模拟到数字：0 与 1 的世界', path: 'digital/bridge' },
        { title: '数制与编码', path: 'digital/number' },
        { title: '逻辑门与布尔代数', path: 'digital/logic-gate' }
      ]},
      { title: '组合逻辑', children: [
        { title: '组合逻辑电路分析', path: 'digital/combinational' },
        { title: '编码、译码与数据选择', path: 'digital/encoder' },
        { title: '加法器与算术电路', path: 'digital/adder' }
      ]},
      { title: '时序逻辑', children: [
        { title: '锁存器与触发器', path: 'digital/latch' },
        { title: '时序逻辑电路分析', path: 'digital/sequential' },
        { title: '计数器', path: 'digital/counter' },
        { title: '寄存器与移位寄存器', path: 'digital/register' },
        { title: '状态机设计', path: 'digital/fsm' }
      ]},
      { title: '进阶专题', children: [
        { title: '门电路内部：TTL 与 CMOS', path: 'digital/gate-internal' },
        { title: '存储器基础', path: 'digital/memory' },
        { title: '时序分析与竞争冒险', path: 'digital/timing' },
        { title: '数字系统是怎么拼起来的', path: 'digital/system' },
        { title: 'PLD 与 Verilog 入门', path: 'digital/pld' },
        { title: '数电题型地图', path: 'digital/map' }
      ]}
    ]
  },
  {
    id: 'mixed', title: '综合与实作', desc: '把两科连起来：采样与转换、动手搭建、仪器测量与排错',
    children: [
      { title: '模数之间', children: [
        { title: '采样、量化与 A/D、D/A', path: 'mixed/adc-dac' }
      ]},
      { title: '动手做', children: [
        { title: '从原理图到实物', path: 'mixed/build' },
        { title: '实验与测量', path: 'mixed/lab' },
        { title: '调试与排错', path: 'mixed/debug' }
      ]}
    ]
  }
];
