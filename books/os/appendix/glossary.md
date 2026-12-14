# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 操作系统 | operating system | 管理硬件、为程序提供运行环境的系统软件 |
| 内核 | kernel | 操作系统中贴着硬件、握有最高权限的那部分代码 |
| 外壳 | shell | 把人的指令翻译成系统调用的那层程序，命令行与桌面都算 |
| 固件 | firmware | 烧在主板芯片上、开机就运行的一段程序 |
| 基本输入输出系统 | BIOS, basic input/output system | 个人电脑上早期的固件接口，按扇区读启动代码 |
| 统一可扩展固件接口 | UEFI, unified extensible firmware interface | 取代 BIOS 的固件接口，能按路径读文件并加载较大的引导程序 |
| 引导程序 | bootloader | 负责把内核装进内存并把控制权交过去的小程序 |
| 主引导记录 | MBR, master boot record | 磁盘第一个扇区里的启动代码与四项分区表 |
| GPT 分区表 | GPT, GUID partition table | 分区项更多、带备份的分区表格式，需要 UEFI 配合 |
| EFI 系统分区 | ESP, EFI system partition | 存放引导程序的 FAT32 分区，固件按路径从这里取文件 |
| 初始内存盘 | initramfs | 与内核一起装入内存的小文件系统，提供挂载根目录所需的驱动 |
| 系统调用 | system call | 内核对外暴露的固定入口，程序靠它请求内核办事 |
| 用户态 | user mode | 权限受限的执行状态，普通程序运行在这里 |
| 内核态 | kernel mode | 可以执行全部指令、访问全部设备的执行状态 |
| 保护环 | protection ring | 处理器划分的权限层级，环号越小权限越高 |
| 宏内核 | monolithic kernel | 进程、内存、文件、驱动都放在同一地址空间的内核结构 |
| 微内核 | microkernel | 内核只留调度与消息传递，其余服务挪到用户态的结构 |
| 设备驱动 | device driver | 让内核与某一种具体硬件打交道的代码 |
| 进程 | process | 一个程序这次运行的全部状态，含地址空间与打开的文件 |
| 进程控制块 | PCB, process control block | 内核记录单个进程身份、状态与现场的数据结构 |
| 线程 | thread | 进程内部的一条执行流，共享地址空间，独占栈与寄存器 |
| 上下文切换 | context switch | 处理器从一个进程换到另一个进程时保存与恢复现场的动作 |
| 调度器 | scheduler | 内核里决定下一个该运行谁的那段代码 |
| 时间片 | time slice | 一个任务连续占用处理器的时长上限 |
| 实时任务 | real-time task | 必须在确定时限内得到处理器、否则就算失败的任务 |
| 虚拟内存 | virtual memory | 用地址翻译把物理内存与程序看到的地址隔开的机制 |
| 页 | page | 地址空间里固定大小的一块，常见为 4 KB |
| 页表 | page table | 记录页与物理块对应关系、并附权限位的数据结构 |
| 转译后备缓冲器 | TLB, translation lookaside buffer | 处理器内部缓存地址翻译结果的小表 |
| 缺页 | page fault | 访问的页不在内存或权限不符时触发的一次异常 |
| 交换分区 | swap | 内存紧张时用来暂存被换出页面的磁盘区域 |
| 抖动 | thrashing | 内存不足导致页面反复换入换出、系统几乎不干活的状态 |
| 写时复制 | copy-on-write | 先共享同一批页面，某一方要写时才真正复制 |
| 进程间通信 | IPC, inter-process communication | 进程之间传递数据或消息的一整套机制 |
