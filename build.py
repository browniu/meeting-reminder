"""
打包脚本
使用 PyInstaller 将应用打包成 exe 文件
"""
import os
import sys
import shutil
import subprocess
from pathlib import Path


def clean_build_dirs():
    """清理旧的构建目录"""
    dirs_to_clean = ['build', 'dist', '__pycache__']
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            print(f"清理目录: {dir_name}")
            shutil.rmtree(dir_name)
    
    # 清理 .spec 文件
    for spec_file in Path('.').glob('*.spec'):
        print(f"删除文件: {spec_file}")
        spec_file.unlink()


def build_exe():
    """构建可执行文件"""
    print("开始构建可执行文件...\n")
    
    # PyInstaller 命令参数
    cmd = [
        sys.executable, '-m', 'PyInstaller', # 使用当前 Python 解释器调用模块
        '--name=MeetingReminder',           # 程序名称
        '--onefile',                         # 打包成单个文件
        '--windowed',                        # 无控制台窗口（GUI 应用）
        '--icon=app.ico',                    # 使用应用图标
        '--clean',                           # 清理临时文件
        '--noconfirm',                       # 覆盖输出目录而不询问
        '--add-data=config.json;.',          # 包含配置文件
        '--add-data=app.ico;.',              # 包含图标文件
        'main.py'                            # 主程序文件
    ]
    
    print(f"执行命令: {' '.join(cmd)}\n")
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(result.stdout)
        print("\n✅ 构建成功！")
        print(f"可执行文件位置: {Path('dist/MeetingReminder.exe').absolute()}")
        return True
    except subprocess.CalledProcessError as e:
        print("\n❌ 构建失败！")
        print(e.stderr)
        return False


def create_release_package():
    """创建发布包"""
    print("\n创建发布包...\n")
    
    release_dir = Path('release')
    if release_dir.exists():
        shutil.rmtree(release_dir)
    
    release_dir.mkdir()
    
    # 复制可执行文件
    exe_file = Path('dist/MeetingReminder.exe')
    if exe_file.exists():
        shutil.copy(exe_file, release_dir / 'MeetingReminder.exe')
        print(f"✓ 已复制: MeetingReminder.exe")
    
    # 复制图标文件
    icon_file = Path('app.ico')
    if icon_file.exists():
        shutil.copy(icon_file, release_dir / 'app.ico')
        print(f"✓ 已复制: app.ico")

    # 复制配置文件
    config_file = Path('config.json')
    if config_file.exists():
        shutil.copy(config_file, release_dir / 'config.json')
        print(f"✓ 已复制: config.json")
    
    # 复制 README
    readme_file = Path('README.md')
    if readme_file.exists():
        shutil.copy(readme_file, release_dir / 'README.md')
        print(f"✓ 已复制: README.md")
    
    print(f"\n✅ 发布包已创建: {release_dir.absolute()}")


def main():
    """主函数"""
    print("=" * 60)
    print("会议提醒助手 - 构建脚本")
    print("=" * 60)
    print()
    
    # 检查是否安装了 PyInstaller
    try:
        subprocess.run([sys.executable, '-m', 'PyInstaller', '--version'], 
                      capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ 错误: 未安装 PyInstaller")
        print("请运行: pip install pyinstaller")
        sys.exit(1)
    
    # 清理旧文件
    clean_build_dirs()
    
    # 构建可执行文件
    if build_exe():
        # 创建发布包
        create_release_package()
        print("\n🎉 所有操作完成！")
    else:
        print("\n❌ 构建失败，请检查错误信息")
        sys.exit(1)


if __name__ == "__main__":
    main()

