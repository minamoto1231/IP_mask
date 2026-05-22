# 网络和IP地址计算器

![License](https://img.shields.io/badge/license-MIT-blue)
![Platform](https://img.shields.io/badge/platform-Windows-blue)

一个功能全面的客户端网络与 IP 地址计算工具，基于 HTML/CSS/JavaScript 构建，使用 **PyWebView** 封装为原生 Windows 桌面应用。无需浏览器，开箱即用。

## 功能模块

### 1. 网络和IP地址计算器

输入 IP 地址和子网掩码（支持 CIDR 或点分十进制），快速计算：

- 网络地址 / 广播地址
- 可用主机范围
- 子网掩码（十进制 + 二进制）
- 通配符掩码（十进制 + 二进制）
- CIDR 前缀长度
- IP 地址总数与可用主机数
- IP 地址分类（A/B/C/D/E 类）
- 公网 / 私网地址判断

### 2. 子网掩码转换器

CIDR 前缀、点分十进制、二进制三种格式相互转换：

- 支持 `/0` ~ `/32` 任意前缀长度
- 自动补全点分十进制掩码
- 显示通配符掩码及其二进制形式
- 一键列出所有有效子网掩码表（CIDR /0 ~ /32）

### 3. 数值进制转换器

在二进制、八进制、十进制、十六进制之间任意互转：

- 支持超大整数（BigInt）
- 显示二进制 4 位分组
- 显示字节拆分（Hex + Binary）
- 显示 ASCII 字符（可打印字符范围）
- 显示比特数、字节数、位宽最大值

### 4. 进制转换器

IPv4 地址和任意十进制数转二进制、八进制、十六进制：

- IP 地址逐段二进制 / 八进制 / 十六进制显示
- 任意十进制数的多进制转换
- IP 地址与数值同时转换

### 5. VLSM 子网规划工具

可变长子网掩码（VLSM）自动规划：

- 输入主网络和各部门所需主机数
- 自动按主机数降序分配子网
- 显示每个子网的网络地址、广播地址、掩码、CIDR
- 显示可用 IP 范围与剩余容量
- 可视化展示子网分配（颜色编码进度条）

## 快速开始

### 方式一：直接运行 EXE（推荐）

1. 从 [Releases](../../releases) 下载 `IPCalculator.exe`
2. 双击运行，无需安装，无需浏览器

**系统要求：** Windows 10 或更高版本（如使用 IE 内核渲染则支持 Windows 7+）

### 方式二：从源码运行

#### 前置条件

- Python 3.8+
- pip

#### 安装依赖

```bash
pip install pywebview
```

#### 运行

```bash
python ip_calculator.py
```

## 打包为 EXE

```bash
pip install pyinstaller pywebview
pyinstaller --onefile --windowed --name "IPCalculator" --add-data "index.html;." --hidden-import webview --hidden-import webview.platforms.edgechromium --hidden-import webview.platforms.mshtml ip_calculator.py
```

输出文件位于 `dist/IPCalculator.exe`。

## 技术栈

| 技术 | 用途 |
|------|------|
| HTML / CSS / JavaScript | 核心应用逻辑与界面 |
| PyWebView | 原生 Windows 桌面窗口封装 |
| PyInstaller | 打包为单文件 EXE |
| WebView2 / MSHTML | Web 渲染引擎（自动降级） |

## 项目结构

```
IP_mask/
├── dist/
│   └── IPCalculator.exe      # 可执行文件
├── index.html                # 主应用（所有功能）
├── ip_calculator.py          # Python 桌面启动器
├── .gitignore
└── README.md
```

## 开源许可

本项目基于 MIT 许可证开源。
