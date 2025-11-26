"""
测试 Windows Toast 通知
用于诊断通知是否能正常显示
"""
import time
from winotify import Notification, audio

print("=" * 60)
print("测试 Windows Toast 通知")
print("=" * 60)
print()

# 测试 1: 基础通知
print("[测试 1] 发送基础通知...")
try:
    toast = Notification(
        app_id="会议提醒助手",
        title="🔔 测试通知",
        msg="这是一条测试通知，如果你能看到这条消息，说明通知功能正常！",
        duration="long"
    )
    toast.set_audio(audio.Default, loop=False)
    toast.show()
    print("✅ 基础通知已发送")
    print("   请查看屏幕右下角是否弹出通知")
except Exception as e:
    print(f"❌ 基础通知发送失败: {e}")

print()
time.sleep(3)

# 测试 2: 会议提醒通知
print("[测试 2] 发送会议提醒通知...")
try:
    toast = Notification(
        app_id="会议提醒助手",
        title="📹 会议提醒",
        msg="🎤 检测到音频活动\n\n应用程序: xiezuo.exe\n可能有会议正在进行\n\n请记得开启会议记录！",
        duration="long"
    )
    toast.set_audio(audio.Default, loop=False)
    toast.show()
    print("✅ 会议提醒通知已发送")
    print("   请查看屏幕右下角是否弹出通知")
except Exception as e:
    print(f"❌ 会议提醒通知发送失败: {e}")

print()
print("=" * 60)
print("测试完成！")
print("=" * 60)
print()
print("如果没有看到通知，请检查：")
print("1. Windows 设置 → 系统 → 通知")
print("2. 确保'通知'已开启")
print("3. 确保'专注助手'未开启")
print("4. 查看'操作中心'（Win+A）是否有通知")
print()
input("按回车键退出...")

