"""
通知管理模块
负责发送 Windows Toast 通知和声音提醒
"""
import logging
import os
import time
from typing import Optional
from pathlib import Path
import winsound
from winotify import Notification, audio

logger = logging.getLogger(__name__)


class NotificationManager:
    """管理系统通知"""
    
    def __init__(self, sound_enabled: bool = True, sound_file: Optional[str] = None):
        """
        初始化通知管理器
        
        Args:
            sound_enabled: 是否启用声音提醒
            sound_file: 自定义声音文件路径
        """
        self.sound_enabled = sound_enabled
        self.sound_file = sound_file
        self.last_notification_time = 0
        self.cooldown = 10  # 默认冷却时间 5 分钟
        self.notify_callback = None
        
    def set_cooldown(self, seconds: int):
        """设置通知冷却时间（秒）"""
        self.cooldown = seconds
        logger.info(f"通知冷却时间设置为 {seconds} 秒")

    def set_notify_callback(self, callback):
        """设置外部通知回调（如系统托盘通知）"""
        self.notify_callback = callback
        
    def can_send_notification(self) -> bool:
        """检查是否可以发送通知（冷却时间检查）"""
        current_time = time.time()
        if current_time - self.last_notification_time >= self.cooldown:
            return True
        return False
    
    def send_notification(self, title: str, message: str, icon_path: Optional[str] = None):
        """
        发送 Windows Toast 通知
        
        Args:
            title: 通知标题
            message: 通知内容
            icon_path: 通知图标路径（可选）
        """
        # if not self.can_send_notification():
        #     logger.info("通知在冷却期内，跳过")
        #     return
        
        # 1. 如果配置了回调（推荐方式），优先使用
        if self.notify_callback:
            try:
                self.notify_callback(title, message)
                
                self.last_notification_time = time.time()
                logger.info(f"已通过托盘发送通知: {title}")
                
                # 在控制台也打印提醒（增加可见性）
                print("\n" + "=" * 60)
                print(f"🔔 {title}")
                print("-" * 60)
                print(message)
                print("=" * 60 + "\n")
                return
            except Exception as e:
                logger.error(f"托盘通知发送失败，尝试使用系统通知: {e}")
            
        try:
            toast = Notification(
                app_id="会议提醒助手",
                title=title,
                msg=message,
                duration="long",
                icon=icon_path if icon_path and os.path.exists(icon_path) else None
            )
            
            # 设置静音（不使用声音提醒）
            toast.set_audio(audio.Silent, loop=False)
            
            # 显示通知
            toast.show()
            
            self.last_notification_time = time.time()
            logger.info(f"已发送通知: {title}")
            logger.info(f"通知内容: {message}")
            
            # 在控制台也打印提醒（增加可见性）
            print("\n" + "=" * 60)
            print(f"🔔 {title}")
            print("-" * 60)
            print(message)
            print("=" * 60 + "\n")
                
        except Exception as e:
            logger.error(f"发送通知时出错: {e}", exc_info=True)
    
    def play_custom_sound(self):
        """播放自定义声音文件（已禁用）"""
        # 声音提醒功能已移除
        pass
    
    def send_meeting_alert(self, trigger_source: str, details: str = ""):
        """
        发送会议提醒通知
        
        Args:
            trigger_source: 触发来源（如 "麦克风占用" 或 "会议软件启动"）
            details: 详细信息
        """
        title = "📹 会议提醒"
        message = f"{trigger_source}\n\n{details}\n\n请记得开启会议记录！"
        
        self.send_notification(title, message)
    
    def enable_sound(self):
        """启用声音提醒"""
        self.sound_enabled = True
        logger.info("声音提醒已启用")
        
    def disable_sound(self):
        """禁用声音提醒"""
        self.sound_enabled = False
        logger.info("声音提醒已禁用")


if __name__ == "__main__":
    # 测试代码
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    manager = NotificationManager(sound_enabled=True)
    manager.set_cooldown(10)  # 测试用，设置 10 秒冷却
    
    print("测试通知系统...")
    
    # 测试会议提醒
    manager.send_meeting_alert(
        trigger_source="检测到麦克风被占用",
        details="应用程序: zoom.exe"
    )
    
    print("通知已发送！")
    
    # 测试冷却机制
    time.sleep(2)
    print("\n尝试在冷却期内再次发送（应该被阻止）...")
    manager.send_meeting_alert(
        trigger_source="测试冷却",
        details="这条通知不应该显示"
    )
    
    print("\n等待冷却期结束...")
    time.sleep(9)
    
    print("冷却期结束，再次发送通知...")
    manager.send_meeting_alert(
        trigger_source="冷却期结束",
        details="这条通知应该显示"
    )

