@echo off
REM ==========================================================
REM  UI 自动化执行启动脚本
REM
REM  参数顺序:
REM    1. ENV       - 环境: prod / uat / debug
REM    2. RUN_TYPE  - 运行类型: 0=超密登录, 1=指定账号登录
REM    3. LEVEL     - 测试等级: P0 / P1 / P2 / P3 / P4
REM    4. TIMESTAMP - 时间戳 (可选，自动生成 if not provided)
REM
REM  示例:
REM    AgentUIRunner.bat prod 0 P0 20251103_163000
REM    AgentUIRunner.bat uat  1 P1
REM    AgentUIRunner.bat prod 0      20251103_163000
REM ==========================================================

REM 切换到脚本所在目录
cd /d "%~dp0"

REM ========== 解析参数 ==========
SET "ENV=%~1"
SET "RUN_TYPE=%~2"
SET "LEVEL=%~3"
SET "TIMESTAMP=%~4"

REM 设置默认值
IF "%ENV%"=="" (
    SET ENV=prod
)
IF "%RUN_TYPE%"=="" (
    SET RUN_TYPE=0
)
IF "%TIMESTAMP%"=="" (
    FOR /F %%I IN ('powershell -Command "Get-Date -Format yyyyMMdd_HHmmss"') DO SET TIMESTAMP=%%I
)

REM ========== 打印运行信息 ==========
echo.
echo ========================================
echo         UI Automation Runner
echo ========================================
echo ENV:       %ENV%
echo RUN_TYPE:  %RUN_TYPE%
IF "%LEVEL%"=="" (
    echo LEVEL: [未指定，执行全部用例]
) ELSE (
    echo LEVEL: %LEVEL%
)
echo TIMESTAMP: %TIMESTAMP%
echo ========================================
echo.

REM ========== 设置报告路径 ==========
SET "REPORT_PATH=%~dp0report"
echo Report path base: %REPORT_PATH%
echo.

REM ========== 执行 main.py ==========================
echo [Executing] python main.py %ENV% %RUN_TYPE% %LEVEL% %TIMESTAMP%
echo.

REM 执行测试
call python main.py %ENV% %RUN_TYPE% %LEVEL% %TIMESTAMP%
set PY_EXIT=%ERRORLEVEL%

echo.
if %PY_EXIT% equ 0 (
    echo [SUCCESS] 测试执行成功。
) else (
    echo [FAILED]  测试执行失败，退出码: %PY_EXIT%
    echo [Info]   继续 Jenkins 流程以复制结果文件。
)

REM ========== 结束 ==========
exit /b %PY_EXIT%