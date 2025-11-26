# 测试指南

## 🧪 测试各个模块

### 1. 测试麦克风监控模块

```bash
python microphone_monitor.py
```

**测试步骤**：
1. 运行脚本
2. 打开任意音频应用（如音乐播放器、视频会议等）
3. 观察控制台输出，应该看到检测到的应用名称

**预期输出**：
```
开始监控麦克风使用情况（按 Ctrl+C 停止）...
请尝试打开一个使用麦克风的应用程序

⚠️  检测到新的音频活动: zoom.exe
```

---

### 2. 测试进程监控模块

```bash
python process_monitor.py
```

**测试步骤**：
1. 运行脚本
2. 启动 Zoom、Teams 等会议软件
3. 观察控制台输出

**预期输出**：
```
开始监控会议软件进程（按 Ctrl+C 停止）...
监控进程: zoom.exe, Teams.exe, lark.exe, wework.exe, DingTalk.exe

⚠️  检测到会议软件启动: zoom.exe
```

---

### 3. 测试通知系统

```bash
python notification_manager.py
```

**测试步骤**：
1. 运行脚本
2. 应该立即看到 Windows Toast 通知
3. 测试冷却机制

**预期输出**：
```
测试通知系统...
通知已发送！

尝试在冷却期内再次发送（应该被阻止）...

等待冷却期结束...
冷却期结束，再次发送通知...
```

**预期看到**：
- Windows 右下角弹出 Toast 通知
- 听到系统通知声音（如果启用）

---

### 4. 测试系统托盘

```bash
python system_tray.py
```

**测试步骤**：
1. 运行脚本
2. 在系统托盘找到蓝色图标
3. 右键点击测试菜单功能

**预期看到**：
- 托盘区域显示蓝色麦克风图标
- 右键菜单包含：监控状态、测试通知、退出

---

### 5. 测试完整程序

```bash
python main.py
```

**测试步骤**：

#### 测试 1：麦克风监控
1. 启动程序
2. 打开任意使用音频的应用
3. 应该收到通知

#### 测试 2：进程监控
1. 确保会议软件未运行
2. 启动 Zoom/Teams 等
3. 应该收到通知

#### 测试 3：托盘菜单
1. 右键点击托盘图标
2. 测试"监控状态"开关
3. 测试"测试通知"功能
4. 测试"退出"功能

#### 测试 4：冷却机制
1. 触发一次通知
2. 5 分钟内重复触发
3. 应该不会收到新通知
4. 等待 5 分钟后再次触发
5. 应该收到通知

---

## 📋 功能测试清单

### 基础功能

- [ ] 程序可以正常启动
- [ ] 托盘图标正常显示
- [ ] 右键菜单可以打开
- [ ] 日志文件正常生成

### 麦克风监控

- [ ] 检测到音频应用启动
- [ ] 收到 Toast 通知
- [ ] 通知内容正确（包含应用名称）
- [ ] 冷却机制正常工作

### 进程监控

- [ ] 检测到 Zoom 启动
- [ ] 检测到 Teams 启动
- [ ] 检测到飞书启动
- [ ] 检测到企业微信启动
- [ ] 检测到钉钉启动

### 通知系统

- [ ] Toast 通知正常显示
- [ ] 通知标题正确
- [ ] 通知内容正确
- [ ] 声音提醒正常（如果启用）
- [ ] 冷却机制避免频繁通知

### 托盘功能

- [ ] 图标正确显示
- [ ] 菜单可以打开
- [ ] "监控状态"开关正常
- [ ] "测试通知"功能正常
- [ ] "退出"功能正常

### 配置管理

- [ ] 配置文件正常加载
- [ ] 配置文件正常保存
- [ ] 修改配置后生效
- [ ] 配置验证正常

---

## 🐛 问题排查

### 麦克风监控不工作

