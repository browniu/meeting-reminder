"""
配置管理模块
负责加载和保存应用程序配置
"""
import json
import logging
from pathlib import Path
from typing import Any, Dict

logger = logging.getLogger(__name__)


class ConfigManager:
    """配置管理器"""
    
    DEFAULT_CONFIG = {
        "check_interval": 3,
        "sound_enabled": True,
        "notification_enabled": True,
        "microphone_monitor_enabled": True,
        "process_monitor_enabled": True,
        "monitored_processes": [
            "zoom.exe",
            "Teams.exe",
            "lark.exe",
            "wework.exe",
            "DingTalk.exe"
        ],
        "notification_cooldown": 300,
        "sound_file": "alert.wav"
    }
    
    def __init__(self, config_file: str = "config.json"):
        """
        初始化配置管理器
        
        Args:
            config_file: 配置文件路径
        """
        self.config_file = Path(config_file)
        self.config: Dict[str, Any] = {}
        self.load_config()
    
    def load_config(self):
        """加载配置文件"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
                logger.info(f"配置文件已加载: {self.config_file}")
            else:
                logger.warning(f"配置文件不存在，使用默认配置: {self.config_file}")
                self.config = self.DEFAULT_CONFIG.copy()
                self.save_config()
                
            # 确保所有默认配置项都存在
            for key, value in self.DEFAULT_CONFIG.items():
                if key not in self.config:
                    self.config[key] = value
                    
        except Exception as e:
            logger.error(f"加载配置文件时出错: {e}, 使用默认配置", exc_info=True)
            self.config = self.DEFAULT_CONFIG.copy()
    
    def save_config(self):
        """保存配置文件"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            logger.info(f"配置已保存: {self.config_file}")
        except Exception as e:
            logger.error(f"保存配置文件时出错: {e}", exc_info=True)
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置项
        
        Args:
            key: 配置项键名
            default: 默认值
            
        Returns:
            配置项的值
        """
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any):
        """
        设置配置项
        
        Args:
            key: 配置项键名
            value: 配置项的值
        """
        self.config[key] = value
        logger.debug(f"配置项已更新: {key} = {value}")
    
    def get_check_interval(self) -> int:
        """获取检查间隔（秒）"""
        return self.get("check_interval", 3)
    
    def is_sound_enabled(self) -> bool:
        """是否启用声音提醒"""
        return self.get("sound_enabled", True)
    
    def is_notification_enabled(self) -> bool:
        """是否启用通知"""
        return self.get("notification_enabled", True)
    
    def is_microphone_monitor_enabled(self) -> bool:
        """是否启用麦克风监控"""
        return self.get("microphone_monitor_enabled", True)
    
    def is_process_monitor_enabled(self) -> bool:
        """是否启用进程监控"""
        return self.get("process_monitor_enabled", True)
    
    def get_monitored_processes(self) -> list:
        """获取要监控的进程列表"""
        return self.get("monitored_processes", [])
    
    def get_notification_cooldown(self) -> int:
        """获取通知冷却时间（秒）"""
        return self.get("notification_cooldown", 300)
    
    def get_sound_file(self) -> str:
        """获取声音文件路径"""
        return self.get("sound_file", "alert.wav")


if __name__ == "__main__":
    # 测试代码
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    config = ConfigManager("test_config.json")
    
    print("当前配置:")
    print(json.dumps(config.config, indent=2, ensure_ascii=False))
    
    print(f"\n检查间隔: {config.get_check_interval()} 秒")
    print(f"声音提醒: {'启用' if config.is_sound_enabled() else '禁用'}")
    print(f"麦克风监控: {'启用' if config.is_microphone_monitor_enabled() else '禁用'}")
    print(f"进程监控: {'启用' if config.is_process_monitor_enabled() else '禁用'}")
    print(f"监控的进程: {', '.join(config.get_monitored_processes())}")
    
    # 清理测试文件
    import os
    if os.path.exists("test_config.json"):
        os.remove("test_config.json")
        print("\n测试配置文件已删除")

