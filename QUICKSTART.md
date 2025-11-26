# ⚡ 快速开始指南

## 🚀 5 分钟上手

### 步骤 1：安装 Python（如已安装可跳过）

1. 访问 [Python 官网](https://www.python.org/downloads/)
2. 下载 Python 3.8 或更高版本
3. 安装时**勾选** "Add Python to PATH"

### 步骤 2：安装依赖

双击运行：
```
install_dependencies.bat
```

或手动执行：
```bash
pip install -r requirements.txt
```

### 步骤 3：启动程序

双击运行：
```
run.bat
```

或手动执行：
```bash
python main.py
```

### 步骤 4：测试功能

1. 在系统托盘（任务栏右下角）找到蓝色图标
2. 右键点击 → 选择"测试通知"
3. 应该会弹出通知

---

## 🎯 测试监控功能

### 测试麦克风监控

1. 打开任意使用麦克风的应用（如语音聊天）
2. 等待 3-5 秒
3. 应该收到通知

### 测试进程监控

1. 启动 Zoom、Teams 等会议软件
2. 应该立即收到通知

---

## ⚙️ 快速配置

编辑 `config.json` 调整行为：

```json
{
  "check_interval": 3,              // 检查间隔（秒）
  "sound_enabled": true,            // 声音提醒
  "notification_cooldown": 300      // 冷却时间（秒）
}
```

---

## 📦 打包成 exe（可选）

如果想要独立运行的 exe 文件：

```bash
# 安装打包工具
pip install pyinstaller

# 运行打包脚本
python build.py
```

生成的文件在 `dist/MeetingReminder.exe`

---

## 🆘 遇到问题？

### 问题：程序闪退
**解决**：运行 `install_dependencies.bat` 安装依赖

### 问题：收不到通知
**解决**：
1. 检查 Windows 通知设置是否启用
2. 右键托盘图标点击"测试通知"

### 问题：托盘图标不显示
**解决**：点击任务栏"^"展开隐藏图标

---

## 📚 更多帮助

- 详细说明：查看 `README.md`
- 使用指南：查看 `USAGE.md`
- 日志文件：`meeting_reminder.log`

---

<div align="center">

**🎉 就这么简单！现在你可以安心开会，不会忘记录屏了！**

</div>

