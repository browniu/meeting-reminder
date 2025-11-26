"""
会议提醒助手 - 主程序
监控麦克风占用和会议软件进程，提醒用户开启会议记录
"""
import sys
import logging
import threading
import time
from pathlib import Path

# 导入自定义模块
from config_manager import ConfigManager
from microphone_monitor import MicrophoneMonitor
from process_monitor import ProcessMonitor
from notification_manager import NotificationManager
from system_tray import SystemTray


class MeetingReminderApp:
    """会议提醒助手主应用"""
    
    def __init__(self):
        """初始化应用程序"""
        # 设置日志
        self.setup_logging()
        
        # 加载配置
        self.config = ConfigManager("config.json")
        
        # 初始化各个组件
        # 1. 先初始化系统托盘
        self.system_tray = SystemTray("会议提醒助手")
        self.system_tray.set_exit_callback(self.on_exit)
        
        # 2. 初始化通知管理器，并传入托盘的通知回调
        self.notification_manager = NotificationManager(
            sound_enabled=self.config.is_sound_enabled(),
            sound_file=self.config.get_sound_file()
        )
        self.notification_manager.set_cooldown(self.config.get_notification_cooldown())
        self.notification_manager.set_notify_callback(self.system_tray.notify)
        
        self.microphone_monitor = MicrophoneMonitor()
        self.process_monitor = ProcessMonitor(self.config.get_monitored_processes())
        
        # 监控线程
        self.monitoring_thread = None
        self.should_stop = False
        
        logger.info("会议提醒助手初始化完成")
    
    def setup_logging(self):
        """设置日志系统"""
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        
        # 同时输出到文件和控制台
        logging.basicConfig(
            level=logging.INFO,
            format=log_format,
            handlers=[
                logging.FileHandler('meeting_reminder.log', encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        
        global logger
        logger = logging.getLogger(__name__)
    
    def monitoring_loop(self):
        """监控循环（在独立线程中运行）"""
        logger.info("监控循环已启动")
        
        # 启动监控器
        if self.config.is_microphone_monitor_enabled():
            self.microphone_monitor.start_monitoring()
        
        if self.config.is_process_monitor_enabled():
            self.process_monitor.start_monitoring()
        
        check_interval = self.config.get_check_interval()
        
        while not self.should_stop:
            try:
                # 只在托盘图标显示为监控状态时进行检查
                if self.system_tray.is_monitoring:
                    # 检查麦克风占用
                    if self.config.is_microphone_monitor_enabled():
                        new_audio_apps = self.microphone_monitor.check_microphone_usage()
                        if new_audio_apps:
                            self.handle_microphone_event(new_audio_apps)
                    
                    # 检查会议软件进程
                    if self.config.is_process_monitor_enabled():
                        new_processes = self.process_monitor.check_new_processes()
                        if new_processes:
                            self.handle_process_event(new_processes)
                
                # 等待下一次检查
                time.sleep(check_interval)
                
            except Exception as e:
                logger.error(f"监控循环出错: {e}", exc_info=True)
                time.sleep(check_interval)
        
        logger.info("监控循环已停止")
    
    def handle_microphone_event(self, apps: set):
        """
        处理麦克风占用事件
        
        Args:
            apps: 开始使用音频的应用程序集合
        """
        logger.info(f"麦克风事件: {apps}")
        
        if self.config.is_notification_enabled():
            apps_str = '、'.join(apps)
            self.notification_manager.send_meeting_alert(
                trigger_source="🎤 检测到音频活动",
                details=f"应用程序: {apps_str}\n可能有会议正在进行"
            )
    
    def handle_process_event(self, processes: set):
        """
        处理会议软件进程启动事件
        
        Args:
            processes: 新启动的进程集合
        """
        logger.info(f"进程启动事件: {processes}")
        
        if self.config.is_notification_enabled():
            procs_str = '、'.join(processes)
            self.notification_manager.send_meeting_alert(
                trigger_source="💻 检测到会议软件启动",
                details=f"进程: {procs_str}\n即将开始会议"
            )
    
    def on_exit(self):
        """退出应用程序时的清理操作"""
        logger.info("正在退出应用程序...")
        self.should_stop = True
        
        # 停止监控器
        self.microphone_monitor.stop_monitoring()
        self.process_monitor.stop_monitoring()
        
        # 保存配置
        self.config.save_config()
        
        logger.info("应用程序已退出")
        sys.exit(0)
    
    def run(self):
        """运行应用程序"""
        logger.info("启动会议提醒助手...")
        
        # 在独立线程中启动监控循环
        self.monitoring_thread = threading.Thread(
            target=self.monitoring_loop,
            daemon=True
        )
        self.monitoring_thread.start()
        
        # 运行系统托盘（主线程，阻塞）
        self.system_tray.run()


def main():
    """主入口函数"""
    try:
        app = MeetingReminderApp()
        app.run()
    except KeyboardInterrupt:
        logger.info("接收到键盘中断，退出程序")
        sys.exit(0)
    except Exception as e:
        logger.error(f"应用程序异常退出: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

