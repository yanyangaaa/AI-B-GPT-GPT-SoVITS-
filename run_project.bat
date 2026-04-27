@echo off
REM ===== Step 1: 检查虚拟环境是否存在 =====
if not exist venv (
    echo [INFO] 未检测到虚拟环境，正在创建...
    python -m venv venv
)

REM ===== Step 2: 激活虚拟环境 =====
call venv\Scripts\activate.bat

REM ===== Step 3: 安装依赖（自动读取 requirements.txt） =====
pip install -r requirements.txt

REM ===== Step 4: 运行 main.py =====
echo [INFO] 正在运行 main.py ...
python main.py

REM ===== Step 5: 程序结束后保持窗口 =====
echo.
echo [INFO] 程序已退出，按任意键关闭窗口...
pause >nul
