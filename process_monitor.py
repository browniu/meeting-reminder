"""
进程监控模块
监控指定的会议软件进程是否启动
"""
import logging
import psutil
from typing import List, Set, Optional

logger = logging.getLogger(__name__)


class ProcessMonitor:
    """监控指定进程的启动"""
    
    def __init__(self, monitored_processes: List[str]):
        """
        初始化进程监控器
        
        Args:
            monitored_processes: 要监控的进程名称列表（不区分大小写）
        """
        self.monitored_processes = [p.lower() for p in monitored_processes]
        self.last_running_processes: Set[str] = set()
        self.is_monitoring = False
        
    def get_running_processes(self) -> Set[str]:
        """获取当前运行中的被监控进程"""
        running = set()
        
        try:
            for proc in psutil.process_iter(['name']):
                try:
                    proc_name = proc.info['name']
                    if proc_name and proc_name.lower() in self.monitored_processes:
                        running.add(proc_name)
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass
                    
        except Exception as e:
            logger.error(f"获取运行进程时出错: {e}", exc_info=True)
            
        return running
    
    def check_new_processes(self) -> Optional[Set[str]]:
        """
        检查是否有新的被监控进程启动
        
        Returns:
            如果检测到新启动的进程，返回这些进程的集合
            否则返回 None
        """
        try:
            current_running = self.get_running_processes()
            
            # 检测新启动的进程
            new_processes = current_running - self.last_running_processes
            
            # 更新状态
            self.last_running_processes = current_running
            
            if new_processes:
                logger.info(f"检测到新启动的会议软件: {new_processes}")
                return new_processes
                
        except Exception as e:
            logger.error(f"检查进程时出错: {e}", exc_info=True)
            
        return None
    
    def start_monitoring(self):
        """开始监控"""
        self.is_monitoring = True
        # 初始化当前运行的进程列表
        self.last_running_processes = self.get_running_processes()
        logger.info(f"进程监控已启动，监控进程: {', '.join(self.monitored_processes)}")
        
    def stop_monitoring(self):
        """停止监控"""
        self.is_monitoring = False
        logger.info("进程监控已停止")
        
    def reset(self):
        """重置监控状态"""
        self.last_running_processes.clear()
        logger.debug("进程监控状态已重置")
        
    def update_monitored_processes(self, processes: List[str]):
        """更新要监控的进程列表"""
        self.monitored_processes = [p.lower() for p in processes]
        logger.info(f"更新监控进程列表: {', '.join(self.monitored_processes)}")


if __name__ == "__main__":
    # 测试代码
    import time
    
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    test_processes = [
        "zoom.exe",
        "Teams.exe",
        "lark.exe",
        "wework.exe",
        "DingTalk.exe"
    ]
    
    monitor = ProcessMonitor(test_processes)
    monitor.start_monitoring()
    
    print("开始监控会议软件进程（按 Ctrl+C 停止）...")
    print(f"监控进程: {', '.join(test_processes)}\n")
    
    try:
        while True:
            new_procs = monitor.check_new_processes()
            if new_procs:
                print(f"⚠️  检测到会议软件启动: {', '.join(new_procs)}")
            time.sleep(3)
    except KeyboardInterrupt:
        print("\n监控已停止")
        monitor.stop_monitoring()

