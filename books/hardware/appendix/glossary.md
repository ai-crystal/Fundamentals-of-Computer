# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 晶体管 | transistor | 用电压控制通断的半导体器件，芯片的基本单元 |
| 场效应管 | MOSFET | 靠栅极电压在半导体表面形成沟道的晶体管 |
| 互补金属氧化物半导体 | CMOS | 让 P 型管与 N 型管互补工作、稳态几乎不耗电的电路形式 |
| 逻辑门 | logic gate | 实现与、或、非等基本逻辑运算的电路单元 |
| 真值表 | truth table | 列出输入所有取值与对应输出的表格 |
| 组合逻辑 | combinational logic | 输出只取决于当前输入、不带记忆的电路 |
| 时序逻辑 | sequential logic | 输出还取决于过去状态、由时钟推进的电路 |
| 触发器 | flip-flop | 能锁住一位数据、在时钟沿更新的电路 |
| 时钟 | clock | 周期固定的方波，给同步电路提供节拍 |
| 加法器 | adder | 把两个或多个二进制数相加的组合逻辑 |
| 光刻 | lithography | 用光把掩模上的图形印到硅片光刻胶上的工序 |
| 掩模 | mask | 光刻时用来挡光的图形模板，一层图形一套 |
| 制程节点 | process node | 厂商给一代工艺起的代号，不等于某个实际尺寸 |
| 良率 | yield | 一片晶圆上合格芯片所占的比例 |
| 芯片封装 | packaging | 把硅片装到基板上并引出触点的工序 |
| 数据通路 | datapath | 处理器里搬运和加工数据的部件与连线 |
| 寄存器 | register | 处理器内部存放一个机器字的高速存储单元 |
| 寄存器堆 | register file | 一组寄存器及其读写端口 |
| 算术逻辑单元 | ALU, arithmetic logic unit | 完成加减、逻辑运算和比较的部件 |
| 控制单元 | control unit | 按指令产生各路控制信号的部件 |
| 微程序 | microprogram | 把控制信号存成表、按操作码查出来的做法 |
| 指令集 | ISA, instruction set architecture | 处理器能识别的指令及其格式的约定 |
| 微架构 | microarchitecture | 指令集在具体芯片上的实现方式 |
| 寻址方式 | addressing mode | 指令里算出操作数地址的规则 |
| 调用约定 | calling convention | 函数之间传参、返回和保存寄存器的约定 |
| 栈帧 | stack frame | 一次函数调用在栈上占用的那块空间 |
| 流水线 | pipeline | 把指令执行切成多段、让多条指令重叠进行的结构 |
| 冒险 | hazard | 让流水线无法按拍推进的结构、数据或控制冲突 |
| 转发 | forwarding | 把还没写回的结果直接送给后面指令的旁路 |
| 分支预测 | branch prediction | 在分支结果出来之前猜它跳不跳 |
| 超标量 | superscalar | 一拍发射并执行多条指令的结构 |
| 乱序执行 | out-of-order execution | 按数据就绪的顺序执行、按程序顺序提交 |
| 同步多线程 | SMT, simultaneous multithreading | 一个核上同时跑多个线程、共享执行单元 |
| 动态随机存储器 | DRAM | 一管一容、靠电容存数据、需要不断刷新的内存 |
| 闪存 | NAND flash | 靠浮栅存电荷、按页读写按块擦除的非易失存储 |
