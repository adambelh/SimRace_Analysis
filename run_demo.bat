@echo off
REM GT7 Corner Module - Interactive Demo
REM Run this to see lap comparison results with visualization

setlocal enabledelayedexpansion

echo.
echo ====================================
echo GT7 Corner Module - Interactive Demo
echo ====================================
echo.
echo Running lap comparison on sample data...
echo CSV Files: gt7_23-06-11-50.csv (reference)
echo           gt7_24-06-16-40.csv (comparison)
echo.

REM Check if we're in the right directory
if not exist "pytest.ini" (
    cd Project_GT7
)

if not exist "corner\main.py" (
    echo Error: corner/main.py not found.
    exit /b 1
)

REM Check if venv exists
if not exist "..\\.venv\\Scripts\\python.exe" (
    echo Installing virtual environment...
    python -m venv ..\\.venv
)

REM Install dependencies
echo Installing dependencies...
..\\.venv\\Scripts\\python.exe -m pip install -q -r requirements.txt

REM Run the lap comparison demo
echo.
..\\.venv\\Scripts\\python.exe corner/main.py csvLogs/gt7_23-06-11-50.csv csvLogs/gt7_24-06-16-40.csv

echo.
echo ✅ Demo complete! (Close matplotlib window to exit)
echo.
