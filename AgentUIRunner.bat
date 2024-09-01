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

REM Generate Allure report paths
SET "ALLURE_RESULTS_PATH=%REPORT_PATH%\AgentUI-allure-results_%TIMESTAMP%"
SET "ALLURE_REPORT_PATH=%REPORT_PATH%\AgentUI-allure-report_%TIMESTAMP%"

REM Ensure paths are correctly parsed
echo Allure report: allure generate "%ALLURE_RESULTS_PATH%" -o "%ALLURE_REPORT_PATH%"

REM Generate the report
allure generate "%ALLURE_RESULTS_PATH%" -o "%ALLURE_REPORT_PATH%"
IF ERRORLEVEL 1 (
    echo Error: Allure report generation failed.
    exit /b 1
)

REM Indicate the completion
echo Allure generate success
