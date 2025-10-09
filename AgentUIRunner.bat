@echo off
REM Change to the directory where the script is located
cd /d C:\autoTesting\AgentUI

REM Check if TIMESTAMP is provided
IF "%1"=="" (
    REM No TIMESTAMP provided, generate current TIMESTAMP using PowerShell
    FOR /F %%I IN ('powershell -Command "Get-Date -Format yyyyMMdd_HHmmss"') DO SET TIMESTAMP=%%I
) ELSE (
    REM Use provided TIMESTAMP
    SET TIMESTAMP=%1
)

REM Print TIMESTAMP
echo TIMESTAMP: %TIMESTAMP%

REM Set report path
SET "REPORT_PATH=C:\autoTesting\report"

REM Print report path
echo Report path: %REPORT_PATH%

REM Run testing script and wait for completion
echo Run python main.py %TIMESTAMP%
start /wait python main.py %TIMESTAMP%
IF ERRORLEVEL 1 (
    echo Error: Python script execution failed.
    exit /b 1
)

echo Allure generate success