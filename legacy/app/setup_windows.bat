@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python Launcher not found. Install 64-bit Python 3.12 from python.org and enable the Python Launcher.
  pause
  exit /b 1
)
py -3.12 -m venv .venv
if errorlevel 1 (
  echo Could not create the Python 3.12 environment. Confirm Python 3.12 x64 is installed.
  pause
  exit /b 1
)
call .venv\Scripts\python.exe -m pip install --upgrade pip
if errorlevel 1 goto :error
call .venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto :error
echo.
echo Setup complete. Run calibrate_windows.bat once, then run_windows.bat.
pause
exit /b 0
:error
echo Setup failed. Review the pip error above.
pause
exit /b 1
