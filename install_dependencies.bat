@echo off
chcp 65001 >nul
echo ================================================
echo 会议提醒助手 - 依赖安装脚本
echo ================================================
echo.

echo [1/3] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到 Python
    echo 请先安装 Python 3.8 或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version
echo ✓ Python 环境正常
echo.

echo [2/3] 升级 pip...
python -m pip install --upgrade pip
echo.

echo [3/3] 安装项目依赖...
pip install -r requirements.txt
echo.

if errorlevel 1 (
    echo ❌ 依赖安装失败
    echo 请检查网络连接或尝试使用国内镜像:
    echo pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    pause
    exit /b 1
)

echo.
echo ================================================
echo ✅ 所有依赖已成功安装！
echo ================================================
echo.
echo 现在可以运行程序:
echo   python main.py
echo.
echo 或者打包成 exe:
echo   python build.py
echo.
pause

