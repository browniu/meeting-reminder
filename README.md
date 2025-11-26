# 会议提醒助手

<div align="center">

**一个轻量级的 Windows 11 会议提醒工具**

监控麦克风占用和会议软件启动，及时提醒开启会议记录

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%2011-brightgreen.svg)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## 📋 功能特性

- 🎤 **麦克风监控**：实时检测系统麦克风占用状态
- 💻 **进程监控**：监控主流会议软件启动（Zoom、Teams、飞书、企业微信、钉钉）
- 🔔 **智能提醒**：Windows Toast 通知 + 可选声音提醒
- ⏱️ **冷却机制**：避免频繁通知打扰（默认 5 分钟冷却）
- 🎯 **托盘常驻**：轻量级后台运行，系统托盘图标控制
- ⚙️ **灵活配置**：JSON 配置文件，自定义监控行为

---

## 🚀 快速开始

### 方式一：直接使用（推荐）

1. **下载发布包**
   - 从 `release` 目录下载最新版本
   - 解压到任意目录

2. **运行程序**
   ```
   双击 MeetingReminder.exe
   ```

3. **查看托盘图标**
   - 程序启动后会在系统托盘显示蓝色图标
   - 右键点击图标可查看菜单选项

### 方式二：从源码运行

#### 前置要求

- Windows 11（或 Windows 10）
- Python 3.8 或更高版本
- pip 包管理器

#### 安装步骤

1. **克隆或下载代码**
   ```bash
   cd example/meetingReminder
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **运行程序**
   ```bash
   python main.py
   ```

---

## 📦 自行打包

如果需要从源码构建可执行文件：

1. **安装打包工具**
   ```bash
   pip install pyinstaller
   ```

2. **运行打包脚本**
   ```bash
   python build.py
   ```

3. **查看输出**
   - 可执行文件：`dist/MeetingReminder.exe`
   - 发布包：`release/` 目录

---

## ⚙️ 配置说明

编辑 `config.json` 文件自定义行为：

```json
{
  "check_interval": 3,                    // 检查间隔（秒）
  "sound_enabled": true,                  // 是否启用声音提醒
  "notification_enabled": true,           // 是否启用通知
  "microphone_monitor_enabled": true,     // 是否启用麦克风监控
  "process_monitor_enabled": true,        // 是否启用进程监控
  "monitored_processes": [                // 监控的进程列表
    "zoom.exe",
    "Teams.exe",
    "lark.exe",
    "wework.exe",
    "DingTalk.exe"
  ],
  "notification_cooldown": 300,           // 通知冷却时间（秒）
  "sound_file": "alert.wav"               // 自定义声音文件（可选）
}
```

### 配置项说明

| 配置项 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| `check_interval` | 整数 | 3 | 监控检查间隔（秒），建议 2-5 秒 |
| `sound_enabled` | 布尔 | true | 启用声音提醒 |
| `notification_enabled` | 布尔 | true | 启用 Toast 通知 |
| `microphone_monitor_enabled` | 布尔 | true | 启用麦克风占用监控 |
| `process_monitor_enabled` | 布尔 | true | 启用进程监控 |
| `monitored_processes` | 数组 | 见上 | 要监控的会议软件进程名称列表 |
| `notification_cooldown` | 整数 | 300 | 通知冷却时间（秒），避免频繁提醒 |
| `sound_file` | 字符串 | alert.wav | 自定义声音文件路径（WAV 格式） |

---

## 🎯 使用场景

### 场景 1：Zoom 会议
1. 打开 Zoom 客户端 → **立即收到提醒**
2. 点击"加入会议"开始使用麦克风 → **再次收到提醒**
3. 及时开启录屏或会议记录功能

### 场景 2：Teams 在线会议
1. Teams 加入会议并使用麦克风
2. 工具检测到音频活动
3. 通知提醒开启会议记录

### 场景 3：飞书/企业微信视频会议
同样适用于飞书、企业微信、钉钉等国内主流会议软件

---

## 🔧 系统托盘菜单

右键点击托盘图标可访问以下功能：

- ✅ **监控状态**：开启/暂停监控（带勾选框）
- 🔔 **测试通知**：发送测试通知查看效果
- 🚪 **退出**：关闭应用程序

---

## 📝 日志文件

程序运行时会生成日志文件：`meeting_reminder.log`

日志内容包括：
- 监控状态变化
- 检测到的事件
- 通知发送记录
- 错误和异常信息

---

## 🐛 常见问题

### Q1: 程序无法启动？
**A:** 检查是否安装了所有依赖项：
```bash
pip install -r requirements.txt
```

### Q2: 没有收到通知？
**A:** 确认以下设置：
1. Windows 通知设置已启用
2. `config.json` 中 `notification_enabled` 为 `true`
3. 查看日志文件确认是否检测到事件

### Q3: 托盘图标不显示？
**A:** 
1. 检查任务栏设置 → 通知区域 → 选择显示哪些图标
2. 确保 `pystray` 库正确安装

### Q4: 麦克风监控不工作？
**A:**
1. 确保 `pycaw` 和 `comtypes` 正确安装
2. 检查 Windows 音频权限设置
3. 查看日志文件中的错误信息

### Q5: 如何添加监控其他会议软件？
**A:** 编辑 `config.json`，在 `monitored_processes` 数组中添加进程名称（需要 `.exe` 后缀）

---

## 🏗️ 项目结构

```
meetingReminder/
├── main.py                      # 主程序入口
├── config_manager.py            # 配置管理模块
├── microphone_monitor.py        # 麦克风监控模块
├── process_monitor.py           # 进程监控模块
├── notification_manager.py      # 通知管理模块
├── system_tray.py              # 系统托盘模块
├── config.json                 # 配置文件
├── requirements.txt            # Python 依赖
├── build.py                    # 打包脚本
├── README.md                   # 项目文档
└── meeting_reminder.log        # 日志文件（运行时生成）
```

---

## 🔬 技术栈

- **语言**：Python 3.8+
- **GUI**：pystray（系统托盘）
- **通知**：winotify（Windows Toast）
- **音频监控**：pycaw（Windows Audio API）
- **进程监控**：psutil
- **打包**：PyInstaller

---

## 📄 依赖说明

| 库名 | 版本 | 用途 |
|------|------|------|
| pystray | 0.19.5 | 系统托盘图标 |
| Pillow | 10.1.0 | 图像处理（托盘图标） |
| psutil | 5.9.6 | 进程监控 |
| pycaw | 20231124 | Windows 音频 API |
| comtypes | 1.4.1 | COM 接口（音频） |
| winotify | 1.1.0 | Windows Toast 通知 |
| pywin32 | 306 | Windows API |

---

## 🛡️ 隐私说明

本工具：
- ✅ **完全本地运行**，无需网络连接
- ✅ **不收集任何用户数据**
- ✅ **不上传任何信息**
- ✅ 仅监控本地进程和音频状态
- ✅ 开源代码，可自行审查

---

## 🎯 开发计划

- [ ] 添加自定义通知模板
- [ ] 支持多语言界面
- [ ] GUI 配置界面
- [ ] 自动启动设置
- [ ] 更多会议软件支持
- [ ] macOS/Linux 版本

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📜 许可证

MIT License - 详见 LICENSE 文件

---

## 👨‍💻 作者

开发于 2025 年

---

## 📮 联系方式

如有问题或建议，请通过以下方式联系：

- 📧 提交 GitHub Issue
- 💬 讨论区留言

---

<div align="center">

**⭐ 如果这个工具对你有帮助，欢迎给个 Star！**

Made with ❤️ for better meeting management

</div>