**检查项**：
1. 查看日志文件是否有错误
2. 确认音频驱动正常
3. 尝试以管理员身份运行
4. 检查 `pycaw` 库是否正确安装

**调试命令**：
```bash
python -c "from pycaw.pycaw import AudioUtilities; print(AudioUtilities.GetAllSessions())"
```

### 进程监控不工作

**检查项**：
1. 确认进程名称正确（包含 .exe）
2. 使用任务管理器查看实际进程名
3. 测试前关闭已运行的会议软件

**调试命令**：
```bash
python -c "import psutil; print([p.name() for p in psutil.process_iter()])"
```

### 通知不显示

**检查项**：
1. Windows 通知设置已启用
2. 不在勿扰模式
3. `winotify` 库正确安装

**调试命令**：
```bash
python -c "from winotify import Notification; toast = Notification(app_id='测试', title='测试', msg='这是测试'); toast.show()"
```

### 托盘图标不显示

**检查项**：
1. 检查任务栏设置
2. 点击 "^" 展开隐藏图标
3. `pystray` 库正确安装

---

## 📊 性能测试

### CPU 使用率测试

```bash
# Windows
# 1. 启动程序
python main.py

# 2. 打开任务管理器
# 3. 观察 python.exe 的 CPU 占用
# 4. 应该 < 1%
```

### 内存占用测试

```bash
# 在任务管理器中查看内存占用
# 应该在 30-50 MB 之间
```

### 响应时间测试

1. **麦克风监控响应**
   - 启动音频应用
   - 记录从启动到收到通知的时间
   - 应该在 3-5 秒内

2. **进程监控响应**
   - 启动会议软件
   - 记录从启动到收到通知的时间
   - 应该在 3-5 秒内

---

## 🔬 压力测试

### 频繁触发测试

```python
# 创建测试脚本 stress_test.py
import time
from notification_manager import NotificationManager

manager = NotificationManager(sound_enabled=False)
manager.set_cooldown(1)  # 设置短冷却时间用于测试

for i in range(100):
    manager.send_meeting_alert(
        trigger_source=f"测试 {i}",
        details="压力测试"
    )
    time.sleep(1.5)
    
print("压力测试完成")
```

运行测试：
```bash
python stress_test.py
```

**预期**：
- 程序不应崩溃
- CPU 占用应保持稳定
- 通知应正常显示

---

## 📝 测试报告模板

```
## 测试报告

**测试日期**：2025-11-24
**测试人员**：[姓名]
**测试环境**：
- 操作系统：Windows 11
- Python 版本：3.x.x
- 程序版本：v1.0

### 测试结果

| 功能 | 状态 | 备注 |
|------|------|------|
| 程序启动 | ✅ 通过 | - |
| 麦克风监控 | ✅ 通过 | - |
| 进程监控 | ✅ 通过 | - |
| 通知系统 | ✅ 通过 | - |
| 托盘功能 | ✅ 通过 | - |
| 配置管理 | ✅ 通过 | - |

### 发现的问题

1. [问题描述]
   - 严重程度：[低/中/高]
   - 复现步骤：[详细步骤]
   - 预期行为：[应该如何]
   - 实际行为：[实际如何]

### 性能数据

- CPU 使用率：< 1%
- 内存占用：45 MB
- 响应时间：3-4 秒

### 总结

[整体评价和建议]
```

---

## 🎯 自动化测试（未来计划）

计划使用 `pytest` 框架实现自动化测试：

```python
# test_microphone_monitor.py
import pytest
from microphone_monitor import MicrophoneMonitor

def test_monitor_initialization():
    monitor = MicrophoneMonitor()
    assert monitor is not None
    assert monitor.is_monitoring == False

def test_start_monitoring():
    monitor = MicrophoneMonitor()
    monitor.start_monitoring()
    assert monitor.is_monitoring == True

# 更多测试...
```

---

<div align="center">

**🧪 测试是保证软件质量的关键！**

如发现 bug，请提交 Issue

</div>

