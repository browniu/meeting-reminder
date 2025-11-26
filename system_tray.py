"""
系统托盘模块
创建常驻系统托盘的图标和菜单
"""
import logging
import os
import sys
from typing import Callable, Optional
from PIL import Image, ImageDraw
import pystray
from pystray import MenuItem as item

logger = logging.getLogger(__name__)


class SystemTray:
    """系统托盘管理器"""
    
    def __init__(self, app_name: str = "会议提醒助手"):
        """
        初始化系统托盘
        
        Args:
            app_name: 应用程序名称
        """
        self.app_name = app_name
        self.icon: Optional[pystray.Icon] = None
        self.on_exit_callback: Optional[Callable] = None
        self.is_monitoring = False
        
    def create_icon_image(self) -> Image.Image:
        """创建托盘图标图像"""
        # 1. 尝试加载 app.ico 图标文件
        icon_path = "app.ico"
        
        # 如果运行在 PyInstaller 打包环境中，修正路径
        if hasattr(sys, '_MEIPASS'):
            icon_path = os.path.join(sys._MEIPASS, "app.ico")
            
        if os.path.exists(icon_path):
            try:
                return Image.open(icon_path)
            except Exception as e:
                logger.error(f"无法加载图标文件: {e}")

        # 2. 如果加载失败，回退到绘制默认图标
        # 创建一个简单的图标（64x64 蓝色圆圈，中间有麦克风符号）
        width = 64
        height = 64
        
        image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        dc = ImageDraw.Draw(image)
        
        # 绘制圆形背景
        dc.ellipse(
            (4, 4, width - 4, height - 4),
            fill=(52, 152, 219, 255),  # 蓝色
            outline=(41, 128, 185, 255)
        )
        
        # 绘制简单的麦克风符号（椭圆 + 线条）
        # 麦克风头部
        dc.ellipse(
            (24, 16, 40, 36),
            fill=(255, 255, 255, 255),
            outline=(255, 255, 255, 255)
        )
        
        # 麦克风底座
        dc.rectangle(
            (30, 36, 34, 42),
            fill=(255, 255, 255, 255)
        )
        
        # 麦克风底部横线
        dc.line(
            (20, 42, 44, 42),
            fill=(255, 255, 255, 255),
            width=2
        )
        
        return image
    
    def create_menu(self) -> tuple:
        """创建托盘菜单"""
        return (
            item(
                '监控状态',
                self.toggle_monitoring,
                checked=lambda item: self.is_monitoring,
                default=True
            ),
            item(
                '测试通知',
                self.test_notification
            ),
            pystray.Menu.SEPARATOR,
            item(
                '退出',
                self.quit_application
            ),
        )
    
    def toggle_monitoring(self, icon, item):
        """切换监控状态"""
        self.is_monitoring = not self.is_monitoring
        status = "启动" if self.is_monitoring else "停止"
        logger.info(f"监控已{status}")
        
        # 更新图标标题显示当前状态
        if self.icon:
            self.icon.title = f"{self.app_name} - {'运行中' if self.is_monitoring else '已暂停'}"
    
    def test_notification(self, icon, item):
        """测试通知功能"""
        logger.info("用户触发测试通知")
        # 这里可以调用通知管理器发送测试通知
        # 实际实现会在主程序中连接
    
    def quit_application(self, icon, item):
        """退出应用程序"""
        logger.info("用户请求退出应用")
        if self.icon:
            self.icon.stop()
        
        if self.on_exit_callback:
            self.on_exit_callback()
    
    def set_exit_callback(self, callback: Callable):
        """设置退出回调函数"""
        self.on_exit_callback = callback
    
    def run(self):
        """运行托盘图标（阻塞）"""
        try:
            self.icon = pystray.Icon(
                self.app_name,
                self.create_icon_image(),
                self.app_name,
                self.create_menu()
            )
            
            self.is_monitoring = True
            self.icon.title = f"{self.app_name} - 运行中"
            
            logger.info(f"{self.app_name}托盘图标已启动")
            self.icon.run()
            
        except Exception as e:
            logger.error(f"运行托盘图标时出错: {e}", exc_info=True)
    
    def stop(self):
        """停止托盘图标"""
        if self.icon:
            self.icon.stop()
            logger.info("托盘图标已停止")
    
    def notify(self, title: str, message: str):
        """显示托盘通知气泡"""
        if self.icon:
            try:
                self.icon.notify(message, title)
            except Exception as e:
                logger.error(f"显示托盘通知时出错: {e}", exc_info=True)


if __name__ == "__main__":
    # 测试代码
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    tray = SystemTray("会议提醒助手")
    
    def on_exit():
        print("应用程序正在退出...")
    
    tray.set_exit_callback(on_exit)
    
    print("系统托盘图标已创建，请在系统托盘中查看")
    print("右键点击图标查看菜单")
    
    tray.run()

