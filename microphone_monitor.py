"""
麦克风占用监控模块
使用 Windows Audio Session API (WASAPI) 监控麦克风使用情况
"""
import logging
from typing import Optional, Set
from pycaw.pycaw import AudioUtilities, IAudioSessionManager2
from comtypes import CLSCTX_ALL, CoInitialize, CoUninitialize
import time

logger = logging.getLogger(__name__)


class MicrophoneMonitor:
    """监控系统麦克风占用状态"""
    
    def __init__(self):
        self.last_active_apps: Set[str] = set()
        self.is_monitoring = False
        self.com_initialized = False
        
    def get_active_audio_sessions(self) -> Set[str]:
        """获取当前正在使用音频设备的应用程序名称"""
        active_apps = set()
        
        try:
            # 初始化 COM（如果还未初始化）
            if not self.com_initialized:
                try:
                    CoInitialize()
                    self.com_initialized = True
                    logger.debug("COM 接口已初始化")
                except Exception as e:
                    logger.warning(f"COM 初始化警告（可能已初始化）: {e}")
            
            # 获取所有音频设备
            sessions = AudioUtilities.GetAllSessions()
            
            for session in sessions:
                if session.Process and session.Process.name():
                    # 检查音频会话是否处于活动状态
                    volume = session.SimpleAudioVolume
                    if volume:
                        process_name = session.Process.name()
                        
                        # 获取音频流状态
                        state = session.State
                        # State == 1 表示音频流处于活动状态
                        if state == 1:
                            active_apps.add(process_name)
                            logger.debug(f"检测到活动音频会话: {process_name}")
                            
        except Exception as e:
            logger.error(f"获取音频会话时出错: {e}", exc_info=True)
            
        return active_apps
    
    def check_microphone_usage(self) -> Optional[Set[str]]:
        """
        检查麦克风使用情况
        
        Returns:
            如果检测到新的应用程序开始使用音频，返回这些应用程序的集合
            否则返回 None
        """
        try:
            current_active_apps = self.get_active_audio_sessions()
            
            # 检测新增的活动应用（可能是开始使用麦克风的应用）
            new_active_apps = current_active_apps - self.last_active_apps
            
            # 更新上次检查的状态
            self.last_active_apps = current_active_apps
            
            if new_active_apps:
                logger.info(f"检测到新的音频活动应用: {new_active_apps}")
                return new_active_apps
                
        except Exception as e:
            logger.error(f"检查麦克风使用情况时出错: {e}", exc_info=True)
            
        return None
    
    def start_monitoring(self):
        """开始监控"""
        self.is_monitoring = True
        logger.info("麦克风监控已启动")
        
    def stop_monitoring(self):
        """停止监控"""
        self.is_monitoring = False
        
        # 清理 COM 初始化
        if self.com_initialized:
            try:
                CoUninitialize()
                self.com_initialized = False
                logger.debug("COM 接口已清理")
            except Exception as e:
                logger.warning(f"COM 清理警告: {e}")
        
        logger.info("麦克风监控已停止")
        
    def reset(self):
        """重置监控状态"""
        self.last_active_apps.clear()
        logger.debug("监控状态已重置")


if __name__ == "__main__":
    # 测试代码
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    monitor = MicrophoneMonitor()
    monitor.start_monitoring()
    
    print("开始监控麦克风使用情况（按 Ctrl+C 停止）...")
    print("请尝试打开一个使用麦克风的应用程序\n")
    
    try:
        while True:
            new_apps = monitor.check_microphone_usage()
            if new_apps:
                print(f"⚠️  检测到新的音频活动: {', '.join(new_apps)}")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\n监控已停止")
        monitor.stop_monitoring()

