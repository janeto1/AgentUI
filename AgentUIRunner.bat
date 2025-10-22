@echo off
REM ==========================================================
REM  UI 自动化执行启动脚本
REM  用法:
REM    AgentUIRunner.bat [LEVEL] [TIMESTAMP] [RUN_TYPE]
REM  示例:
REM    AgentUIRunner.bat P0 20251010_123000 1
REM    AgentUIRunner.bat P1 20251010_123000 2
REM ==========================================================

REM 切换到脚本所在目录
cd /d "%~dp0"

REM 检查是否传入等级参数 (P0 / P1 / P2)
IF "%1"=="" (
    SET LEVEL=
) ELSE (
    SET LEVEL=%1
)

REM 检查并设置时间戳
IF "%2"=="" (
    FOR /F %%I IN ('powershell -Command "Get-Date -Format yyyyMMdd_HHmmss"') DO SET TIMESTAMP=%%I
) ELSE (
    SET TIMESTAMP=%2
)

REM 检查是否传入 RUN_TYPE 参数
IF "%3"=="" (
    SET RUN_TYPE=0
) ELSE (
    SET RUN_TYPE=%3
)

echo ========================================
echo TIMESTAMP: %TIMESTAMP%
IF "%LEVEL%"=="" (
    echo LEVEL: [未指定，执行全部用例]
) ELSE (
    echo LEVEL: %LEVEL%
)
echo RUN_TYPE: %RUN_TYPE%
echo ========================================

REM 设置报告路径
SET "REPORT_PATH=%~dp0report"
echo Report path base: %REPORT_PATH%

REM 执行 main.py 并捕获输出
IF "%LEVEL%"=="" (
    echo Run: python main.py %TIMESTAMP% %RUN_TYPE%
    FOR /F "usebackq delims=" %%A IN (`python main.py %TIMESTAMP% %RUN_TYPE%`) DO SET "PY_OUTPUT=%%A"
) ELSE (
    echo Run: python main.py %LEVEL% %TIMESTAMP% %RUN_TYPE%
    FOR /F "usebackq delims=" %%A IN (`python main.py %LEVEL% %TIMESTAMP% %RUN_TYPE%`) DO SET "PY_OUTPUT=%%A"
)

REM 获取 Python 返回码
SET PY_EXIT=%ERRORLEVEL%

REM 输出 Python 执行结果
echo.
echo [Python Output] %PY_OUTPUT%
echo.

IF %PY_EXIT% NEQ 0 (
    echo [Warning] Python script exited with code %PY_EXIT%.
    echo [Info] Continue Jenkins pipeline for result copy.
) ELSE (
    echo [Info] Python executed successfully.
)

echo Allure generate process finished.
exit /b 0