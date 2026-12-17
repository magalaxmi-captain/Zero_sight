@echo off
title Zero-Sight Enterprise
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Python 3 is required. Install it from https://www.python.org/downloads/
    pause
    exit /b 1
)
python "%~dp0zero_sight_web.py"
pause
