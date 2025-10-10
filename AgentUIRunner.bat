@echo off
REM ==========================================================
REM  UI 自动化执行启动脚本
REM  用法:
REM    AgentUIRunner.bat [TIMESTAMP] [LEVEL]
REM  示例:
REM    AgentUIRunner.bat 20251010_123000 P0
REM    AgentUIRunner.bat 20251010_123000 P1
REM    AgentUIRunner.bat           （自动生成时间戳，执行全部）
REM ==========================================================

REM Change to the directory where the script is located
cd /d "%~dp0"

REM 1?? 检查并设置时间戳
IF "%1"=="" (
    FOR /F %%I IN ('powershell -Command "Get-Date -Format yyyyMMdd_HHmmss"') DO SET TIMESTAMP=%%I
) ELSE (
    SET TIMESTAMP=%1
)

REM 2?? 检查是否传入等级参数 (P0 / P1 / P2)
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

REM 3?? 设置报告路径（可选）
SET "REPORT_PATH=%~dp0report"
echo Report path: %REPORT_PATH%

REM 4?? 执行 main.py
IF "%LEVEL%"=="" (
    echo Run: python main.py %TIMESTAMP%
    start /wait python main.py %TIMESTAMP%
) ELSE (
    echo Run: python main.py %TIMESTAMP% %LEVEL%
    start /wait python main.py %TIMESTAMP% %LEVEL%
)

REM 5?? 检查执行结果
IF ERRORLEVEL 1 (
    echo ? Error: Python script execution failed.
    exit /b 1
)

echo ? Allure generate success
exit /b 0
