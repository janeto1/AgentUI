@echo off
cd /d %~dp0
REM Local Testing
REM Generate TIMESTAMP
FOR /F %%I IN ('powershell -Command "Get-Date -Format yyyyMMdd_HHmmss"') DO SET TIMESTAMP=%%I

REM Define paths
SET "REPORT_PATH=D:\code\AgentUI\report"
SET "RESULTS_DIR=%REPORT_PATH%\AgentUI-allure-results_%TIMESTAMP%"
SET "REPORT_DIR=%REPORT_PATH%\AgentUI-allure-report_%TIMESTAMP%"

REM Run tests
python main.py %TIMESTAMP%

REM Find latest results directory
FOR /F "delims=" %%i IN ('dir "%REPORT_PATH%\AgentUI-allure-results*" /ad /o-d /b 2^>nul') DO (
    SET "LATEST_RESULTS_DIR=%REPORT_PATH%\%%i"
    goto :found_latest
)

:found_latest
if defined LATEST_RESULTS_DIR (
    SET "RESULTS_DIR=%LATEST_RESULTS_DIR%"
)

REM Show paths before generating report
echo.
echo Report and results paths:
echo Results: %RESULTS_DIR%
echo Report:  %REPORT_DIR%
echo.
echo Command to open report:
echo allure open "%REPORT_DIR%"
echo.

REM Generate report
allure generate "%RESULTS_DIR%" -o "%REPORT_DIR%" --clean

REM Keep window open
echo.
echo Report generation completed. Press any key to close this window...
pause >nul
