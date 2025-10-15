@echo off
REM ==========================================================
REM  UI 自动化执行启动脚本
REM  用法:
REM    AgentUIRunner.bat [LEVEL] [TIMESTAMP]
REM  示例:
REM    AgentUIRunner.bat P0 20251010_123000
REM    AgentUIRunner.bat P1 20251010_123000
REM ==========================================================

REM Change to the directory where the script is located
cd /d "%~dp0"

REM 检查并设置时间戳
IF "%1"=="" (
    FOR /F %%I IN ('powershell -Command "Get-Date -Format yyyyMMdd_HHmmss"') DO SET TIMESTAMP=%%I
) ELSE (
    SET TIMESTAMP=%1
)

REM 检查是否传入等级参数 (P0 / P1 / P2)
IF "%2"=="" (
    SET LEVEL=
) ELSE (
    SET LEVEL=%2
)

echo ========================================
echo TIMESTAMP: %TIMESTAMP%
IF "%LEVEL%"=="" (
    echo LEVEL: [未指定，执行全部用例]
) ELSE (
    echo LEVEL: %LEVEL%
)
echo ========================================

REM 设置报告路径
SET "REPORT_PATH=%~dp0report"
echo Report path: %REPORT_PATH%

REM 执行 main.py（不使用 start）
IF "%LEVEL%"=="" (
    echo Run: python main.py %TIMESTAMP%
    python main.py %TIMESTAMP%
) ELSE (
    echo Run: python main.py %LEVEL% %TIMESTAMP%
    python main.py %LEVEL% %TIMESTAMP%
)

REM 获取 Python 返回码
SET PY_EXIT=%ERRORLEVEL%

IF %PY_EXIT% NEQ 0 (
    echo [Warning] Python script exited with code %PY_EXIT%.
    echo [Info] Continue Jenkins pipeline for result copy.
) ELSE (
    echo [Info] Python executed successfully.
)

echo Allure generate process finished.
exit /b 0
