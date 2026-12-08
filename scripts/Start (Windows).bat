@echo off
cd /d "%~dp0.."
where py >nul 2>nul
if %errorlevel%==0 (
  py start.py
) else (
  python start.py
)
echo.
echo If the guide did not open, make sure Python is installed: https://www.python.org/downloads/
pause
