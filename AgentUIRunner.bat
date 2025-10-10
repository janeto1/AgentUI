@echo off
REM Change to the directory where the script is located
cd /d "%~dp0"

REM Check if TIMESTAMP is provided
IF "%1"=="" (
    FOR /F %%I IN ('powershell -Command "Get-Date -Format yyyyMMdd_HHmmss"') DO SET TIMESTAMP=%%I
) ELSE (
    SET TIMESTAMP=%1
)

echo TIMESTAMP: %TIMESTAMP%

REM Set report path
SET "REPORT_PATH=%~dp0report"

echo Report path: %REPORT_PATH%

echo Run python main.py %TIMESTAMP%
start /wait python main.py %TIMESTAMP%
IF ERRORLEVEL 1 (
    echo Error: Python script execution failed.
    exit /b 1
)

echo Allure generate success
exit /b 0
